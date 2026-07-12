"""Mandatory static policy preflight for every migration run.

Authority: `SIXEYES-DATA-DB-001 §6, §7, §11`.

This lives in the application package, not inside ``migrations/env.py``, for one
specific reason: ``env.py`` is exec'd by Alembic and cannot be imported by a test.
Anything defined only inside it is therefore unverifiable. By putting the preflight (and
the connection listener, in :mod:`app.infrastructure.database.migration_guard`) in real
modules, a test can prove that ``env.py`` actually wired them up — rather than proving
only that an identically-named function exists somewhere.

``env.py`` calls :func:`run_static_preflight` before **both** the online and the offline
(``--sql``) run, so neither ``alembic upgrade head`` nor ``alembic upgrade head --sql``
can execute a migration that has not passed policy. A gate that lives only in a `make`
target is a gate that gets skipped the first time someone runs `alembic` directly.
"""

from __future__ import annotations

from pathlib import Path

from app.infrastructure.database.migration_policy import check_directory

#: The migrations shipped with the backend. ``env.py`` is at ``backend/migrations/``.
VERSIONS_DIR: Path = Path(__file__).resolve().parents[3] / "migrations" / "versions"


class MigrationPolicyError(RuntimeError):
    """Raised when a migration violates policy. Aborts the run before anything executes."""


def run_static_preflight(versions_dir: Path | None = None) -> None:
    """Statically check every migration. Raise before any SQL is emitted or executed.

    Raises:
        MigrationPolicyError: at least one migration violates policy (fail closed).
    """
    target = VERSIONS_DIR if versions_dir is None else versions_dir
    violations = check_directory(target)
    if not violations:
        return

    detail = "\n".join(f"  {violation}" for violation in violations)
    raise MigrationPolicyError(
        f"migration policy preflight FAILED - {len(violations)} violation(s):\n{detail}\n\n"
        "No migration SQL has been emitted or executed. There is no bypass; fix the "
        "migration, or use the governed emergency mechanism in docs/MIGRATION_POLICY.md."
    )
