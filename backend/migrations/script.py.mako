"""${message}

Revision ID: ${up_revision}
Revises: ${down_revision | comma,n}
Create Date: ${create_date}

SixEyes migration checklist (SIXEYES-DATA-DB-001; see docs/MIGRATION_POLICY.md):

- Forward migrations are deterministic. No wall-clock or random values in DDL.
- Money/price columns: fixed-precision ``sa.Numeric(precision, scale)`` with an
  explicit currency column. NEVER ``sa.Float`` / ``REAL`` / ``DOUBLE PRECISION`` (§7).
- Timestamps: ``sa.DateTime(timezone=True)`` — timezone-aware UTC. Never naive (§6).
- Constraint and index names come from the naming convention; do not hand-name them.
- Internal primary keys stay distinct from public prefixed business codes (§5).
- Protected audit/event tables are never dropped, truncated, renamed away, or
  destructively replaced. The guard will reject it; there is no bypass.
- ``downgrade()`` is best-effort and is NOT assumed safe (§11). If a downgrade would
  lose data, say so here and raise in ``downgrade()`` rather than silently destroying.
"""

from __future__ import annotations

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic. Immutable once merged.
revision: str = ${repr(up_revision)}
down_revision: str | None = ${repr(down_revision)}
branch_labels: str | Sequence[str] | None = ${repr(branch_labels)}
depends_on: str | Sequence[str] | None = ${repr(depends_on)}


def upgrade() -> None:
    """Apply the schema change."""
    ${upgrades if upgrades else "pass"}


def downgrade() -> None:
    """Revert the schema change. Not assumed safe — see SIXEYES-DATA-DB-001 §11."""
    ${downgrades if downgrades else "pass"}
