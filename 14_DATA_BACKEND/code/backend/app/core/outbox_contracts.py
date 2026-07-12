"""Transactional outbox contract models.

Architecture-stage code only.
"""

from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class OutboxStatus(str, Enum):
    PENDING = "PENDING"
    CLAIMED = "CLAIMED"
    PUBLISHED = "PUBLISHED"
    FAILED_RETRYABLE = "FAILED_RETRYABLE"
    FAILED_PERMANENT = "FAILED_PERMANENT"
    DEAD_LETTERED = "DEAD_LETTERED"


class OutboxEvent(StrictModel):
    event_id: str
    aggregate_type: str
    aggregate_id: str
    event_type: str
    event_version: int = Field(ge=1)
    payload: dict
    headers: dict = {}
    created_at: datetime
    available_at: datetime
    published_at: datetime | None = None
    attempt_count: int = Field(default=0, ge=0)
    last_error: str | None = None
    status: OutboxStatus = OutboxStatus.PENDING


class IdempotencyRecord(StrictModel):
    key_hash: str
    scope: str
    request_fingerprint: str
    response_reference: str | None = None
    created_at: datetime
    expires_at: datetime
    status: str
