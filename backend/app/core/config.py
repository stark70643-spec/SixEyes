"""Typed runtime configuration with documented precedence and fail-closed loading.

Governed by SIXEYES-CONFIG-DI-001 (Configuration and Dependency Injection).

Key rules honored here
----------------------
- Configuration stores secret **references**, never secret values. Any field whose
  name ends in ``_reference`` must be a reference form (``env:NAME`` / ``vault:PATH``
  / ``file:/path``) and must not contain an inline credential. Prohibited values
  fail closed.
- Only the three bootstrap secret references named in SIXEYES-CONFIG-DI-001 are
  permitted at bootstrap: Vault master-key reference, database bootstrap credential
  reference, and deployment identity reference.
- Strict models (``extra='forbid'``): unknown configuration keys fail closed.
- Startup fails closed on invalid schema, missing required fields, malformed values,
  or prohibited (secret-bearing) references.

Precedence (lowest wins first, highest wins last)
-------------------------------------------------
Per SIXEYES-CONFIG-DI-001::

    compiled defaults
    -> environment profile          (SIXEYES_* environment variables)
    -> versioned configuration file  (TOML)
    -> database configuration snapshot   (sourced from Milestone 3+; accepted here)
    -> approved runtime override         (sourced from later milestones; accepted here)

The merge mechanism implemented here is general over all five layers. In
Milestone 0 the database-snapshot and runtime-override layers have no source yet,
so callers pass ``None``; the mechanism is real, the sources arrive later. Nothing
here fabricates those sources.
"""

from __future__ import annotations

import os
import tomllib
from collections.abc import Mapping
from pathlib import Path
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator

from app.core.env_keys import ENV_PREFIX, ENV_SECTION_SEP, parse_environment_profile
from app.core.errors import ConfigError
from app.core.references import validate_reference

__all__ = [
    "ENV_PREFIX",
    "ENV_SECTION_SEP",
    "PRECEDENCE",
    "RuntimeProfile",
    "compiled_defaults",
    "environment_profile",
    "load_runtime_profile",
    "merge_layers",
    "versioned_config_file",
]

# Ordered precedence, lowest priority first. Documented and asserted in tests.
PRECEDENCE: tuple[str, ...] = (
    "compiled_defaults",
    "environment_profile",
    "versioned_config_file",
    "database_snapshot",
    "runtime_override",
)


def _validate_reference(value: str) -> str:
    """Thin wrapper so Pydantic validators call the shared strict validator."""
    return validate_reference(value)


class StrictModel(BaseModel):
    """Base model that forbids unknown fields (fail closed on extras)."""

    model_config = ConfigDict(extra="forbid", frozen=True)


class BootstrapConfig(StrictModel):
    """The only secret references permitted at bootstrap (SIXEYES-CONFIG-DI-001)."""

    vault_master_key_reference: str
    database_bootstrap_credential_reference: str
    deployment_identity_reference: str

    @field_validator(
        "vault_master_key_reference",
        "database_bootstrap_credential_reference",
        "deployment_identity_reference",
    )
    @classmethod
    def _refs(cls, v: str) -> str:
        return _validate_reference(v)


class DatabaseConfig(StrictModel):
    url_reference: str
    pool_size: int = Field(default=10, ge=1)
    max_overflow: int = Field(default=20, ge=0)
    statement_timeout_ms: int = Field(default=30000, ge=1000)

    @field_validator("url_reference")
    @classmethod
    def _ref(cls, v: str) -> str:
        return _validate_reference(v)


class RedisConfig(StrictModel):
    url_reference: str
    default_ttl_seconds: int = Field(default=300, ge=1)

    @field_validator("url_reference")
    @classmethod
    def _ref(cls, v: str) -> str:
        return _validate_reference(v)


class ObjectStorageConfig(StrictModel):
    """Local stand-in is MinIO (D-3); production is any S3-compatible store."""

    endpoint_reference: str
    access_key_reference: str
    secret_key_reference: str
    bucket: str = Field(min_length=1)
    region: str = "us-east-1"
    secure: bool = False

    @field_validator("endpoint_reference", "access_key_reference", "secret_key_reference")
    @classmethod
    def _refs(cls, v: str) -> str:
        return _validate_reference(v)


class VaultConfig(StrictModel):
    master_key_reference: str
    encryption_version: str = "v1"
    require_authenticated_encryption: bool = True

    @field_validator("master_key_reference")
    @classmethod
    def _ref(cls, v: str) -> str:
        return _validate_reference(v)


class EventTransportConfig(StrictModel):
    # D-2: IN_MEMORY for Milestones 0-2; REDIS_STREAMS from Milestone 3.
    transport: Literal["IN_MEMORY", "REDIS_STREAMS", "KAFKA", "NATS"] = "IN_MEMORY"
    outbox_enabled: bool = True
    dead_letter_enabled: bool = True


class ObservabilityConfig(StrictModel):
    service_name: str = "sixeyes-backend"
    metrics_enabled: bool = True
    tracing_enabled: bool = True


class RuntimeProfile(StrictModel):
    """Top-level typed runtime configuration."""

    environment: Literal["development", "test", "staging", "production"]
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    bootstrap: BootstrapConfig
    database: DatabaseConfig
    redis: RedisConfig
    object_storage: ObjectStorageConfig
    vault: VaultConfig
    events: EventTransportConfig = EventTransportConfig()
    observability: ObservabilityConfig = ObservabilityConfig()


# --------------------------------------------------------------------------- #
# Layer sourcing and merge
# --------------------------------------------------------------------------- #
def compiled_defaults() -> dict[str, Any]:
    """Non-secret compiled defaults. Secret references are never defaulted."""
    return {
        "log_level": "INFO",
        "events": {"transport": "IN_MEMORY", "outbox_enabled": True, "dead_letter_enabled": True},
        "observability": {"service_name": "sixeyes-backend"},
    }


def environment_profile(env: Mapping[str, str]) -> dict[str, Any]:
    """Parse ``SIXEYES_*`` variables into a nested dict, failing closed.

    Delegates to :func:`app.core.env_keys.parse_environment_profile`, which rejects
    malformed keys, duplicate normalized paths, and scalar-versus-nested collisions
    with ``ConfigError`` rather than silently normalizing or overwriting them.
    """
    return parse_environment_profile(env)


def versioned_config_file(path: str | os.PathLike[str] | None) -> dict[str, Any]:
    if path is None:
        return {}
    p = Path(path)
    if not p.exists():
        raise ConfigError(f"configuration file not found: {p}")
    try:
        with p.open("rb") as fh:
            data = tomllib.load(fh)
    except (tomllib.TOMLDecodeError, OSError) as exc:
        raise ConfigError(f"invalid configuration file {p}: {exc}") from exc
    return data


def _deep_merge(base: dict[str, Any], overlay: Mapping[str, Any]) -> dict[str, Any]:
    result = dict(base)
    for key, value in overlay.items():
        if isinstance(value, Mapping) and isinstance(result.get(key), dict):
            result[key] = _deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def merge_layers(layers: list[dict[str, Any]]) -> dict[str, Any]:
    """Deep-merge ordered layers, lowest priority first."""
    merged: dict[str, Any] = {}
    for layer in layers:
        merged = _deep_merge(merged, layer)
    return merged


def load_runtime_profile(
    *,
    env: Mapping[str, str] | None = None,
    config_file: str | os.PathLike[str] | None = None,
    database_snapshot: Mapping[str, Any] | None = None,
    runtime_override: Mapping[str, Any] | None = None,
) -> RuntimeProfile:
    """Load and validate the runtime profile. Fails closed on any problem.

    Layers are applied in the order defined by ``PRECEDENCE``. The
    ``database_snapshot`` and ``runtime_override`` layers have no source in
    Milestone 0 and default to empty.
    """
    env_map = os.environ if env is None else env
    layers = [
        compiled_defaults(),
        environment_profile(env_map),
        versioned_config_file(config_file),
        dict(database_snapshot or {}),
        dict(runtime_override or {}),
    ]
    merged = merge_layers(layers)
    try:
        return RuntimeProfile(**merged)
    except ValidationError as exc:
        # Fail closed with a single, non-secret-leaking error surface.
        raise ConfigError(f"invalid runtime configuration: {exc.error_count()} error(s)") from exc
