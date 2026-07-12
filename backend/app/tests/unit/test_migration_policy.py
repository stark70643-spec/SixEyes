"""Unit tests for migration conventions, policy checks, and the empty baseline.

Covers: canonical naming conventions, money-type policy, UTC-timestamp policy, the
empty baseline migration, and the static migration-policy checker.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

from app.infrastructure.database.column_policy import (
    ALLOWED_MONEY_TYPES,
    FORBIDDEN_MONEY_TYPES,
    NAMING_CONVENTION,
)
from app.infrastructure.database.migration_policy import check_source
from app.infrastructure.database.naming import metadata

pytestmark = pytest.mark.unit

BACKEND_ROOT = Path(__file__).resolve().parents[3]
BASELINE = BACKEND_ROOT / "migrations" / "versions" / "0001_baseline.py"


# --- naming conventions -----------------------------------------------------


def test_naming_convention_covers_every_constraint_kind() -> None:
    assert set(NAMING_CONVENTION) == {"ix", "uq", "ck", "fk", "pk"}


def test_naming_convention_is_deterministic_and_table_scoped() -> None:
    for key, template in NAMING_CONVENTION.items():
        assert template.startswith(f"{key}_"), f"{key} template must be prefixed"
        assert "%(table_name)s" in template, f"{key} template must include the table name"


def test_metadata_carries_the_naming_convention() -> None:
    assert metadata.naming_convention == NAMING_CONVENTION


def test_constraint_names_are_generated_deterministically() -> None:
    import sqlalchemy as sa

    local = sa.MetaData(naming_convention=NAMING_CONVENTION)
    table = sa.Table(
        "example",
        local,
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("code", sa.Text),
        sa.UniqueConstraint("code"),
        sa.Index(None, "code"),
    )
    names = {c.name for c in table.constraints if c.name is not None}
    assert "pk_example" in names
    assert "uq_example_code" in names
    assert {i.name for i in table.indexes} == {"ix_example_code"}


# --- empty baseline ---------------------------------------------------------


def _load_baseline() -> object:
    spec = importlib.util.spec_from_file_location("baseline_migration", BASELINE)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_baseline_migration_exists() -> None:
    assert BASELINE.is_file()


def test_baseline_has_immutable_root_revision_identity() -> None:
    module = _load_baseline()
    assert module.revision == "0001_baseline"  # type: ignore[attr-defined]
    assert module.down_revision is None  # type: ignore[attr-defined]


def test_baseline_creates_no_domain_tables() -> None:
    source = BASELINE.read_text(encoding="utf-8")
    for forbidden in ("op.create_table", "op.execute", "sa.Table"):
        assert forbidden not in source, f"baseline must not call {forbidden}"


def test_baseline_upgrade_and_downgrade_are_no_ops() -> None:
    module = _load_baseline()
    assert module.upgrade() is None  # type: ignore[attr-defined]
    assert module.downgrade() is None  # type: ignore[attr-defined]


def test_target_metadata_defines_no_tables_in_milestone_0() -> None:
    assert metadata.tables == {}


# --- money policy -----------------------------------------------------------


def test_float_types_are_forbidden_for_money() -> None:
    assert "Float" in FORBIDDEN_MONEY_TYPES
    assert "REAL" in FORBIDDEN_MONEY_TYPES


def test_money_allows_fixed_precision_numeric_only() -> None:
    # §7 fixes no scale: any fixed-precision numeric spelling is acceptable, floats never.
    assert "Numeric" in ALLOWED_MONEY_TYPES
    assert "DECIMAL" in ALLOWED_MONEY_TYPES
    assert ALLOWED_MONEY_TYPES.isdisjoint(FORBIDDEN_MONEY_TYPES)


@pytest.mark.parametrize("money_type", ["sa.Float", "sa.REAL", "sa.Double"])
def test_static_check_rejects_floating_point_money(money_type: str) -> None:
    source = f"""
import sqlalchemy as sa
from alembic import op

def upgrade() -> None:
    op.create_table(
        "trades",
        sa.Column("entry_price", {money_type}()),
    )
"""
    violations = check_source(source, "m.py")
    assert any(v.rule == "MONEY_FLOAT" for v in violations)


def test_static_check_accepts_numeric_money() -> None:
    source = """
import sqlalchemy as sa
from alembic import op

def upgrade() -> None:
    op.create_table(
        "trades",
        sa.Column("entry_price", sa.Numeric(18, 8)),
        sa.Column("currency", sa.Text()),
    )
"""
    assert check_source(source, "m.py") == []


def test_non_monetary_float_column_is_not_flagged() -> None:
    source = """
import sqlalchemy as sa
from alembic import op

def upgrade() -> None:
    op.create_table("m", sa.Column("latency_ratio", sa.Float()))
"""
    assert [v for v in check_source(source, "m.py") if v.rule == "MONEY_FLOAT"] == []


# --- UTC timestamp policy ---------------------------------------------------


def test_static_check_rejects_naive_timestamp() -> None:
    source = """
import sqlalchemy as sa
from alembic import op

def upgrade() -> None:
    op.create_table("signals", sa.Column("created_at", sa.DateTime()))
"""
    violations = check_source(source, "m.py")
    assert any(v.rule == "NAIVE_TIMESTAMP" for v in violations)


def test_static_check_rejects_timezone_false() -> None:
    source = """
import sqlalchemy as sa
from alembic import op

def upgrade() -> None:
    op.create_table("signals", sa.Column("created_at", sa.DateTime(timezone=False)))
"""
    violations = check_source(source, "m.py")
    assert any(v.rule == "NAIVE_TIMESTAMP" for v in violations)


def test_static_check_accepts_timezone_aware_timestamp() -> None:
    source = """
import sqlalchemy as sa
from alembic import op

def upgrade() -> None:
    op.create_table("signals", sa.Column("created_at", sa.DateTime(timezone=True)))
"""
    assert check_source(source, "m.py") == []


# --- static checker: destructive ops and raw SQL -----------------------------


def test_static_check_rejects_drop_of_protected_table() -> None:
    source = """
from alembic import op

def upgrade() -> None:
    op.drop_table("audit_events")
"""
    violations = check_source(source, "m.py")
    assert any(v.rule == "PROTECTED_TABLE" for v in violations)


def test_static_check_rejects_rename_of_protected_table() -> None:
    source = """
from alembic import op

def upgrade() -> None:
    op.rename_table("audit_events", "audit_events_old")
"""
    assert any(v.rule == "PROTECTED_TABLE" for v in check_source(source, "m.py"))


def test_static_check_rejects_raw_sql_truncate_of_protected_table() -> None:
    """Rejected — as of Rev3, TRUNCATE is not even an allowed raw-SQL form.

    It is now caught by the narrow raw-SQL allowlist (`RAW_SQL_FORBIDDEN`) rather than by
    the destructive-target analysis (`PROTECTED_TABLE`). Either way it does not run; the
    assertion is on rejection, not on which rule fired first.
    """
    source = """
from alembic import op

def upgrade() -> None:
    op.execute("TRUNCATE TABLE audit_events")
"""
    violations = check_source(source, "m.py")
    assert any(v.rule in ("PROTECTED_TABLE", "RAW_SQL_FORBIDDEN") for v in violations)


def test_static_check_fails_closed_on_dynamic_raw_sql() -> None:
    source = """
from alembic import op

TABLE = "audit_events"

def upgrade() -> None:
    op.execute(f"DROP TABLE {TABLE}")
"""
    assert any(v.rule == "RAW_SQL_AMBIGUOUS" for v in check_source(source, "m.py"))


def test_static_check_fails_closed_on_non_literal_drop_target() -> None:
    source = """
from alembic import op

NAME = "audit_events"

def upgrade() -> None:
    op.drop_table(NAME)
"""
    assert any(v.rule == "PROTECTED_AMBIGUOUS" for v in check_source(source, "m.py"))


def test_static_check_accepts_a_safe_ordinary_migration() -> None:
    source = """
import sqlalchemy as sa
from alembic import op

def upgrade() -> None:
    op.create_table(
        "signals",
        sa.Column("signal_record_id", sa.Uuid(), primary_key=True),
        sa.Column("signal_id", sa.Text(), nullable=False),
        sa.Column("entry_price", sa.Numeric(18, 8), nullable=False),
        sa.Column("currency", sa.Text(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
    )

def downgrade() -> None:
    op.drop_table("signals")
"""
    assert check_source(source, "m.py") == []


def test_the_real_baseline_migration_passes_policy() -> None:
    assert check_source(BASELINE.read_text(encoding="utf-8"), str(BASELINE)) == []


# ---------------------------------------------------------------------------
# REGRESSION: AST bypasses reported in the Phase 0.3 audit
# ---------------------------------------------------------------------------


def test_regression_keyword_table_argument_is_checked() -> None:
    source = """
from alembic import op

def upgrade() -> None:
    op.drop_table(table_name="audit_events")
"""
    assert any(v.rule == "PROTECTED_TABLE" for v in check_source(source, "m.py"))


def test_regression_aliased_alembic_import_is_resolved() -> None:
    source = """
from alembic import op as operations

def upgrade() -> None:
    operations.drop_table("audit_events")
"""
    assert any(v.rule == "PROTECTED_TABLE" for v in check_source(source, "m.py"))


def test_regression_op_aliased_by_assignment_is_resolved() -> None:
    source = """
from alembic import op

o = op

def upgrade() -> None:
    o.drop_table("audit_events")
"""
    assert any(v.rule == "PROTECTED_TABLE" for v in check_source(source, "m.py"))


def test_regression_alter_column_on_protected_table_is_rejected() -> None:
    source = """
from alembic import op

def upgrade() -> None:
    op.alter_column("audit_events", "payload", type_=None)
"""
    assert any(v.rule == "PROTECTED_TABLE" for v in check_source(source, "m.py"))


def test_regression_batch_alter_table_destructive_op_is_rejected() -> None:
    source = """
from alembic import op

def upgrade() -> None:
    with op.batch_alter_table("audit_events") as batch_op:
        batch_op.drop_column("payload")
"""
    assert any(v.rule == "PROTECTED_TABLE" for v in check_source(source, "m.py"))


def test_batch_additive_op_on_protected_table_is_allowed() -> None:
    source = """
import sqlalchemy as sa
from alembic import op

def upgrade() -> None:
    with op.batch_alter_table("audit_events") as batch_op:
        batch_op.add_column(sa.Column("extra", sa.Text()))
"""
    assert check_source(source, "m.py") == []


def test_regression_getattr_op_dispatch_is_dynamic_execution() -> None:
    # Rev4 F3: getattr-based dispatch is refused as DYNAMIC_EXECUTION (reflection), not
    # merely UNKNOWN_OP_STYLE — the mechanism, not just the operation, is the problem.
    source = """
from alembic import op

def upgrade() -> None:
    getattr(op, "drop_table")("audit_events")
"""
    assert any(v.rule == "DYNAMIC_EXECUTION" for v in check_source(source, "m.py"))


def test_regression_unrecognized_operation_name_fails_closed() -> None:
    source = """
from alembic import op

def upgrade() -> None:
    op.nuke_everything("audit_events")
"""
    assert any(v.rule == "UNKNOWN_OP_STYLE" for v in check_source(source, "m.py"))


def test_rename_into_a_protected_name_is_rejected() -> None:
    source = """
from alembic import op

def upgrade() -> None:
    op.rename_table("safe", "audit_events")
"""
    assert any(v.rule == "PROTECTED_TABLE" for v in check_source(source, "m.py"))


def test_drop_constraint_resolves_table_from_second_argument() -> None:
    source = """
from alembic import op

def upgrade() -> None:
    op.drop_constraint("ck_x", "audit_events")
"""
    assert any(v.rule == "PROTECTED_TABLE" for v in check_source(source, "m.py"))


def test_unparsable_migration_fails_closed() -> None:
    assert any(v.rule == "UNPARSABLE" for v in check_source("def upgrade(:\n", "m.py"))


# ---------------------------------------------------------------------------
# REGRESSION: money / UTC alias bypasses
# ---------------------------------------------------------------------------


def test_regression_aliased_float_import_cannot_bypass_money_policy() -> None:
    source = """
import sqlalchemy as sa
from sqlalchemy import Float as F
from alembic import op

def upgrade() -> None:
    op.create_table("trades", sa.Column("entry_price", F()))
"""
    assert any(v.rule == "MONEY_FLOAT" for v in check_source(source, "m.py"))


def test_regression_assignment_aliased_float_cannot_bypass_money_policy() -> None:
    source = """
import sqlalchemy as sa
from alembic import op

MoneyType = sa.Float

def upgrade() -> None:
    op.create_table("trades", sa.Column("amount", MoneyType()))
"""
    assert any(v.rule == "MONEY_FLOAT" for v in check_source(source, "m.py"))


@pytest.mark.parametrize("float_type", ["sa.Float", "sa.REAL", "sa.Double"])
def test_regression_all_float_spellings_are_rejected_for_money(float_type: str) -> None:
    source = f"""
import sqlalchemy as sa
from alembic import op

def upgrade() -> None:
    op.create_table("t", sa.Column("fee", {float_type}()))
"""
    assert any(v.rule == "MONEY_FLOAT" for v in check_source(source, "m.py"))


def test_regression_aliased_datetime_cannot_bypass_utc_policy() -> None:
    source = """
import sqlalchemy as sa
from sqlalchemy import DateTime as DT
from alembic import op

def upgrade() -> None:
    op.create_table("t", sa.Column("created_at", DT()))
"""
    assert any(v.rule == "NAIVE_TIMESTAMP" for v in check_source(source, "m.py"))


def test_regression_dialect_timestamp_timezone_false_is_rejected() -> None:
    source = """
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql
from alembic import op

def upgrade() -> None:
    op.create_table("t", sa.Column("created_at", postgresql.TIMESTAMP(timezone=False)))
"""
    assert any(v.rule == "NAIVE_TIMESTAMP" for v in check_source(source, "m.py"))


def test_unresolvable_type_on_a_policy_relevant_column_fails_closed() -> None:
    # `WeirdType` is an undefined bare name (no import): the money/UTC checker cannot
    # resolve it to a canonical type, so a monetary column fails closed. (A non-allowlisted
    # import would separately be FORBIDDEN_IMPORT; this isolates UNRESOLVED_TYPE.)
    source = """
import sqlalchemy as sa
from alembic import op

def upgrade() -> None:
    op.create_table("t", sa.Column("price", WeirdType()))
"""
    assert any(v.rule == "UNRESOLVED_TYPE" for v in check_source(source, "m.py"))


def test_valid_numeric_and_timezone_aware_declarations_still_pass() -> None:
    source = """
import sqlalchemy as sa
from sqlalchemy import DateTime as DT
from alembic import op

def upgrade() -> None:
    op.create_table(
        "signals",
        sa.Column("signal_record_id", sa.Uuid(), primary_key=True),
        sa.Column("signal_id", sa.Text(), nullable=False),
        sa.Column("entry_price", sa.Numeric(18, 8), nullable=False),
        sa.Column("currency", sa.Text(), nullable=False),
        sa.Column("created_at", DT(timezone=True), nullable=False),
    )
"""
    assert check_source(source, "m.py") == []


# ---------------------------------------------------------------------------
# Rev4 Finding 3: imports, bind escape, dynamic execution, indirection
# Every case is a permanent parametrized regression; the expected rule must be present.
# ---------------------------------------------------------------------------

_HEAD = "from alembic import op\nimport sqlalchemy as sa\n"


def _body(stmt: str, extra_import: str = "") -> str:
    return _HEAD + extra_import + "\n\ndef upgrade() -> None:\n    " + stmt + "\n"


F3_REJECTIONS = [
    # (statement, extra_import, expected_rule)
    ("import psycopg2", "", "FORBIDDEN_IMPORT"),
    ("import psycopg", "", "FORBIDDEN_IMPORT"),
    ("import asyncpg", "", "FORBIDDEN_IMPORT"),
    ("import sqlite3", "", "FORBIDDEN_IMPORT"),
    ("import subprocess", "", "FORBIDDEN_IMPORT"),
    ("import os", "", "FORBIDDEN_IMPORT"),
    ("import sys", "", "FORBIDDEN_IMPORT"),
    ("import socket", "", "FORBIDDEN_IMPORT"),
    ("import shutil", "", "FORBIDDEN_IMPORT"),
    ("import importlib", "", "FORBIDDEN_IMPORT"),
    ("from ctypes import CDLL", "", "FORBIDDEN_IMPORT"),
    ("from importlib import import_module", "", "FORBIDDEN_IMPORT"),
    ("from app.models import X", "", "FORBIDDEN_IMPORT"),
    ("from . import models", "", "FORBIDDEN_IMPORT"),
    ("import sqlalchemy.orm", "", "FORBIDDEN_IMPORT"),
    ("from sqlalchemy.engine import create_engine", "", "FORBIDDEN_IMPORT"),
    ("from sqlalchemy import create_engine", "", "FORBIDDEN_IMPORT"),
    ("from alembic import context", "", "FORBIDDEN_IMPORT"),
    ("from alembic.op import *", "", "FORBIDDEN_IMPORT"),
    ("from sqlalchemy import *", "", "FORBIDDEN_IMPORT"),
    # dynamic execution / reflection
    ('eval("1")', "", "DYNAMIC_EXECUTION"),
    ('exec("x")', "", "DYNAMIC_EXECUTION"),
    ('compile("x", "<s>", "exec")', "", "DYNAMIC_EXECUTION"),
    ('__import__("psycopg2")', "", "DYNAMIC_EXECUTION"),
    ('getattr(op, "drop_table")("audit_events")', "", "DYNAMIC_EXECUTION"),
    ("g = eval", "", "DYNAMIC_EXECUTION"),
    ("g = getattr", "", "DYNAMIC_EXECUTION"),
    ("getattr(sa, 'create_engine')()", "", "DYNAMIC_EXECUTION"),
    ("globals()", "", "DYNAMIC_EXECUTION"),
    ('setattr(op, "x", 1)', "", "DYNAMIC_EXECUTION"),
    ('op.__getattribute__("drop_table")("audit_events")', "", "DYNAMIC_EXECUTION"),
    ('object.__getattribute__(op, "drop_table")("audit_events")', "", "DYNAMIC_EXECUTION"),
    ('__builtins__["eval"]("x")', "", "DYNAMIC_EXECUTION"),
    ('__builtins__.eval("x")', "", "DYNAMIC_EXECUTION"),
    # side-effect builtins
    ('open("/etc/passwd")', "", "FORBIDDEN_BUILTIN"),
    ("breakpoint()", "", "FORBIDDEN_BUILTIN"),
    ("input()", "", "FORBIDDEN_BUILTIN"),
    ("exit(0)", "", "FORBIDDEN_BUILTIN"),
    ("quit()", "", "FORBIDDEN_BUILTIN"),
    # bind escape
    ("op.get_bind()", "", "BIND_EXECUTION"),
    ("op.get_context()", "", "BIND_EXECUTION"),
    ('op.get_bind().execute("x")', "", "BIND_EXECUTION"),
    ('op.get_bind().exec_driver_sql("x")', "", "BIND_EXECUTION"),
    ('op.get_bind().connection.cursor().execute("x")', "", "BIND_EXECUTION"),
    ("op.get_bind().engine.raw_connection()", "", "BIND_EXECUTION"),
    ("f = op.get_bind", "", "BIND_EXECUTION"),
    ("gb()", "from alembic.op import get_bind as gb\n", "BIND_EXECUTION"),
    # op indirection / escape
    ("f = op.execute", "", "UNKNOWN_OP_STYLE"),
    ("f = op.drop_table", "", "UNKNOWN_OP_STYLE"),
    ("funcs = [op.drop_table]", "", "UNKNOWN_OP_STYLE"),
    ('op.nuke_everything("audit_events")', "", "UNKNOWN_OP_STYLE"),
    # rebinding trusted aliases
    ("op = object()", "", "TRUSTED_REBIND"),
    ("sa = object()", "", "TRUSTED_REBIND"),
    ("ao = object()", "import alembic.op as ao\n", "TRUSTED_REBIND"),
    ("drop_table = len", "from alembic.op import drop_table\n", "TRUSTED_REBIND"),
    # alias-preserving op resolution routes to the protected-table check
    ('alembic.op.drop_table("audit_events")', "import alembic\n", "PROTECTED_TABLE"),
    ('ao.drop_table("audit_events")', "import alembic.op as ao\n", "PROTECTED_TABLE"),
    ('drop_table("audit_events")', "from alembic.op import drop_table\n", "PROTECTED_TABLE"),
    ('dt("audit_events")', "from alembic.op import drop_table as dt\n", "PROTECTED_TABLE"),
    ('gb2("audit_events")', "from alembic.op import execute as gb2\n", "RAW_SQL_FORBIDDEN"),
]


@pytest.mark.parametrize("stmt, extra, rule", F3_REJECTIONS)
def test_f3_rejections(stmt: str, extra: str, rule: str) -> None:
    violations = check_source(_body(stmt, extra), "m.py")
    assert any(v.rule == rule for v in violations), (rule, [str(v) for v in violations])


F3_ACCEPTANCES = [
    "import sqlalchemy as sa",
    "from alembic import op",
    "from alembic import op as operations",
    "from __future__ import annotations",
    "from sqlalchemy.dialects import postgresql",
    "from sqlalchemy import Column, Numeric, DateTime",
    "import decimal",
    "from decimal import Decimal",
    "import datetime",
    "import uuid",
    "from collections.abc import Sequence",
]


@pytest.mark.parametrize("import_line", F3_ACCEPTANCES)
def test_f3_allowed_imports_do_not_trip_policy(import_line: str) -> None:
    source = import_line + "\n\n\ndef upgrade() -> None:\n    pass\n"
    assert check_source(source, "m.py") == []


def test_f3_legit_op_alias_and_ops_are_clean() -> None:
    source = """
import sqlalchemy as sa
from alembic import op

def upgrade() -> None:
    o = op
    o.drop_table("signals")
    op.create_table("t", sa.Column("id", sa.Uuid(), primary_key=True))
    op.add_column("t", sa.Column("note", sa.Text()))
    op.execute("SELECT 1")
"""
    assert check_source(source, "m.py") == []


# ---------------------------------------------------------------------------
# Rev4 Finding 4: alter_column / Column type enforcement
# Positive money/temporal allowlists, recursive canonical type validation,
# effective-name, *args/**kwargs + unknown-keyword rejection, safe-literal
# server_default, postgresql_using rejection. Every case is permanent.
# ---------------------------------------------------------------------------

_F4_HEAD = (
    "import sqlalchemy as sa\nfrom sqlalchemy.dialects import postgresql\nfrom alembic import op\n"
)


def _f4(stmt: str, extra: str = "") -> set[str]:
    src = _F4_HEAD + extra + "\n\ndef upgrade() -> None:\n    " + stmt + "\n"
    return {v.rule for v in check_source(src, "m.py")}


def _f4_batch(inner: str) -> set[str]:
    src = (
        _F4_HEAD
        + "\n\ndef upgrade() -> None:\n"
        + '    with op.batch_alter_table("trades") as batch_op:\n        '
        + inner
        + "\n"
    )
    return {v.rule for v in check_source(src, "m.py")}


F4_REJECTIONS = [
    # (statement, extra_import, expected_rule)
    # numeric precision/scale (monetary column "price")
    ('op.alter_column("trades", "price", type_=sa.Numeric())', "", "MONEY_TYPE"),
    ('op.alter_column("trades", "price", type_=sa.Numeric(18))', "", "MONEY_TYPE"),
    ('op.alter_column("trades", "price", type_=sa.Numeric(0, 0))', "", "MONEY_TYPE"),
    ('op.alter_column("trades", "price", type_=sa.Numeric(18, 20))', "", "MONEY_TYPE"),
    ('op.alter_column("trades", "price", type_=sa.Numeric(-1, 2))', "", "MONEY_TYPE"),
    ('op.alter_column("trades", "price", type_=sa.Numeric(18, -2))', "", "MONEY_TYPE"),
    ('op.alter_column("trades", "price", type_=sa.Numeric("18", 8))', "", "MONEY_TYPE"),
    ('op.alter_column("trades", "price", type_=sa.Numeric(18.5, 8))', "", "MONEY_TYPE"),
    (
        'op.alter_column("trades", "price", type_=sa.Numeric(18, 8, asdecimal=False))',
        "",
        "MONEY_TYPE",
    ),
    ('op.alter_column("trades", "price", type_=sa.Numeric(pp, 8))', "", "UNRESOLVED_TYPE"),
    # money type (positive allowlist)
    ('op.alter_column("trades", "price", type_=sa.Float())', "", "MONEY_FLOAT"),
    ('op.alter_column("trades", "price", type_=sa.REAL())', "", "MONEY_FLOAT"),
    ('op.alter_column("trades", "price", type_=sa.Text())', "", "MONEY_TYPE"),
    ('op.alter_column("trades", "price", type_=sa.Boolean())', "", "MONEY_TYPE"),
    ('op.alter_column("trades", "price", type_=postgresql.JSONB())', "", "MONEY_TYPE"),
    ('op.alter_column("trades", "price", type_=sa.Integer())', "", "MONEY_TYPE"),
    ('op.alter_column("trades", "price", type_=sa.DateTime(timezone=True))', "", "MONEY_TYPE"),
    (
        'op.alter_column("trades", "price", type_=F())',
        "from sqlalchemy import Float as F\n",
        "MONEY_FLOAT",
    ),
    (
        'op.alter_column("trades", "amount", type_=MoneyType())',
        "MoneyType = sa.Float\n",
        "MONEY_FLOAT",
    ),
    # temporal positive allowlist (column "created_at")
    ('op.alter_column("trades", "created_at", type_=sa.DateTime())', "", "NAIVE_TIMESTAMP"),
    (
        'op.alter_column("trades", "created_at", type_=sa.DateTime(timezone=False))',
        "",
        "NAIVE_TIMESTAMP",
    ),
    ('op.alter_column("trades", "created_at", type_=sa.DateTime)', "", "NAIVE_TIMESTAMP"),
    ('op.alter_column("trades", "created_at", type_=sa.Text())', "", "TEMPORAL_TYPE"),
    ('op.alter_column("trades", "created_at", type_=sa.Date())', "", "TEMPORAL_TYPE"),
    ('op.alter_column("trades", "created_at", type_=sa.Float())', "", "TEMPORAL_TYPE"),
    ('op.alter_column("trades", "created_at", type_=WeirdType())', "", "UNRESOLVED_TYPE"),
    # recursive type validation
    (
        'op.alter_column("trades", "price", type_=postgresql.ARRAY(WeirdType()))',
        "",
        "UNRESOLVED_TYPE",
    ),
    ('op.alter_column("trades", "ratio", type_=WeirdType())', "", "UNRESOLVED_TYPE"),
    ('op.alter_column("trades", "ratio", type_=build_type())', "", "UNRESOLVED_TYPE"),
    ('op.alter_column("trades", "price", type_=MyType())', "", "UNRESOLVED_TYPE"),
    # effective final name (new_column_name)
    (
        'op.alter_column("t", "ratio", new_column_name="price", type_=sa.Float())',
        "",
        "MONEY_FLOAT",
    ),
    (
        'op.alter_column("t", "ratio", new_column_name="created_at", type_=sa.Text())',
        "",
        "TEMPORAL_TYPE",
    ),
    ('op.alter_column("t", "ratio", new_column_name="price")', "", "ALTER_AMBIGUOUS"),
    ('op.alter_column("t", "ratio", new_column_name="created_at")', "", "ALTER_AMBIGUOUS"),
    (
        'op.alter_column("t", "x", new_column_name=nv, type_=sa.Numeric(18, 8))',
        "",
        "ALTER_AMBIGUOUS",
    ),
    ('op.alter_column("t", colv, type_=sa.Float())', "", "ALTER_AMBIGUOUS"),
    # arg expansion + unknown keywords
    ("op.alter_column(*args)", "", "ALTER_AMBIGUOUS"),
    ('op.alter_column("t", "price", **options)', "", "ALTER_AMBIGUOUS"),
    (
        'op.alter_column("t", "price", type_=sa.Numeric(18, 8), mysql_using="x")',
        "",
        "ALTER_AMBIGUOUS",
    ),
    (
        'op.alter_column("t", "price", type_=sa.Numeric(18, 8), custom_using="x")',
        "",
        "ALTER_AMBIGUOUS",
    ),
    ('op.alter_column("t", "price", type_=sa.Numeric(18, 8), foo=1)', "", "ALTER_AMBIGUOUS"),
    # postgresql_using + invalid type sentinel
    (
        'op.alter_column("t", "ts", type_=sa.DateTime(timezone=True), '
        'postgresql_using="ts::timestamptz")',
        "",
        "RAW_SQL_FORBIDDEN",
    ),
    ('op.alter_column("t", "price", type_=False)', "", "UNRESOLVED_TYPE"),
    # server_default (alter_column)
    ('op.alter_column("t", "x", server_default=0.1)', "", "RAW_SQL_FORBIDDEN"),
    ('op.alter_column("t", "x", server_default=1e309)', "", "RAW_SQL_FORBIDDEN"),
    ('op.alter_column("t", "x", server_default="evil_function()")', "", "RAW_SQL_FORBIDDEN"),
    ('op.alter_column("t", "x", server_default="now()")', "", "RAW_SQL_FORBIDDEN"),
    ('op.alter_column("t", "x", server_default="0; DROP TABLE x")', "", "RAW_SQL_FORBIDDEN"),
    ('op.alter_column("t", "x", server_default=sa.text("0"))', "", "RAW_SQL_FORBIDDEN"),
    ('op.alter_column("t", "x", server_default=somevar)', "", "RAW_SQL_FORBIDDEN"),
    # Column custom type + Column server_default (create-time)
    ('op.create_table("t", sa.Column("x", MyType()))', "", "UNRESOLVED_TYPE"),
    (
        'op.create_table("t", sa.Column("x", sa.Text(), '
        'server_default=sa.text("evil_function()")))',
        "",
        "RAW_SQL_FORBIDDEN",
    ),
    # protected table
    ('op.alter_column("audit_events", "payload", type_=sa.Text())', "", "PROTECTED_TABLE"),
]


@pytest.mark.parametrize("stmt, extra, rule", F4_REJECTIONS)
def test_f4_rejections(stmt: str, extra: str, rule: str) -> None:
    got = _f4(stmt, extra)
    assert rule in got, (rule, sorted(got), stmt)


F4_ACCEPTANCES = [
    'op.alter_column("trades", "price", type_=sa.Numeric(18, 8))',
    'op.alter_column("trades", "price", type_=sa.DECIMAL(18, 2))',
    'op.alter_column("trades", "price", type_=sa.Numeric(precision=18, scale=8))',
    'op.alter_column("trades", "created_at", type_=sa.DateTime(timezone=True))',
    'op.alter_column("trades", "created_at", type_=postgresql.TIMESTAMP(timezone=True))',
    'op.alter_column("trades", "created_at", existing_type=sa.DateTime(timezone=False), '
    "type_=sa.DateTime(timezone=True))",
    'op.alter_column("trades", "amount", existing_type=sa.Float(), type_=sa.Numeric(18, 8))',
    'op.alter_column("trades", "created_at", existing_type=sa.DateTime(timezone=False), '
    "nullable=False)",
    'op.alter_column("trades", "price", nullable=False)',
    'op.alter_column("trades", "price", server_default="0")',
    'op.alter_column("trades", "price", server_default="0.1")',
    'op.alter_column("trades", "active", server_default="true")',
    'op.alter_column("trades", "note", server_default=None)',
    'op.alter_column("trades", "note", server_default=False)',
    'op.alter_column("trades", "note", type_=sa.Text())',
    'op.alter_column("trades", "x", new_column_name="y")',
    'op.alter_column("trades", "x", type_=None, nullable=False)',
    'op.create_table("t", sa.Column("x", sa.Text()))',
]


@pytest.mark.parametrize("stmt", F4_ACCEPTANCES)
def test_f4_acceptances(stmt: str) -> None:
    got = _f4(stmt)
    assert got == set(), sorted(got)


@pytest.mark.parametrize(
    "inner, rule",
    [
        ('batch_op.alter_column("price", type_=sa.Float())', "MONEY_FLOAT"),
        ('batch_op.alter_column("created_at", type_=sa.DateTime())', "NAIVE_TIMESTAMP"),
        ('batch_op.alter_column("price", type_=sa.Numeric())', "MONEY_TYPE"),
        ("batch_op.alter_column(*args)", "ALTER_AMBIGUOUS"),
        ('batch_op.alter_column("price", **opts)', "ALTER_AMBIGUOUS"),
        (
            'batch_op.alter_column("price", type_=sa.Numeric(18, 8), mysql_using="x")',
            "ALTER_AMBIGUOUS",
        ),
    ],
)
def test_f4_batch_alter_column(inner: str, rule: str) -> None:
    got = _f4_batch(inner)
    assert rule in got, (rule, sorted(got))


def test_f4_batch_good_numeric_is_clean() -> None:
    assert _f4_batch('batch_op.alter_column("price", type_=sa.Numeric(18, 8))') == set()


@pytest.mark.parametrize(
    "stmt, extra",
    [
        ('op.alter_column("trades", "price", type_=sa.Float())', ""),
        ('alembic.op.alter_column("trades", "price", type_=sa.Float())', "import alembic\n"),
        ('ao.alter_column("trades", "price", type_=sa.Float())', "import alembic.op as ao\n"),
        (
            'ac("trades", "price", type_=sa.Float())',
            "from alembic.op import alter_column as ac\n",
        ),
    ],
)
def test_f4_every_call_path_reaches_enforcement(stmt: str, extra: str) -> None:
    assert "MONEY_FLOAT" in _f4(stmt, extra)
