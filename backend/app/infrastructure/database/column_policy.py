"""Column and naming policy constants — pure, no ORM import.

Authority: `SIXEYES-DATA-DB-001` §5 (identifiers), §6 (time), §7 (money).

These constants are deliberately kept free of any SQLAlchemy import so that the
**static** migration gate (`tools/migration_check.py`, `make migration-check`) can run
as a plain AST check — in CI, in a pre-commit hook, on a machine with no database
driver and no ORM installed. A policy gate that needs the ORM to boot is a policy gate
that gets skipped.

:mod:`app.infrastructure.database.naming` imports these and binds them to a SQLAlchemy
``MetaData``; the values live here, once.
"""

from __future__ import annotations

from typing import Final

#: Deterministic names for every constraint and index kind.
#:
#: Without a convention the database invents names that differ between environments, and
#: a downgrade cannot reliably find the object it must drop.
NAMING_CONVENTION: Final[dict[str, str]] = {
    "ix": "ix_%(table_name)s_%(column_0_N_name)s",
    "uq": "uq_%(table_name)s_%(column_0_N_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_N_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}

#: Floating-point types are never used for persisted money (§7). Binary floating point
#: cannot represent decimal money exactly; rounding error in a trading ledger is not
#: acceptable.
FORBIDDEN_MONEY_TYPES: Final[frozenset[str]] = frozenset(
    {
        "Float",
        "FLOAT",
        "REAL",
        "Real",
        "Double",
        "DOUBLE",
        "DOUBLE_PRECISION",
        "DoublePrecision",
    }
)

#: Column-name fragments that indicate a monetary or price value (§7).
MONETARY_NAME_HINTS: Final[frozenset[str]] = frozenset(
    {"price", "amount", "cost", "fee", "pnl", "balance", "equity", "profit", "loss"}
)

#: Column-name fragments that indicate a temporal value (§6).
TEMPORAL_NAME_HINTS: Final[frozenset[str]] = frozenset(
    {"_at", "timestamp", "time", "date", "expires", "occurred"}
)

#: SQLAlchemy temporal types that MUST be declared timezone-aware (§6).
#:
#: Includes dialect spellings (``postgresql.TIMESTAMP``) — the checker resolves the
#: canonical type name through import aliases, so ``from sqlalchemy import DateTime as
#: DT`` and ``postgresql.TIMESTAMP(timezone=False)`` are both caught.
ALLOWED_TEMPORAL_TYPES: Final[frozenset[str]] = frozenset(
    {"DateTime", "DATETIME", "TIMESTAMP", "TimeStamp"}
)

#: Fixed-precision types acceptable for persisted money (§7): *"Use fixed-precision
#: numeric fields."* A monetary column MUST resolve to one of these. §7 fixes **no**
#: precision or scale — price precision is "instrument-defined" — so the checker enforces
#: "is a fixed-precision numeric type", never a specific ``(precision, scale)``. Inventing
#: a scale here (an earlier CURRENCY_SCALE=8 did) contradicts §7 and DO_NOT_INVENT.
ALLOWED_MONEY_TYPES: Final[frozenset[str]] = frozenset({"Numeric", "NUMERIC", "DECIMAL", "Decimal"})
