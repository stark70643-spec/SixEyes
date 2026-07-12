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


def test_regression_unknown_op_style_fails_closed() -> None:
    source = """
from alembic import op

def upgrade() -> None:
    getattr(op, "drop_table")("audit_events")
"""
    assert any(v.rule == "UNKNOWN_OP_STYLE" for v in check_source(source, "m.py"))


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
    source = """
import sqlalchemy as sa
from alembic import op
from mylib import WeirdType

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
