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


# --- Rev4 Finding 2: authored raw SQL — narrow reviewed templates -------------
# Reads/CTEs/VALUES/COPY/SET refused; permitted DML forbids subqueries, unreviewed
# casts, OPERATOR(), and non-pg_catalog functions. Verified in the prototype matrix.


AUTHORED_REFUSED_FORMS = [
    # standalone reads / CTEs / VALUES / view logic
    "SELECT dblink_exec('h', 'x')",
    "SELECT * FROM some_view",
    "VALUES (dblink_exec('a', 'b'))",
    "WITH x AS (SELECT 1) SELECT * FROM x",
    "WITH x AS (DELETE FROM audit_events) SELECT 1",
    "INSERT INTO t SELECT * FROM evil_view",
    "UPDATE t SET x = (SELECT dblink_exec('a', 'b'))",
    # execution vectors in permitted DML
    "INSERT INTO t (a) VALUES (dblink_exec('a', 'b'))",
    "INSERT INTO t (a) VALUES (public.coalesce(1, 2))",
    "SELECT 1 OPERATOR(public.@@) 2",
    "CREATE INDEX ix ON t (evil_fn(x))",
    # bulk I/O and command execution
    "COPY (SELECT 1) TO '/tmp/x'",
    "COPY t FROM PROGRAM 'x'",
    # security-sensitive session changes
    "SET ROLE admin",
    "SET SESSION AUTHORIZATION bob",
    "SET session_replication_role = replica",
    "SET search_path = public, evil",
    "SET statement_timeout = 0",
    # raw schema DDL bypasses the typed money/UTC checks
    "CREATE TABLE payments (amount FLOAT)",
]


@pytest.mark.parametrize("sql", AUTHORED_REFUSED_FORMS)
def test_authored_forms_are_refused(sql: str) -> None:
    # DisallowedFunctionSql / DataModifyingCteForbidden subclass RawSqlForbidden;
    # COPY ... FROM PROGRAM is ProceduralSqlForbidden.
    with pytest.raises((RawSqlForbidden, ProceduralSqlForbidden)):
        assert_raw_sql_allowed(sql)


@pytest.mark.parametrize("sql", AUTHORED_REFUSED_FORMS)
def test_authored_forms_are_refused_by_the_static_gate(sql: str) -> None:
    source = f'from alembic import op\n\n\ndef upgrade() -> None:\n    op.execute("""{sql}""")\n'
    violations = check_source(source, "m.py")
    assert any(v.rule in ("RAW_SQL_FORBIDDEN", "PROCEDURAL_SQL") for v in violations), violations


# cast / :: type policy on the authored path (in a permitted UPDATE expression context)
CAST_TYPE_CASES = [
    ("cast(x AS numeric(18, 2))", False),
    ("cast(x AS text)", False),
    ("cast(x AS timestamptz)", False),
    ("cast(x AS timestamp with time zone)", False),
    ("cast(x AS timestamp(6) with time zone)", False),
    ("cast(x AS double precision)", True),
    ("cast(x AS real)", True),
    ("cast(x AS timestamp)", True),
    ("cast(x AS timestamp without time zone)", True),
    ("cast(x AS time)", True),
    ("cast(x AS public.evil_type)", True),
    ('cast(x AS "evil_type")', True),
    ("x::numeric", False),
    ("x::timestamptz", False),
    ("x::timestamp", True),
    ("x::double precision", True),
    ("x::public.evil_type", True),
    ("x::unknown_type", True),
    ('x::"evil"', True),
]


@pytest.mark.parametrize("expr, reject", CAST_TYPE_CASES)
def test_authored_cast_type_policy(expr: str, reject: bool) -> None:
    sql = f"UPDATE signals SET v = {expr} WHERE id = 1"
    if reject:
        with pytest.raises(RawSqlForbidden):
            assert_raw_sql_allowed(sql)
    else:
        assert_raw_sql_allowed(sql)


# function / special-form qualification on the authored path
KEYWORD_QUAL_CASES = [
    ("coalesce(a, b)", False),
    ("nullif(a, b)", False),
    ("greatest(a, b)", False),
    ("least(a, b)", False),
    ("substring(x FROM 1 FOR 2)", False),
    ("pg_catalog.lower(x)", False),
    ("public.coalesce(a, b)", True),
    ("evil.substring(x, 1, 2)", True),
    ('"coalesce"(a, b)', True),
    ("pg_catalog.coalesce(a, b)", True),
    ("coalesce(dblink_exec('a', 'b'), 1)", True),
    ("lower(x)", True),  # unqualified allowlisted still refused
    ("count(x)", True),
]


@pytest.mark.parametrize("expr, reject", KEYWORD_QUAL_CASES)
def test_authored_function_and_special_form_policy(expr: str, reject: bool) -> None:
    sql = f"UPDATE signals SET v = {expr} WHERE id = 1"
    if reject:
        with pytest.raises(RawSqlForbidden):
            assert_raw_sql_allowed(sql)
    else:
        assert_raw_sql_allowed(sql)


@pytest.mark.parametrize(
    "sql",
    [
        "SELECT 1",  # the one reviewed read template
        "INSERT INTO audit_events (id) VALUES ('AUD-1')",
        "UPDATE signals SET note = 'x' WHERE id = 1",
        "DELETE FROM signal_candidates WHERE stale",
        "CREATE INDEX ix_signals_created_at ON signals (created_at)",
        "CREATE UNIQUE INDEX uq_x ON signals (a, b)",
        "COMMENT ON TABLE signals IS 'trade signals'",
        "INSERT INTO myschema.t (a, b) VALUES (1, 2)",
        "UPDATE signals SET v = cast(x AS numeric(18, 2)) WHERE id = 1",
    ],
)
def test_authored_narrow_templates_are_allowed(sql: str) -> None:
    assert_raw_sql_allowed(sql)


# ---------------------------------------------------------------------------
# Rev4 F2 correction (surfaced by the F7 live run): the online connection
# listener also sees SQLAlchemy/Alembic's OWN reflection SQL, which calls
# read-only pg_catalog introspection functions. Those must pass, or no online
# `alembic upgrade` can run. Dangerous catalog functions must STILL be rejected,
# and the new names must still require pg_catalog qualification.
# ---------------------------------------------------------------------------

#: The shape of SQLAlchemy 2.0's ``has_table`` query that Alembic runs at the start of every
#: online migration. Before the fix this was rejected on ``pg_catalog.pg_table_is_visible``.
REFLECTION_HAS_TABLE_SQL = (
    "SELECT pg_catalog.pg_class.relname FROM pg_catalog.pg_class "
    "JOIN pg_catalog.pg_namespace ON pg_catalog.pg_namespace.oid "
    "= pg_catalog.pg_class.relnamespace "
    "WHERE pg_catalog.pg_class.relname = 'alembic_version' "
    "AND pg_catalog.pg_table_is_visible(pg_catalog.pg_class.oid)"
)

#: Each reviewed read-only introspection function, qualified as the framework emits it.
INTROSPECTION_ALLOWED = [
    "SELECT pg_catalog.format_type(a, b)",
    "SELECT pg_catalog.pg_get_constraintdef(oid)",
    "SELECT pg_catalog.pg_get_expr(adbin, adrelid)",
    "SELECT pg_catalog.pg_get_indexdef(indexrelid)",
    "SELECT pg_catalog.pg_get_serial_sequence('t', 'c')",
    "SELECT pg_catalog.pg_get_viewdef(oid)",
    "SELECT pg_catalog.pg_table_is_visible(relid)",
    "SELECT pg_catalog.pg_type_is_visible(oid)",
    "SELECT pg_catalog.version()",
]


@pytest.mark.parametrize("sql", [REFLECTION_HAS_TABLE_SQL, *INTROSPECTION_ALLOWED])
def test_reflection_introspection_functions_are_allowed(sql: str) -> None:
    """Framework reflection SQL passes the online listener (else no migration can run)."""
    assert_statement_allowed(sql)


#: Destructive / side-effecting catalog functions that must remain rejected even though they
#: live in pg_catalog: reading them into the allowlist would defeat the whole guard.
DANGEROUS_STILL_REJECTED = [
    "SELECT pg_catalog.pg_read_file('/etc/passwd')",
    "SELECT pg_catalog.pg_terminate_backend(123)",
    "SELECT pg_catalog.lo_import('/etc/passwd')",
    "SELECT pg_catalog.setval('s', 1)",
]


@pytest.mark.parametrize("sql", DANGEROUS_STILL_REJECTED)
def test_dangerous_pg_catalog_functions_are_still_rejected(sql: str) -> None:
    with pytest.raises(RawSqlForbidden):
        assert_statement_allowed(sql)


#: The introspection names are allowed ONLY as ``pg_catalog.<fn>``; the search_path-shadowing
#: defense must still reject them unqualified, wrongly-schemaed, or quoted.
INTROSPECTION_STILL_NEEDS_QUALIFICATION = [
    "SELECT pg_table_is_visible(oid)",  # unqualified: could resolve to public.pg_table_is_visible
    "SELECT public.pg_table_is_visible(oid)",  # wrong schema
    'SELECT pg_catalog."pg_table_is_visible"(oid)',  # quoted name
]


@pytest.mark.parametrize("sql", INTROSPECTION_STILL_NEEDS_QUALIFICATION)
def test_introspection_names_still_require_pg_catalog_qualification(sql: str) -> None:
    with pytest.raises(RawSqlForbidden):
        assert_statement_allowed(sql)
