"""CLI: statically verify every migration against SixEyes migration policy.

Authority: `SIXEYES-DATA-DB-001` §6, §7, §11.

This is the pre-execution enforcement gate. It parses each migration with ``ast`` and
rejects destructive operations against protected audit/event tables, unverifiable raw
SQL, floating-point money, and naive timestamps — before anything touches a database.

Run from the backend project (so the ``app`` package is importable):

    cd backend && uv run python ../tools/migration_check.py
    cd backend && uv run python ../tools/migration_check.py path/to/migration.py

Or via the Makefile: ``make migration-check``.

Exit codes: 0 = all migrations comply. 1 = at least one violation (fail closed).
"""

from __future__ import annotations

import sys
from pathlib import Path

from app.infrastructure.database.migration_policy import (
    PolicyViolation,
    check_directory,
    check_file,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_VERSIONS_DIR = REPO_ROOT / "backend" / "migrations" / "versions"


def main(argv: list[str]) -> int:
    violations: list[PolicyViolation] = []

    if argv:
        for raw in argv:
            violations.extend(check_file(Path(raw)))
        scanned = f"{len(argv)} file(s)"
    else:
        if not DEFAULT_VERSIONS_DIR.is_dir():
            print(f"ERROR: migrations directory not found: {DEFAULT_VERSIONS_DIR}")
            return 1
        count = len(list(DEFAULT_VERSIONS_DIR.glob("*.py")))
        violations.extend(check_directory(DEFAULT_VERSIONS_DIR))
        scanned = f"{count} migration(s)"

    if violations:
        print(f"MIGRATION POLICY: FAIL - {len(violations)} violation(s) in {scanned}\n")
        for violation in violations:
            print(f"  {violation}")
        print("\nNo bypass exists. Fix the migration, or use the governed emergency")
        print("mechanism in docs/MIGRATION_POLICY.md for destructive audit/event changes.")
        return 1

    print(f"MIGRATION POLICY: PASS - {scanned} comply.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
