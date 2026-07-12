"""Unit tests for typed runtime configuration (offline; no I/O)."""

from __future__ import annotations

import pytest

from app.core.config import (
    PRECEDENCE,
    RuntimeProfile,
    environment_profile,
    load_runtime_profile,
    merge_layers,
)
from app.core.errors import ConfigError

pytestmark = pytest.mark.unit


def _valid_env() -> dict[str, str]:
    return {
        "SIXEYES_ENVIRONMENT": "development",
        "SIXEYES_BOOTSTRAP__VAULT_MASTER_KEY_REFERENCE": "env:VAULT_MASTER_KEY",
        "SIXEYES_BOOTSTRAP__DATABASE_BOOTSTRAP_CREDENTIAL_REFERENCE": "env:DATABASE_URL",
        "SIXEYES_BOOTSTRAP__DEPLOYMENT_IDENTITY_REFERENCE": "env:DEPLOYMENT_IDENTITY",
        "SIXEYES_DATABASE__URL_REFERENCE": "env:DATABASE_URL",
        "SIXEYES_REDIS__URL_REFERENCE": "env:REDIS_URL",
        "SIXEYES_OBJECT_STORAGE__ENDPOINT_REFERENCE": "env:MINIO_ENDPOINT",
        "SIXEYES_OBJECT_STORAGE__ACCESS_KEY_REFERENCE": "env:MINIO_ACCESS_KEY",
        "SIXEYES_OBJECT_STORAGE__SECRET_KEY_REFERENCE": "env:MINIO_SECRET_KEY",
        "SIXEYES_OBJECT_STORAGE__BUCKET": "sixeyes-data",
        "SIXEYES_VAULT__MASTER_KEY_REFERENCE": "env:VAULT_MASTER_KEY",
    }


def test_valid_profile_loads() -> None:
    profile = load_runtime_profile(env=_valid_env())
    assert isinstance(profile, RuntimeProfile)
    assert profile.environment == "development"
    assert profile.events.transport == "IN_MEMORY"  # D-2 default
    assert profile.database.pool_size == 10  # compiled/model default


def test_missing_required_fails_closed() -> None:
    env = _valid_env()
    del env["SIXEYES_BOOTSTRAP__VAULT_MASTER_KEY_REFERENCE"]
    with pytest.raises(ConfigError):
        load_runtime_profile(env=env)


def test_malformed_value_fails_closed() -> None:
    env = _valid_env()
    env["SIXEYES_ENVIRONMENT"] = "prod"  # not in the allowed Literal
    with pytest.raises(ConfigError):
        load_runtime_profile(env=env)


def test_prohibited_inline_secret_fails_closed() -> None:
    env = _valid_env()
    # Inline credential in a reference field must be rejected.
    env["SIXEYES_DATABASE__URL_REFERENCE"] = "postgres://user:s3cret@host:5432/db"
    with pytest.raises(ConfigError):
        load_runtime_profile(env=env)


def test_unknown_field_fails_closed() -> None:
    env = _valid_env()
    env["SIXEYES_DATABASE__NONSENSE_KEY"] = "x"
    with pytest.raises(ConfigError):
        load_runtime_profile(env=env)


def test_environment_profile_parses_nested_keys() -> None:
    parsed = environment_profile({"SIXEYES_DATABASE__POOL_SIZE": "7"})
    assert parsed == {"database": {"pool_size": "7"}}


def test_precedence_constant_order() -> None:
    assert PRECEDENCE == (
        "compiled_defaults",
        "environment_profile",
        "versioned_config_file",
        "database_snapshot",
        "runtime_override",
    )


def test_higher_layer_overrides_lower() -> None:
    merged = merge_layers(
        [
            {"log_level": "INFO", "database": {"pool_size": 10}},
            {"database": {"pool_size": 25}},  # higher layer
        ]
    )
    assert merged["database"]["pool_size"] == 25
    assert merged["log_level"] == "INFO"


def test_runtime_override_wins() -> None:
    profile = load_runtime_profile(
        env=_valid_env(),
        runtime_override={"log_level": "ERROR"},
    )
    assert profile.log_level == "ERROR"


def test_secret_reference_accepts_valid_forms() -> None:
    for ref in ("env:VAULT_MASTER_KEY", "vault:secret/data/master", "file:/run/secrets/key"):
        env = _valid_env()
        env["SIXEYES_VAULT__MASTER_KEY_REFERENCE"] = ref
        profile = load_runtime_profile(env=env)
        assert profile.vault.master_key_reference == ref


@pytest.mark.parametrize(
    "bad_ref",
    [
        "plainsecret",
        "AKIAIOSFODNN7EXAMPLE",
        "sk-live-abcdef0123456789",
        "postgres://user:pass@host:5432/db",
        "env:",
        "vault:",
        "file:",
    ],
)
def test_prohibited_reference_values_fail_closed(bad_ref: str) -> None:
    env = _valid_env()
    env["SIXEYES_DATABASE__URL_REFERENCE"] = bad_ref
    with pytest.raises(ConfigError):
        load_runtime_profile(env=env)
