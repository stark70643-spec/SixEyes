"""Unit tests for typed runtime configuration (offline; no I/O)."""

from __future__ import annotations

from pathlib import Path

import pytest

from app.core.config import (
    PRECEDENCE,
    RuntimeProfile,
    environment_profile,
    load_runtime_profile,
    merge_layers,
    versioned_config_file,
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


# --------------------------------------------------------------------------- #
# The versioned config-file layer.
#
# `versioned_config_file` was named in the PRECEDENCE assertion but never actually
# invoked, so the entire body was untested: a layer declared in the precedence order that
# nothing proved was read, merged, or failing closed.
# --------------------------------------------------------------------------- #


def test_no_config_file_yields_an_empty_layer() -> None:
    """The layer is optional. Absence contributes nothing; it is not an error."""
    assert versioned_config_file(None) == {}


def test_config_file_layer_is_read_and_applied(tmp_path: Path) -> None:
    """The declared layer must actually reach the profile.

    A precedence order that lists a layer nobody reads is a comment, not a mechanism.
    """
    config = tmp_path / "sixeyes.toml"
    config.write_text('log_level = "WARNING"\n', encoding="utf-8")

    assert versioned_config_file(config) == {"log_level": "WARNING"}

    profile = load_runtime_profile(env=_valid_env(), config_file=config)
    assert profile.log_level == "WARNING"  # overrides the compiled default of INFO


def test_config_file_is_overridden_by_runtime_override(tmp_path: Path) -> None:
    """PRECEDENCE order holds: runtime_override outranks the config file."""
    config = tmp_path / "sixeyes.toml"
    config.write_text('log_level = "WARNING"\n', encoding="utf-8")

    profile = load_runtime_profile(
        env=_valid_env(),
        config_file=config,
        runtime_override={"log_level": "ERROR"},
    )
    assert profile.log_level == "ERROR"


def test_missing_config_file_fails_closed(tmp_path: Path) -> None:
    """A named-but-absent file is a configuration error, never a silent empty layer.

    Silently treating it as `{}` would let a typo'd path boot the app on compiled
    defaults — exactly the "proceed with partial configuration" outcome
    SIXEYES-CONFIG-DI-001 forbids.
    """
    missing = tmp_path / "does_not_exist.toml"

    with pytest.raises(ConfigError, match="configuration file not found"):
        versioned_config_file(missing)

    with pytest.raises(ConfigError):
        load_runtime_profile(env=_valid_env(), config_file=missing)


def test_malformed_config_file_fails_closed(tmp_path: Path) -> None:
    """Unparsable TOML fails closed rather than yielding a partial dict."""
    config = tmp_path / "broken.toml"
    config.write_text("log_level = \n", encoding="utf-8")  # truncated value

    with pytest.raises(ConfigError, match="invalid configuration file") as caught:
        versioned_config_file(config)
    assert caught.value.__cause__ is not None  # chained from the TOML error, not swallowed

    with pytest.raises(ConfigError):
        load_runtime_profile(env=_valid_env(), config_file=config)


def test_unreadable_config_path_fails_closed(tmp_path: Path) -> None:
    """A path that exists but cannot be read as a file (here: a directory).

    `p.exists()` is true, so this reaches the `OSError` arm rather than the not-found arm —
    a distinct failure mode that must also fail closed instead of raising a raw
    `IsADirectoryError` at the caller.
    """
    directory = tmp_path / "config_dir.toml"
    directory.mkdir()

    with pytest.raises(ConfigError, match="invalid configuration file"):
        versioned_config_file(directory)
