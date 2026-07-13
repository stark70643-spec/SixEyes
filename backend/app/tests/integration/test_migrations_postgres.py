"""End-to-end migration tests against a real PostgreSQL.

Authority: `SIXEYES-DATA-DB-001 §11`.

These prove the guard works **through the real machinery** — the static preflight, the
offline (`--sql`) path, and the SQLAlchemy connection listener during an actual
`alembic upgrade` — not by calling `assert_statement_allowed()` directly. A test that
calls the guard function itself proves only that the function works; it does not prove
the function is *wired in*. These tests wire a genuinely malicious revision into the
revision graph and prove it is stopped, and that protected data survives untouched.

They run against the **Phase 0.2 verified Docker stack** in an isolated throwaway
database that is dropped afterwards. The Phase 0.2 application database, its data, and
the persistence markers are never touched.
"""

from __future__ import annotations

import io
import os
import uuid
from collections.abc import Callable, Iterator
from pathlib import Path

import pytest
import sqlalchemy as sa
from alembic import command
from alembic.config import Config

pytestmark = [pytest.mark.integration]

BACKEND_ROOT = Path(__file__).resolve().parents[3]
ALEMBIC_INI = BACKEND_ROOT / "alembic.ini"
VERSIONS_DIR = BACKEND_ROOT / "migrations" / "versions"

#: Operator-facing admin URL for the verified Phase 0.2 PostgreSQL. Deliberately OUTSIDE
#: the ``SIXEYES_`` namespace so the strict RuntimeProfile parser never consumes it as an
#: unknown field. Never defaulted (no DSN in code).
ADMIN_URL_ENV = "MIGTEST_POSTGRES_ADMIN_URL"

#: The throwaway DB DSN reaches env.py through this NON-``SIXEYES_`` variable, named by
#: ``SIXEYES_DATABASE__URL_REFERENCE=env:MIGTEST_DB_URL``. The secret resolver reads any
#: variable name; keeping the target outside ``SIXEYES_`` prevents it from polluting the
#: runtime profile (which forbids unknown fields and would otherwise fail closed).
DB_URL_ENV = "MIGTEST_DB_URL"

#: Legacy names that MUST NOT reach RuntimeProfile: they are ``SIXEYES_``-prefixed, so if
#: they linger in the operator's shell the profile parser rejects them. Scrubbed before
#: every test (see ``_isolated_migration_env``).
_LEGACY_ENV_VARS = ("SIXEYES_TEST_POSTGRES_ADMIN_URL", "SIXEYES_TEST_DB_URL")

#: A genuinely malicious revision: it truncates a protected audit table via raw SQL.
MALICIOUS_REVISION = '''"""malicious test revision - must never be applied

Revision ID: 9999_malicious
Revises: 0001_baseline
"""

from __future__ import annotations

from collections.abc import Sequence

from alembic import op

revision: str = "9999_malicious"
down_revision: str | None = "0001_baseline"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.execute("TRUNCATE TABLE audit_events")


def downgrade() -> None:
    pass
'''


#: The Rev3 audit's procedural bypass, as a real revision. A previous guard emitted this.
PROCEDURAL_REVISION = '''"""procedural malicious revision - must never be applied

Revision ID: 9998_procedural
Revises: 0001_baseline
"""

from __future__ import annotations

from collections.abc import Sequence

from alembic import op

revision: str = "9998_procedural"
down_revision: str | None = "0001_baseline"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.execute("DO $$ BEGIN EXECUTE \'TRUNCATE TABLE audit_events\'; END $$;")


def downgrade() -> None:
    pass
'''


#: Every throwaway database name carries this exact prefix. The create/terminate/drop
#: paths operate on nothing else, so the application database can never be affected.
_THROWAWAY_PREFIX = "sixeyes_migtest_"

#: A complete, valid SIXEYES_* environment so env.py's load_runtime_profile() succeeds.
#: Every value is a harmless placeholder *reference string* except the database reference,
#: which points at MIGTEST_DB_URL (set per test to the throwaway DSN). None of the
#: placeholders is ever resolved — env.py resolves only ``database.url_reference``.
_BASE_MIGRATION_ENV = {
    "SIXEYES_ENVIRONMENT": "test",
    "SIXEYES_BOOTSTRAP__VAULT_MASTER_KEY_REFERENCE": "env:PLACEHOLDER_VAULT_KEY",
    "SIXEYES_BOOTSTRAP__DATABASE_BOOTSTRAP_CREDENTIAL_REFERENCE": "env:PLACEHOLDER_DB_BOOTSTRAP",
    "SIXEYES_BOOTSTRAP__DEPLOYMENT_IDENTITY_REFERENCE": "env:PLACEHOLDER_DEPLOY_ID",
    "SIXEYES_DATABASE__URL_REFERENCE": f"env:{DB_URL_ENV}",
    "SIXEYES_REDIS__URL_REFERENCE": "env:PLACEHOLDER_REDIS_URL",
    "SIXEYES_OBJECT_STORAGE__ENDPOINT_REFERENCE": "env:PLACEHOLDER_MINIO_ENDPOINT",
    "SIXEYES_OBJECT_STORAGE__ACCESS_KEY_REFERENCE": "env:PLACEHOLDER_MINIO_ACCESS",
    "SIXEYES_OBJECT_STORAGE__SECRET_KEY_REFERENCE": "env:PLACEHOLDER_MINIO_SECRET",
    "SIXEYES_OBJECT_STORAGE__BUCKET": "sixeyes-migtest",
    "SIXEYES_VAULT__MASTER_KEY_REFERENCE": "env:PLACEHOLDER_VAULT_KEY",
}


class _SecretUrl(str):
    """A DSN that behaves as a normal connection string but whose ``repr`` MASKS the
    password, so a pytest traceback, fixture-value header, or log line can never expose
    credentials (F7 requirement). SQLAlchemy and the secret resolver consume the real
    string value via the underlying characters; only its display form is masked."""

    __slots__ = ()

    def __repr__(self) -> str:
        masked = sa.engine.make_url(str.__str__(self)).render_as_string(hide_password=True)
        return repr(masked)


def _admin_url() -> _SecretUrl:
    url = os.environ.get(ADMIN_URL_ENV)
    if not url:
        pytest.skip(
            f"{ADMIN_URL_ENV} is not set. Start the Phase 0.2 stack (`make up`) and "
            "export an admin URL; see `make migration-test`."
        )
    return _SecretUrl(url)


def _new_throwaway_db_name() -> str:
    return f"{_THROWAWAY_PREFIX}{uuid.uuid4().hex[:12]}"


def _assert_safe_throwaway(db_name: str, admin_url: str) -> None:
    """Fail closed unless ``db_name`` is a dedicated throwaway that is neither a system
    database nor the application database named in the admin URL."""
    assert db_name.startswith(_THROWAWAY_PREFIX), f"not a throwaway name: {db_name!r}"
    assert db_name not in ("postgres", "template0", "template1"), db_name
    admin_db = sa.engine.make_url(admin_url).database
    assert db_name != admin_db, "refusing to operate on the admin/application database"


def _admin_exec(maint_url: str, sql: str, params: dict[str, str] | None = None) -> None:
    """Run one admin statement on the ``postgres`` maintenance DB; dispose in finally."""
    engine = sa.create_engine(maint_url, isolation_level="AUTOCOMMIT")
    try:
        with engine.connect() as conn:
            conn.execute(sa.text(sql), params or {})
    finally:
        engine.dispose()


@pytest.fixture(autouse=True)
def _isolated_migration_env(monkeypatch: pytest.MonkeyPatch) -> None:
    """Set a complete, valid SIXEYES_* env for every test (auto-restored on teardown).

    Legacy ``SIXEYES_TEST_*`` variables are scrubbed first. They are ``SIXEYES_``-prefixed,
    so if they lingered in the operator's shell the strict RuntimeProfile parser would
    reject them as unknown fields and every online/offline test would fail closed for the
    wrong reason. The throwaway DSN reaches env.py only through the NON-``SIXEYES_``
    ``MIGTEST_DB_URL``, named by ``SIXEYES_DATABASE__URL_REFERENCE``.
    """
    for legacy in _LEGACY_ENV_VARS:
        monkeypatch.delenv(legacy, raising=False)
    for key, value in _BASE_MIGRATION_ENV.items():
        monkeypatch.setenv(key, value)


@pytest.fixture
def temp_database() -> Iterator[str]:
    """Create an isolated throwaway database and always drop it afterwards.

    Admin operations run against the ``postgres`` maintenance database, never the
    application database. The name is a dedicated ``sixeyes_migtest_*`` and is safety-
    checked before creation and before the drop. Cleanup runs even if the fixture body
    or the test raises; the drop targets only the generated database.
    """
    admin_url = _admin_url()
    db_name = _new_throwaway_db_name()
    _assert_safe_throwaway(db_name, admin_url)
    maint_url = _SecretUrl(
        sa.engine.make_url(admin_url).set(database="postgres").render_as_string(hide_password=False)
    )

    created = False
    try:
        _admin_exec(maint_url, f'CREATE DATABASE "{db_name}"')
        created = True
        target = sa.engine.make_url(admin_url).set(database=db_name)
        yield _SecretUrl(target.render_as_string(hide_password=False))
    finally:
        if created:
            _assert_safe_throwaway(db_name, admin_url)  # re-verify before dropping
            _admin_exec(
                maint_url,
                "SELECT pg_terminate_backend(pid) FROM pg_stat_activity "
                "WHERE datname = :db AND pid <> pg_backend_pid()",
                {"db": db_name},
            )
            _admin_exec(maint_url, f'DROP DATABASE IF EXISTS "{db_name}"')


@pytest.fixture
def malicious_revision() -> Iterator[Path]:
    """Write a malicious revision into the versions directory; remove it afterwards."""
    path = VERSIONS_DIR / "9999_malicious.py"
    path.write_text(MALICIOUS_REVISION, encoding="utf-8")
    try:
        yield path
    finally:
        path.unlink(missing_ok=True)


@pytest.fixture
def _cfg(monkeypatch: pytest.MonkeyPatch) -> Callable[[str], Config]:
    """Factory: build an Alembic config pointed at the throwaway DB via the approved
    reference path. The throwaway DSN is set on ``MIGTEST_DB_URL`` through monkeypatch so
    teardown reliably restores it (no untracked global environment mutation)."""

    def make(database_url: str) -> Config:
        monkeypatch.setenv(DB_URL_ENV, database_url)
        cfg = Config(str(ALEMBIC_INI))
        cfg.set_main_option("script_location", str(BACKEND_ROOT / "migrations"))
        return cfg

    return make


def _table_exists(url: str, table: str) -> bool:
    engine = sa.create_engine(url)
    try:
        return bool(sa.inspect(engine).has_table(table))
    finally:
        engine.dispose()


def _current_revision(url: str) -> str | None:
    engine = sa.create_engine(url)
    try:
        if not sa.inspect(engine).has_table("alembic_version"):
            return None
        with engine.connect() as conn:
            row = conn.execute(sa.text("SELECT version_num FROM alembic_version")).fetchone()
        return None if row is None else str(row[0])
    finally:
        engine.dispose()


def _seed_protected_table(url: str) -> None:
    """Create a protected audit table with a row, OUTSIDE the migration machinery.

    This is test setup, not a migration: it uses its own engine, so the migration guard
    (which is installed on the migration engine) does not apply. It gives the malicious
    revision something real to try to destroy.
    """
    engine = sa.create_engine(url)
    try:
        with engine.begin() as conn:
            conn.execute(sa.text("CREATE TABLE audit_events (id text PRIMARY KEY)"))
            conn.execute(sa.text("INSERT INTO audit_events (id) VALUES ('AUD-KEEPME')"))
    finally:
        engine.dispose()


def _audit_rows(url: str) -> list[str]:
    engine = sa.create_engine(url)
    try:
        with engine.connect() as conn:
            rows = conn.execute(sa.text("SELECT id FROM audit_events ORDER BY id")).fetchall()
        return [str(row[0]) for row in rows]
    finally:
        engine.dispose()


# --- round-trip -------------------------------------------------------------


def test_upgrade_head_creates_no_domain_tables(
    temp_database: str, _cfg: Callable[[str], Config]
) -> None:
    command.upgrade(_cfg(temp_database), "head")

    assert _table_exists(temp_database, "alembic_version")
    assert _current_revision(temp_database) == "0001_baseline"

    engine = sa.create_engine(temp_database)
    try:
        tables = set(sa.inspect(engine).get_table_names())
    finally:
        engine.dispose()
    assert tables == {"alembic_version"}, f"baseline must create no domain tables: {tables}"


def test_downgrade_base_round_trip(temp_database: str, _cfg: Callable[[str], Config]) -> None:
    cfg = _cfg(temp_database)
    command.upgrade(cfg, "head")
    assert _current_revision(temp_database) == "0001_baseline"

    command.downgrade(cfg, "base")
    assert _current_revision(temp_database) is None


def test_second_upgrade_head_proves_repeatability(
    temp_database: str, _cfg: Callable[[str], Config]
) -> None:
    cfg = _cfg(temp_database)

    command.upgrade(cfg, "head")
    first = _current_revision(temp_database)

    command.downgrade(cfg, "base")
    assert _current_revision(temp_database) is None

    command.upgrade(cfg, "head")
    second = _current_revision(temp_database)

    assert first == second == "0001_baseline"


def test_upgrade_fails_closed_without_configuration(
    temp_database: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    """With no database reference configured, the migration must fail, not guess."""
    cfg = Config(str(ALEMBIC_INI))
    cfg.set_main_option("script_location", str(BACKEND_ROOT / "migrations"))

    # Remove the database reference (monkeypatch restores it on teardown).
    monkeypatch.delenv("SIXEYES_DATABASE__URL_REFERENCE", raising=False)
    monkeypatch.delenv(DB_URL_ENV, raising=False)

    with pytest.raises(Exception, match=r"(?i)database|config|reference|unresolved"):
        command.upgrade(cfg, "head")


# --- END-TO-END: a malicious revision is stopped by the real machinery -------


def test_static_gate_rejects_malicious_revision(malicious_revision: Path) -> None:
    """`make migration-check` (the static gate) rejects it.

    The malicious revision uses raw ``op.execute("TRUNCATE ...")``. As of Rev4 F2, raw
    TRUNCATE is not even an allowed raw-SQL form, so it is refused as RAW_SQL_FORBIDDEN
    before the protected-table analysis. Either rule means the revision is stopped; the
    assertion is on rejection of this file, not on which rule fired first.
    """
    from app.infrastructure.database.migration_policy import check_directory

    violations = check_directory(VERSIONS_DIR)
    malicious = [v for v in violations if "9999_malicious" in v.path]
    assert malicious, violations
    assert any(v.rule in ("PROTECTED_TABLE", "RAW_SQL_FORBIDDEN") for v in malicious), malicious


def test_offline_sql_mode_rejects_malicious_revision_before_emitting(
    temp_database: str, malicious_revision: Path, _cfg: Callable[[str], Config]
) -> None:
    """`alembic upgrade --sql` must abort BEFORE emitting any destructive SQL."""
    cfg = _cfg(temp_database)

    with pytest.raises(Exception, match=r"(?i)policy|protected|audit") as exc:
        command.upgrade(cfg, "head", sql=True)

    assert "audit_events" in str(exc.value) or "policy" in str(exc.value).lower()


def test_online_upgrade_rejects_malicious_revision_and_data_survives(
    temp_database: str, _cfg: Callable[[str], Config]
) -> None:
    """PREFLIGHT-ENABLED proof: a real `alembic upgrade head` is rejected BEFORE any
    statement executes, and protected data is untouched.

    The malicious revision is planted only AFTER the baseline is applied and a protected
    row is seeded, so the mandatory whole-directory preflight has a clean tree to reach
    baseline and then refuses the malicious head upgrade before opening the migration's
    write path. The connection listener is proven independently, with the preflight
    deliberately disabled, by
    ``test_online_listener_rejects_procedural_revision_and_data_survives`` — the two tests
    exercise the two distinct enforcement layers.
    """
    cfg = _cfg(temp_database)

    # Baseline first (clean tree), then plant a protected table with a row in it.
    command.upgrade(cfg, "0001_baseline")
    _seed_protected_table(temp_database)
    assert _audit_rows(temp_database) == ["AUD-KEEPME"]

    # Only now does the malicious revision (TRUNCATE audit_events) enter the tree.
    malicious_path = VERSIONS_DIR / "9999_malicious.py"
    malicious_path.write_text(MALICIOUS_REVISION, encoding="utf-8")
    try:
        # The real upgrade must be refused by the preflight, before any SQL is executed.
        with pytest.raises(Exception, match=r"(?i)policy|protected|audit|forbidden"):
            command.upgrade(cfg, "head")
    finally:
        malicious_path.unlink(missing_ok=True)

    # The protected table and its data are unchanged.
    assert _table_exists(temp_database, "audit_events")
    assert _audit_rows(temp_database) == ["AUD-KEEPME"]

    # The malicious revision was never stamped.
    assert _current_revision(temp_database) == "0001_baseline"


def test_runtime_listener_blocks_destructive_sql_on_a_live_connection(
    temp_database: str, _cfg: Callable[[str], Config]
) -> None:
    """The listener rejects destructive SQL on a real engine.

    This tests the listener's *behaviour* in isolation. It deliberately does NOT claim to
    prove wiring — attaching the listener by hand proves nothing about env.py. Wiring is
    proven separately by `test_env_online_registers_and_invokes_the_guard_listener`, which
    spies on the guard during a real `alembic upgrade` and requires env.py to have
    registered it.
    """
    from app.infrastructure.database.migration_guard import (
        ProtectedTableViolation,
        guard_before_cursor_execute,
    )

    command.upgrade(_cfg(temp_database), "head")
    _seed_protected_table(temp_database)

    engine = sa.create_engine(temp_database)
    sa.event.listen(engine, "before_cursor_execute", guard_before_cursor_execute)
    try:
        with pytest.raises(ProtectedTableViolation), engine.begin() as conn:
            conn.execute(sa.text("TRUNCATE TABLE audit_events"))
    finally:
        engine.dispose()

    assert _audit_rows(temp_database) == ["AUD-KEEPME"]


# ---------------------------------------------------------------------------
# Rev3: prove the wiring, not just the functions
# ---------------------------------------------------------------------------


@pytest.fixture
def procedural_revision() -> Iterator[Path]:
    """Write the procedural malicious revision; remove it afterwards."""
    path = VERSIONS_DIR / "9998_procedural.py"
    path.write_text(PROCEDURAL_REVISION, encoding="utf-8")
    try:
        yield path
    finally:
        path.unlink(missing_ok=True)


def _seed_protected_row(url: str) -> None:
    """Create and populate a protected audit table with a row that must survive."""
    engine = sa.create_engine(url)
    try:
        with engine.begin() as conn:
            conn.execute(sa.text("CREATE TABLE IF NOT EXISTS audit_events (id TEXT PRIMARY KEY)"))
            conn.execute(
                sa.text(
                    "INSERT INTO audit_events (id) VALUES ('AUD-KEEPME') ON CONFLICT DO NOTHING"
                )
            )
    finally:
        engine.dispose()


def _protected_row_present(url: str) -> bool:
    engine = sa.create_engine(url)
    try:
        with engine.connect() as conn:
            row = conn.execute(
                sa.text("SELECT id FROM audit_events WHERE id = 'AUD-KEEPME'")
            ).fetchone()
            return row is not None
    finally:
        engine.dispose()


def test_env_online_registers_and_invokes_the_guard_listener(
    temp_database: str, monkeypatch: pytest.MonkeyPatch, _cfg: Callable[[str], Config]
) -> None:
    """Prove run_migrations_online() actually installs the listener on Alembic's engine.

    Previous revisions only proved the guard *function* worked, by attaching it manually
    to a test engine. That proves nothing about env.py. Here the guard's own checker is
    spied on, a **safe** real migration is run through Alembic, and the spy must fire —
    which can only happen if env.py registered the listener on the engine it built.
    """
    from app.infrastructure.database import migration_guard

    seen: list[str] = []
    real = migration_guard.assert_statement_allowed

    def spy(sql: str) -> None:
        seen.append(sql)
        real(sql)

    monkeypatch.setattr(migration_guard, "assert_statement_allowed", spy)

    cfg = _cfg(temp_database)
    command.upgrade(cfg, "head")

    assert seen, "env.py did not install the guard listener on the migration engine"
    assert any("alembic_version" in sql.lower() for sql in seen), (
        "the listener was installed but never saw the migration's own DDL"
    )


def test_online_listener_rejects_procedural_revision_and_data_survives(
    temp_database: str,
    procedural_revision: Path,
    monkeypatch: pytest.MonkeyPatch,
    _cfg: Callable[[str], Config],
) -> None:
    """With the static preflight disabled, the connection listener must still stop it.

    The preflight would normally reject this revision before a connection is opened. That
    is correct in production but means the preflight, not the listener, is doing the work.
    Disabling the preflight isolates the listener and proves defence in depth: even if the
    static gate were somehow bypassed, the statement never reaches the database.
    """
    from app.infrastructure.database import migration_preflight

    # Disable the preflight UP FRONT so it cannot be the gate under test. Every subsequent
    # `alembic upgrade` — including the one to baseline, whose seed needs a clean run while
    # the procedural revision already sits in the tree — then relies on the SQLAlchemy
    # connection listener alone, the true last line of defence.
    monkeypatch.setattr(migration_preflight, "run_static_preflight", lambda *a, **k: None)

    cfg = _cfg(temp_database)
    command.upgrade(cfg, "0001_baseline")
    _seed_protected_row(temp_database)

    with pytest.raises(Exception, match=r"(?i)procedural|forbidden|protected"):
        command.upgrade(cfg, "head")

    assert _protected_row_present(temp_database), "protected audit row was destroyed"
    assert _current_revision(temp_database) == "0001_baseline", (
        "the malicious revision was stamped despite being rejected"
    )


def test_offline_emits_no_sql_when_the_migration_is_rejected(
    temp_database: str, procedural_revision: Path, _cfg: Callable[[str], Config]
) -> None:
    """`--sql` must emit NOTHING when policy fails — not even partial output.

    A previous revision generated the SQL straight to the output and inspected it
    afterwards, by which time the destructive statement had already escaped. env.py now
    buffers into a private StringIO, validates the complete text, and only then writes.
    """
    buffer = io.StringIO()
    cfg = _cfg(temp_database)
    cfg.output_buffer = buffer

    with pytest.raises(Exception, match=r"(?i)procedural|forbidden|policy|protected"):
        command.upgrade(cfg, "head", sql=True)

    emitted = buffer.getvalue()
    assert "TRUNCATE" not in emitted.upper(), f"destructive SQL escaped to output: {emitted!r}"
    assert emitted == "", f"rejected migration emitted SQL: {emitted!r}"


def test_offline_buffer_validates_before_emitting_even_without_preflight(
    temp_database: str,
    procedural_revision: Path,
    monkeypatch: pytest.MonkeyPatch,
    _cfg: Callable[[str], Config],
) -> None:
    """Isolate the buffer: with preflight off, the buffered-SQL validation must still stop it."""
    from app.infrastructure.database import migration_preflight

    monkeypatch.setattr(migration_preflight, "run_static_preflight", lambda *a, **k: None)

    buffer = io.StringIO()
    cfg = _cfg(temp_database)
    cfg.output_buffer = buffer

    with pytest.raises(Exception, match=r"(?i)procedural|forbidden|protected"):
        command.upgrade(cfg, "head", sql=True)

    assert buffer.getvalue() == "", "SQL was emitted before validation completed"


def test_static_gate_rejects_the_procedural_revision(procedural_revision: Path) -> None:
    """`make migration-check` must reject it before it is ever run."""
    from app.infrastructure.database.migration_policy import check_directory

    violations = check_directory(VERSIONS_DIR)
    assert any(v.rule == "PROCEDURAL_SQL" for v in violations), violations


# ---------------------------------------------------------------------------
# Rev4 F5: DB-free regression guards. Marked `unit` so they run in the normal
# offline gate (no PostgreSQL / admin URL required) and never inherit the
# module's integration skip.
# ---------------------------------------------------------------------------


@pytest.mark.unit
def test_no_undefined_cfg_helper_reference() -> None:
    """The Rev3 typo (four dead NameErrors) must never return: no reference to a name
    that the module does not define."""
    import ast

    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    referenced = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
    dead = "_" + "alembic_cfg"  # avoid the literal in source so this test never self-matches
    assert dead not in referenced


@pytest.mark.unit
@pytest.mark.parametrize(
    "bad_name",
    ["sixeyes", "postgres", "template0", "template1", "", "migtest_x", "sixeyes_migtes"],
)
def test_assert_safe_throwaway_rejects_unsafe_names(bad_name: str) -> None:
    admin = "postgresql+psycopg://u:p@h:5432/sixeyes"
    with pytest.raises(AssertionError):
        _assert_safe_throwaway(bad_name, admin)


@pytest.mark.unit
def test_assert_safe_throwaway_rejects_the_admin_url_database() -> None:
    # Even a well-prefixed name is refused if it is the DB named in the admin URL.
    admin = "postgresql+psycopg://u:p@h:5432/sixeyes_migtest_collide"
    with pytest.raises(AssertionError):
        _assert_safe_throwaway("sixeyes_migtest_collide", admin)


@pytest.mark.unit
def test_new_throwaway_db_name_is_prefixed_and_accepted() -> None:
    name = _new_throwaway_db_name()
    assert name.startswith(_THROWAWAY_PREFIX)
    # A freshly generated throwaway name is accepted against a normal app-DB admin URL.
    _assert_safe_throwaway(name, "postgresql+psycopg://u:p@h:5432/sixeyes")
