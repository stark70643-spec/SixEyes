"""Unit tests for fail-closed environment-key parsing (offline; pure stdlib)."""

from __future__ import annotations

import pytest

from app.core.env_keys import parse_environment_items, parse_environment_profile
from app.core.errors import ConfigError

pytestmark = pytest.mark.unit


def test_valid_keys_parse_to_nested_paths() -> None:
    parsed = parse_environment_profile(
        {
            "SIXEYES_ENVIRONMENT": "development",
            "SIXEYES_DATABASE__POOL_SIZE": "7",
            "SIXEYES_OBJECT_STORAGE__BUCKET": "sixeyes-data",
        }
    )
    assert parsed == {
        "environment": "development",
        "database": {"pool_size": "7"},
        "object_storage": {"bucket": "sixeyes-data"},
    }


def test_non_sixeyes_variables_ignored() -> None:
    assert parse_environment_profile({"PATH": "/usr/bin", "HOME": "/root"}) == {}


def test_prefix_only_key_rejected() -> None:
    with pytest.raises(ConfigError):
        parse_environment_profile({"SIXEYES_": "x"})


def test_bare_prefix_without_separator_rejected() -> None:
    with pytest.raises(ConfigError):
        parse_environment_profile({"SIXEYES": "x"})


def test_empty_path_segment_rejected() -> None:
    with pytest.raises(ConfigError):
        parse_environment_profile({"SIXEYES_DATABASE____POOL_SIZE": "7"})


def test_leading_separator_rejected() -> None:
    with pytest.raises(ConfigError):
        parse_environment_profile({"SIXEYES___ENVIRONMENT": "development"})


def test_trailing_separator_rejected() -> None:
    with pytest.raises(ConfigError):
        parse_environment_profile({"SIXEYES_DATABASE__": "x"})


@pytest.mark.parametrize(
    "key",
    [
        "sixeyes_environment",
        "SixEyes_Environment",
        "SIXEYES_Database__Pool_Size",
        "SIXEYES_database__pool_size",
    ],
)
def test_non_canonical_casing_rejected(key: str) -> None:
    with pytest.raises(ConfigError):
        parse_environment_profile({key: "x"})


@pytest.mark.parametrize(
    "key",
    [
        "SIXEYES_DATABASE___POOL",
        "SIXEYES_DATABASE__POOL_",
        "SIXEYES_DATA-BASE__POOL_SIZE",
        "SIXEYES_DATABASE__POOL.SIZE",
    ],
)
def test_invalid_segment_rejected(key: str) -> None:
    with pytest.raises(ConfigError):
        parse_environment_profile({key: "x"})


def test_scalar_versus_nested_collision_rejected() -> None:
    with pytest.raises(ConfigError):
        parse_environment_profile(
            {
                "SIXEYES_DATABASE": "x",
                "SIXEYES_DATABASE__POOL_SIZE": "7",
            }
        )


def test_deep_scalar_versus_nested_collision_rejected() -> None:
    with pytest.raises(ConfigError):
        parse_environment_profile(
            {
                "SIXEYES_DATABASE__POOL": "x",
                "SIXEYES_DATABASE__POOL__SIZE": "7",
            }
        )


def test_duplicate_normalized_path_rejected() -> None:
    # Two raw variables must never resolve to the same normalized path.
    with pytest.raises(ConfigError):
        parse_environment_items(
            [
                ("SIXEYES_DATABASE__POOL_SIZE", "7"),
                ("SIXEYES_DATABASE__POOL_SIZE", "9"),
            ]
        )


def test_error_message_names_key_not_value() -> None:
    secret = "super-secret-value"
    try:
        parse_environment_profile({"SIXEYES_": secret})
    except ConfigError as exc:
        assert secret not in str(exc)
    else:  # pragma: no cover - must raise
        raise AssertionError("expected ConfigError")
