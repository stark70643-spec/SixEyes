"""Clock abstraction for deterministic, injectable time.

Governed by SIXEYES-CONFIG-DI-001 (Clock is an allowed shared interface,
constructor-injected; no global mutable service locator) and
SIXEYES-DATA-DB-001 §6 (all timestamps are timezone-aware UTC).

Pure standard library: no third-party dependency.
"""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import Protocol, runtime_checkable


@runtime_checkable
class Clock(Protocol):
    """A source of the current time. Implementations return tz-aware UTC."""

    def now(self) -> datetime: ...


class SystemClock:
    """Real wall-clock time, always timezone-aware UTC."""

    def now(self) -> datetime:
        return datetime.now(UTC)


class FixedClock:
    """Deterministic clock for tests. Time only moves when advanced explicitly."""

    def __init__(self, instant: datetime) -> None:
        if instant.tzinfo is None:
            raise ValueError("FixedClock requires a timezone-aware instant")
        self._instant = instant.astimezone(UTC)

    def now(self) -> datetime:
        return self._instant

    def advance(self, delta: timedelta) -> None:
        self._instant = self._instant + delta
