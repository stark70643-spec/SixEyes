"""Unit tests for the mandatory static migration preflight (offline; pure stdlib).

`migration_preflight.py` sat at **0% coverage**: the offline suite never imported it, and
the only tests that touched it were the integration tests, which skip without PostgreSQL.
That is a bad place for a gate to hide. The preflight is what `migrations/env.py` calls
before **both** the online and the offline (`--sql`) run — it is the reason
`alembic upgrade head` cannot execute an unreviewed migration, and until now nothing
proved it worked unless a database happened to be available.

These tests exercise it directly, offline, with no database:

- a compliant tree returns cleanly;
- a violating tree raises `MigrationPolicyError` **before** anything is emitted or run;
- the shipped `backend/migrations/versions/` tree passes its own gate;
- the error surface tells the operator there is no bypass.

Authority: `SIXEYES-DATA-DB-001 §6, §7, §11`.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from app.infrastructure.database.migration_preflight import (
    VERSIONS_DIR,
    MigrationPolicyError,
    run_static_preflight,
)

pytestmark = pytest.mark.unit


COMPLIANT_MIGRATION = '''"""A compliant migration: additive, typed, no raw SQL."""

from __future__ import annotations

import sqlalchemy as sa
from alembic import op

revision = "0002_compliant"
down_revision = "0001_baseline"


def upgrade() -> None:
    op.add_column("signals", sa.Column("note", sa.Text(), nullable=True))


def downgrade() -> None:
    op.drop_column("signals", "note")
'''

# `drop_table` on a protected audit table — the exact thing the gate exists to stop.
PROTECTED_TABLE_MIGRATION = '''"""A migration that destroys the audit trail."""

from __future__ import annotations

from alembic import op

revision = "9999_malicious"
down_revision = "0001_baseline"


def upgrade() -> None:
    op.drop_table("audit_events")


def downgrade() -> None:
    pass
'''


def _write(versions_dir: Path, name: str, source: str) -> Path:
    path = versions_dir / name
    path.write_text(source, encoding="utf-8")
    return path


def test_compliant_tree_passes_silently(tmp_path: Path) -> None:
    """The happy path: a compliant migration is accepted without raising."""
    _write(tmp_path, "0002_compliant.py", COMPLIANT_MIGRATION)
    run_static_preflight(tmp_path)  # must not raise


def test_empty_tree_passes(tmp_path: Path) -> None:
    """No migrations is not a violation — it is simply nothing to check."""
    run_static_preflight(tmp_path)  # must not raise


def test_protected_table_drop_is_refused(tmp_path: Path) -> None:
    """`drop_table("audit_events")` must abort the run, fail-closed."""
    _write(tmp_path, "9999_malicious.py", PROTECTED_TABLE_MIGRATION)

    with pytest.raises(MigrationPolicyError) as caught:
        run_static_preflight(tmp_path)

    message = str(caught.value)
    assert "preflight FAILED" in message
    assert "audit_events" in message


def test_failure_states_that_nothing_was_executed(tmp_path: Path) -> None:
    """The operator must be told the run aborted *before* any SQL escaped.

    This is the difference between "your migration was rejected" and "your migration
    half-ran". The message has to say which.
    """
    _write(tmp_path, "9999_malicious.py", PROTECTED_TABLE_MIGRATION)

    with pytest.raises(MigrationPolicyError) as caught:
        run_static_preflight(tmp_path)

    message = str(caught.value)
    assert "No migration SQL has been emitted or executed" in message
    assert "There is no bypass" in message
    assert "docs/MIGRATION_POLICY.md" in message


def test_every_violation_is_reported_not_just_the_first(tmp_path: Path) -> None:
    """A gate that stops at the first violation makes the operator fix them one per run."""
    _write(tmp_path, "9998_malicious.py", PROTECTED_TABLE_MIGRATION.replace("9999", "9998"))
    _write(tmp_path, "9999_malicious.py", PROTECTED_TABLE_MIGRATION)

    with pytest.raises(MigrationPolicyError) as caught:
        run_static_preflight(tmp_path)

    message = str(caught.value)
    assert "2 violation(s)" in message
    assert "9998_malicious.py" in message
    assert "9999_malicious.py" in message


def test_a_compliant_migration_alongside_a_violation_still_fails(tmp_path: Path) -> None:
    """One bad migration poisons the run. The gate is not a majority vote."""
    _write(tmp_path, "0002_compliant.py", COMPLIANT_MIGRATION)
    _write(tmp_path, "9999_malicious.py", PROTECTED_TABLE_MIGRATION)

    with pytest.raises(MigrationPolicyError):
        run_static_preflight(tmp_path)


def test_policy_error_is_a_runtime_error() -> None:
    """Alembic surfaces it as an ordinary failure; nothing special has to catch it."""
    assert issubclass(MigrationPolicyError, RuntimeError)


def test_default_versions_dir_points_at_the_shipped_migrations() -> None:
    """`VERSIONS_DIR` must resolve to the real tree `env.py` will actually check.

    A preflight aimed at the wrong directory would pass every run while checking nothing.
    """
    assert VERSIONS_DIR.is_dir()
    assert VERSIONS_DIR.name == "versions"
    assert VERSIONS_DIR.parent.name == "migrations"
    assert (VERSIONS_DIR / "0001_baseline.py").is_file()


def test_the_shipped_migrations_pass_their_own_gate() -> None:
    """Called with no argument — exactly as `env.py` calls it — the real tree complies."""
    run_static_preflight()  # must not raise
