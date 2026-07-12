"""Typed configuration contracts.

Architecture-stage code only.
"""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, SecretStr


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class DatabaseConfig(StrictModel):
    url_reference: str
    pool_size: int = Field(default=10, ge=1)
    max_overflow: int = Field(default=20, ge=0)
    statement_timeout_ms: int = Field(default=30000, ge=1000)


class RedisConfig(StrictModel):
    url_reference: str
    default_ttl_seconds: int = Field(default=300, ge=1)


class VaultConfig(StrictModel):
    master_key_reference: str
    encryption_version: str = "v1"
    require_authenticated_encryption: bool = True


class EventTransportConfig(StrictModel):
    transport: Literal["IN_MEMORY", "REDIS_STREAMS", "KAFKA", "NATS"]
    outbox_enabled: bool = True
    dead_letter_enabled: bool = True


class RuntimeProfile(StrictModel):
    environment: Literal["development", "test", "staging", "production"]
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    database: DatabaseConfig
    redis: RedisConfig
    vault: VaultConfig
    events: EventTransportConfig
