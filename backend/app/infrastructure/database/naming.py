"""SQLAlchemy MetaData carrying the canonical naming convention.

Authority: `SIXEYES-DATA-DB-001` §5 (identifiers), §6 (time), §7 (money).

The policy *values* live in :mod:`app.infrastructure.database.column_policy`, which is
ORM-free so the static migration gate can run without SQLAlchemy installed. This module
binds them to a ``MetaData`` for Alembic's ``target_metadata``. They are declared once
and re-exported here for convenience.
"""

from __future__ import annotations

from typing import Final

from sqlalchemy import MetaData

from app.infrastructure.database.column_policy import (
    CURRENCY_PRECISION,
    CURRENCY_SCALE,
    FORBIDDEN_MONEY_TYPES,
    MONETARY_NAME_HINTS,
    NAMING_CONVENTION,
)

__all__ = [
    "CURRENCY_PRECISION",
    "CURRENCY_SCALE",
    "FORBIDDEN_MONEY_TYPES",
    "MONETARY_NAME_HINTS",
    "NAMING_CONVENTION",
    "metadata",
]

#: The single ``MetaData`` used as Alembic's ``target_metadata``.
#:
#: Milestone 0 defines **no domain tables** (SIXEYES-ARCH-REPO-001 §11 build order;
#: tables arrive with their owning services, Milestone 2+). This MetaData is therefore
#: intentionally empty. It is real, not a placeholder: it carries the naming convention
#: that every future table inherits, and it makes ``target_metadata`` deterministic.
metadata: Final[MetaData] = MetaData(naming_convention=NAMING_CONVENTION)
