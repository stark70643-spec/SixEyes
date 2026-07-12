"""Unit tests for strict secret-reference validation (offline; pure stdlib)."""

from __future__ import annotations

from typing import Any

import pytest

from app.core.references import validate_reference

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "value",
    [
        "env:DATABASE_URL",
        "env:VAULT_MASTER_KEY",
        "env:_LEADING_UNDERSCORE",
        "env:A1",
        "vault:secret/data/master",
        "vault:kv/sixeyes/db",
        "vault:single",
        "file:/run/secrets/vault_key",
        "file:/etc/sixeyes/db.ref",
    ],
)
def test_valid_references_pass(value: str) -> None:
    assert validate_reference(value) == value


@pytest.mark.parametrize(
    "value",
    [
        "plainsecret",
        "postgrespassword",
        "miniosecretkey",
        "AKIAIOSFODNN7EXAMPLE",
        "sk-live-abcdef0123456789ABCDEF",
        "DATABASE_URL",
        "postgres://user:pass@host:5432/db",
        "http://host/x",
    ],
)
def test_bare_and_credential_values_rejected(value: str) -> None:
    with pytest.raises(ValueError):
        validate_reference(value)


@pytest.mark.parametrize("value", ["env:", "vault:", "file:"])
def test_empty_scheme_targets_rejected(value: str) -> None:
    with pytest.raises(ValueError):
        validate_reference(value)


@pytest.mark.parametrize(
    "value",
    [
        "env: DATABASE_URL",
        "env:DATABASE URL",
        "env:DATABASE_URL\n",
        "vault:secret/\tdata",
        "file:/run/sec rets/key",
    ],
)
def test_whitespace_and_control_characters_rejected(value: str) -> None:
    with pytest.raises(ValueError):
        validate_reference(value)


@pytest.mark.parametrize(
    "value",
    [
        "env:lowercase_name",
        "env:Mixed_Case",
        "env:1LEADING_DIGIT",
        "env:HAS-DASH",
        "env:HAS.DOT",
        "env:secret/path",
    ],
)
def test_env_grammar_rejects_non_canonical_names(value: str) -> None:
    with pytest.raises(ValueError):
        validate_reference(value)


@pytest.mark.parametrize(
    "value",
    [
        "vault:https://host/x",
        "vault:/leading/slash",
        "vault:secret//data",
        "vault:secret/./data",
        "vault:secret/../data",
        "vault:..",
        "vault:secret/data?query=1",
        "vault:secret/data#frag",
        "vault:user@host/path",
    ],
)
def test_vault_grammar_rejects_bad_paths(value: str) -> None:
    with pytest.raises(ValueError):
        validate_reference(value)


@pytest.mark.parametrize(
    "value",
    [
        "file:relative/path",
        "file:file:///etc/x",
        "file:/etc/../secrets/key",
        "file:/etc/./key",
        "file:/etc//key",
        "file:/etc/key?x=1",
        "file:/etc/key#frag",
        "file:/etc/key@host",
    ],
)
def test_file_grammar_rejects_bad_paths(value: str) -> None:
    with pytest.raises(ValueError):
        validate_reference(value)


def test_empty_and_non_string_rejected() -> None:
    bad_values: list[Any] = ["", None, 12345]
    for value in bad_values:
        with pytest.raises(ValueError):
            validate_reference(value)


def test_error_message_does_not_leak_value() -> None:
    secret = "sk-live-TOPSECRET-should-not-appear"
    try:
        validate_reference(secret)
    except ValueError as exc:
        assert secret not in str(exc)
    else:  # pragma: no cover - must raise
        raise AssertionError("expected ValueError")
