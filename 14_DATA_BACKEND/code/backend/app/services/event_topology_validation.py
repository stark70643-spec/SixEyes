"""Canonical event-envelope and sequence validation."""

from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Envelope:
    event_id: str
    aggregate_id: str
    sequence_number: int
    occurred_at: datetime
    recorded_at: datetime
    idempotency_key: str
    payload_checksum: str


def validate_envelope(value: Envelope) -> tuple[str, ...]:
    errors: set[str] = set()
    if not value.event_id:
        errors.add("MISSING_EVENT_ID")
    if not value.aggregate_id:
        errors.add("MISSING_AGGREGATE_ID")
    if value.sequence_number < 0:
        errors.add("NEGATIVE_SEQUENCE")
    if value.recorded_at < value.occurred_at:
        errors.add("RECORDED_BEFORE_OCCURRED")
    if not value.idempotency_key:
        errors.add("MISSING_IDEMPOTENCY_KEY")
    if not value.payload_checksum:
        errors.add("MISSING_PAYLOAD_CHECKSUM")
    return tuple(sorted(errors))


def sequence_transition_valid(previous: int | None, current: int) -> bool:
    if current < 0:
        return False
    if previous is None:
        return True
    return current == previous + 1
