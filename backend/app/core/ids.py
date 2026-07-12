"""Stable, prefixed, time-sortable identifier generation.

Governed by SIXEYES-DATA-DB-001 §5 (public domain identifiers use stable prefixed
IDs; internal PKs may use a time-sortable unique identifier; no business logic
depends on sequential numeric IDs) and SIXEYES-CONFIG-DI-001 (ID generator is an
allowed shared interface, constructor-injected; no global service locator).

ID format
---------
``<PREFIX>-<TS><RAND>`` where:

- ``TS`` is the millisecond epoch as fixed-width 12-char lowercase hex, so lexical
  order equals chronological order (time-sortable).
- ``RAND`` is 16 lowercase hex chars (exactly 8 random bytes) for collision-resistant
  uniqueness within the same millisecond.

Determinism: the generator takes an injected ``Clock`` and an injected entropy
callable, so tests produce predictable IDs. The entropy callable must return exactly
8 bytes; anything else fails closed with ``IdError``. Pure standard library.

Note: this generator provides collision-*resistant* uniqueness via random suffixes.
It does not implement collision detection or a monotonic counter, so it makes no
absolute uniqueness guarantee.

Research identities are OUT OF SCOPE for this generator (ACR-0001, APPROVED)
---------------------------------------------------------------------------
``GEN`` and ``CAMP`` are deliberately **absent** from the prefix registry below.
Genome, Campaign, and Generation identifiers are public Research codes with their
own frozen grammars and are created ONLY by the dedicated Research-domain
generators in ``app.domain.research.identity``, backed by a transactional registry.
See ``docs/adr/ACR-0001-id-namespace-reconciliation.md``.
"""

from __future__ import annotations

import os
from collections.abc import Callable
from typing import Protocol, runtime_checkable

from app.core.clock import Clock
from app.core.errors import IdError

# Canonical public ID prefixes (SIXEYES-DATA-DB-001 §5), reconciled by ACR-0001.
# GEN and CAMP are intentionally excluded: they are Research codes, not generic
# time-sortable IDs. Requesting them raises IdError (guard-tested).
ID_PREFIXES: frozenset[str] = frozenset(
    {
        "SIG",  # Signal
        "TRD",  # Trade
        "ACC",  # Account
        "FRA",  # Funded account
        "BRA",  # Broker account
        "RULE",  # Rule profile
        "DS",  # Historical dataset
        "EVT",  # Event
        "AUD",  # Audit record
        "PLG",  # Plugin
        "PRV",  # Provider
        "AIM",  # AI model
        "GOD",  # God decision
        "GOV",  # Governance decision
        "RT",  # Runtime state
    }
)

# Prefixes that belong to the Research domain and must never be issued here.
RESEARCH_RESERVED_PREFIXES: frozenset[str] = frozenset({"GEN", "CAMP"})

_TS_HEX_WIDTH = 12  # 48 bits of milliseconds — sortable well beyond any realistic date
_RAND_BYTES = 8


@runtime_checkable
class IdGenerator(Protocol):
    def new_id(self, prefix: str) -> str: ...


class PrefixedIdGenerator:
    """Produces validated, time-sortable, prefixed identifiers."""

    def __init__(
        self,
        clock: Clock,
        entropy: Callable[[int], bytes] = os.urandom,
        *,
        prefixes: frozenset[str] = ID_PREFIXES,
    ) -> None:
        self._clock = clock
        self._entropy = entropy
        self._prefixes = prefixes

    def new_id(self, prefix: str) -> str:
        if prefix in RESEARCH_RESERVED_PREFIXES:
            raise IdError(f"{prefix!r} is a Research code; use app.domain.research.identity")
        if prefix not in self._prefixes:
            raise IdError(f"unknown ID prefix: {prefix!r}")
        millis = int(self._clock.now().timestamp() * 1000)
        if millis < 0:
            raise IdError("clock produced a negative epoch")
        ts_hex = format(millis, "x").rjust(_TS_HEX_WIDTH, "0")
        if len(ts_hex) > _TS_HEX_WIDTH:
            raise IdError("timestamp exceeds sortable width")
        rand = self._entropy(_RAND_BYTES)
        if not isinstance(rand, (bytes, bytearray)) or len(rand) != _RAND_BYTES:
            raise IdError(f"entropy callable must return exactly {_RAND_BYTES} bytes")
        rand_hex = bytes(rand).hex()
        return f"{prefix}-{ts_hex}{rand_hex}"
