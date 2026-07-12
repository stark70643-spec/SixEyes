"""baseline

Establishes the migration baseline for SixEyes v3.

Revision ID: 0001_baseline
Revises: (none — this is the root revision)
Create Date: 2026-07-12

This migration is INTENTIONALLY EMPTY. It creates **no domain tables**.

Why an empty baseline
---------------------
`SIXEYES-ARCH-REPO-001 §11` (build order) and `SIXEYES-DATA-DB-001 §4`: relational
tables belong to the services that own them and are authored with those services
(Milestone 2+). Milestone 0 delivers the migration *machinery* — configuration
resolution, naming conventions, the protected-table guard, and the up/down round-trip
— not the schema.

Creating tables here to make the migration "look real" would be inventing schema ahead
of its owning service and would have to be unpicked later. The baseline instead does
what a baseline is for: it fixes the root of the revision graph so every future
migration has a deterministic, immutable ancestor, and it proves the whole toolchain
(config -> resolver -> engine -> guard -> alembic_version) works end to end.

Revision identity is immutable: ``0001_baseline`` is never renamed, renumbered, or
rewritten once merged. See `docs/MIGRATION_POLICY.md`.

Downgrade
---------
``downgrade()`` is a no-op and is safe here precisely because ``upgrade()`` created
nothing. This is the one case where a downgrade is trivially safe; do not generalize
it (`SIXEYES-DATA-DB-001 §11`: down migrations are not assumed safe).
"""

from __future__ import annotations

from collections.abc import Sequence

# revision identifiers, used by Alembic. IMMUTABLE once merged.
revision: str = "0001_baseline"
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Establish the baseline. No domain tables are created (see module docstring)."""


def downgrade() -> None:
    """Revert the baseline. No-op: ``upgrade()`` created nothing."""
