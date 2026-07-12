"""Regression tests for the Rev3 audit findings: procedural and raw-SQL bypasses.

Authority: `SIXEYES-DATA-DB-001` §6 (UTC), §7 (money), §11 (audit protection).

Every statement in this module is a bypass that a previous revision of the guard
**permitted**. Each one must now be rejected. They are kept as named, parametrized cases
so that a future refactor cannot quietly reopen one of them.
"""

from __future__ import annotations

import pytest

from app.infrastructure.database.migration_guard import (
    AmbiguousDestructiveSql,
    ProceduralSqlForbidden,
    ProtectedTableViolation,
    RawSqlForbidden,
    assert_raw_sql_allowed,
    assert_statement_allowed,
)
from app.infrastructure.database.migration_policy import check_source

pytestmark = pytest.mark.unit

GUARD_ERRORS = (
    ProtectedTableViolation,
    AmbiguousDestructiveSql,
    ProceduralSqlForbidden,
    RawSqlForbidden,
)

#: Procedural / dynamic execution. Refused unconditionally, body never inspected.
PROCEDURAL_SQL = [
    "DO $$ BEGIN EXECUTE 'TRUNCATE TABLE audit_events'; END $$;",
    "DO $$ BEGIN TRUNCATE TABLE audit_events; END $$;",
    "CALL wipe_audit();",
    "EXECUTE 'TRUNCATE TABLE audit_events';",
    "CREATE FUNCTION wipe_audit() RETURNS void AS $$ BEGIN TRUNCATE audit_events; END $$ "
    "LANGUAGE plpgsql;",
    "CREATE OR REPLACE FUNCTION f() RETURNS void AS $$ BEGIN TRUNCATE audit_events; END $$ "
    "LANGUAGE plpgsql;",
    "CREATE PROCEDURE p() LANGUAGE plpgsql AS $$ BEGIN TRUNCATE audit_events; END $$;",
    "CREATE TRIGGER t AFTER INSERT ON signals EXECUTE FUNCTION wipe_audit();",
    "ALTER FUNCTION wipe_audit() OWNER TO postgres;",
]

#: Raw schema DDL. Must go through Alembic ops, where money/UTC policy is enforced.
RAW_SCHEMA_SQL = [
    "CREATE TABLE payments (amount FLOAT, created_at TIMESTAMP WITHOUT TIME ZONE);",
    "ALTER TABLE audit_events ADD COLUMN amount FLOAT;",
    "CREATE TABLE p (fee REAL);",
    "CREATE TABLE p (cost DOUBLE PRECISION);",
    "CREATE TABLE p (created_at TIMESTAMP);",
    "ALTER TABLE signals ALTER COLUMN price TYPE FLOAT;",
]


# --- procedural SQL: runtime guard (offline buffer + connection listener) ------


@pytest.mark.parametrize("sql", PROCEDURAL_SQL)
def test_procedural_sql_is_rejected_by_the_runtime_guard(sql: str) -> None:
    with pytest.raises(GUARD_ERRORS):
        assert_statement_allowed(sql)


def test_procedural_sql_is_rejected_inside_multi_statement_sql() -> None:
    sql = "SELECT 1; DO $$ BEGIN TRUNCATE TABLE audit_events; END $$;"
    with pytest.raises(ProceduralSqlForbidden):
        assert_statement_allowed(sql)


def test_procedural_sql_is_rejected_even_when_it_names_no_protected_table() -> None:
    """`CALL wipe_audit()` names nothing destructive. It is refused anyway.

    This is the point of refusing the construct rather than parsing it: the damage is
    hidden behind a procedure name, and no inspection of this text can reveal it.
    """
    with pytest.raises(ProceduralSqlForbidden):
        assert_statement_allowed("CALL wipe_audit();")


# --- procedural SQL: static gate (op.execute) --------------------------------


@pytest.mark.parametrize("sql", PROCEDURAL_SQL)
def test_procedural_sql_is_rejected_by_the_static_gate(sql: str) -> None:
    source = f'from alembic import op\n\n\ndef upgrade() -> None:\n    op.execute("""{sql}""")\n'
    violations = check_source(source, "m.py")
    assert any(v.rule == "PROCEDURAL_SQL" for v in violations), violations


# --- raw SQL money / UTC bypass ----------------------------------------------


@pytest.mark.parametrize("sql", RAW_SCHEMA_SQL)
def test_raw_schema_sql_is_rejected_by_the_static_gate(sql: str) -> None:
    """Raw DDL bypasses type-level money/UTC checks, so raw DDL is refused entirely."""
    source = f'from alembic import op\n\n\ndef upgrade() -> None:\n    op.execute("""{sql}""")\n'
    violations = check_source(source, "m.py")
    assert any(v.rule == "RAW_SQL_FORBIDDEN" for v in violations), violations


@pytest.mark.parametrize("sql", RAW_SCHEMA_SQL)
def test_raw_schema_sql_is_rejected_by_the_raw_allowlist(sql: str) -> None:
    with pytest.raises(RawSqlForbidden):
        assert_raw_sql_allowed(sql)


# --- the allowlist still permits narrow, safe raw data statements -------------


@pytest.mark.parametrize(
    "sql",
    [
        "SELECT 1",
        "INSERT INTO audit_events (id) VALUES ('AUD-1')",  # append-only: appending is fine
        "UPDATE signals SET note = 'x' WHERE id = 1",
        "DELETE FROM signal_candidates WHERE stale",
        "CREATE INDEX ix_signals_created_at ON signals (created_at)",
        "COMMENT ON TABLE signals IS 'trade signals'",
    ],
)
def test_safe_raw_data_statements_are_allowed(sql: str) -> None:
    assert_raw_sql_allowed(sql)


@pytest.mark.parametrize(
    "sql",
    ["DELETE FROM audit_events", "DELETE FROM ONLY audit_events"],
)
def test_allowlisted_form_still_cannot_target_a_protected_table(sql: str) -> None:
    """DELETE is on the allowlist, but not against protected data."""
    with pytest.raises(ProtectedTableViolation):
        assert_raw_sql_allowed(sql)


# --- no false positives on Alembic-compiled DDL ------------------------------


@pytest.mark.parametrize(
    "sql",
    [
        "CREATE TABLE signals (id SERIAL NOT NULL, amount NUMERIC(18, 8), PRIMARY KEY (id))",
        "ALTER TABLE signals ADD COLUMN note TEXT",
        "CREATE TABLE alembic_version (version_num VARCHAR(32) NOT NULL)",
        "ALTER TABLE audit_events ADD COLUMN note TEXT",  # additive on protected is allowed
    ],
)
def test_connection_guard_still_allows_alembic_compiled_ddl(sql: str) -> None:
    """The connection guard must not reject DDL that Alembic legitimately compiled.

    The raw-SQL allowlist is deliberately stricter than the connection guard: schema DDL
    is forbidden in *hand-written* SQL but is exactly what a legitimate Alembic operation
    emits. Conflating the two would break every real migration.
    """
    assert_statement_allowed(sql)


def test_valid_typed_migration_still_passes_the_static_gate() -> None:
    source = """
import sqlalchemy as sa
from alembic import op


def upgrade() -> None:
    op.create_table(
        "payments",
        sa.Column("payment_record_id", sa.Uuid(), primary_key=True),
        sa.Column("amount", sa.Numeric(18, 8), nullable=False),
        sa.Column("currency", sa.Text(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
    )
"""
    assert check_source(source, "m.py") == []
