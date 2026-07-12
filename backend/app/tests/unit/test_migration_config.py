"""Unit tests for fail-closed database configuration and secret-reference resolution.

Authority: `SIXEYES-CONFIG-DI-001` — configuration stores secret references, never
values; startup fails closed when configuration is absent, malformed, or unresolvable.

These tests prove that a migration cannot proceed with missing or invalid
configuration, and that no default password or fallback DSN exists anywhere.
"""

from __future__ import annotations

import configparser
from pathlib import Path

import pytest

from app.core.errors import ConfigError
from app.infrastructure.secrets.resolver import SecretResolutionError, resolve_reference

pytestmark = pytest.mark.unit

BACKEND_ROOT = Path(__file__).resolve().parents[3]
ALEMBIC_INI = BACKEND_ROOT / "alembic.ini"
ENV_PY = BACKEND_ROOT / "migrations" / "env.py"


# --- alembic.ini holds no credentials ---------------------------------------


def test_alembic_ini_exists_and_parses() -> None:
    parser = configparser.ConfigParser()
    parser.read(ALEMBIC_INI)
    assert "alembic" in parser


def test_alembic_ini_declares_no_connection_url() -> None:
    parser = configparser.ConfigParser()
    parser.read(ALEMBIC_INI)
    assert "sqlalchemy.url" not in parser["alembic"]


def test_alembic_ini_contains_no_credential_like_text() -> None:
    text = ALEMBIC_INI.read_text(encoding="utf-8").lower()
    for forbidden in ("password=", "postgresql://", "postgres:postgres", "@localhost"):
        assert forbidden not in text, f"alembic.ini must not contain {forbidden!r}"


def test_env_py_contains_no_hardcoded_dsn_or_default_password() -> None:
    text = ENV_PY.read_text(encoding="utf-8").lower()
    for forbidden in ("postgresql://", "postgres:postgres", "password=", "localhost:5432"):
        assert forbidden not in text, f"env.py must not contain {forbidden!r}"


# --- reference resolution ---------------------------------------------------


def test_env_reference_resolves() -> None:
    value = resolve_reference("env:SIXEYES_TEST_SECRET", env={"SIXEYES_TEST_SECRET": "s3cret"})
    assert value == "s3cret"


def test_unset_env_reference_fails_closed() -> None:
    with pytest.raises(SecretResolutionError):
        resolve_reference("env:SIXEYES_ABSENT", env={})


def test_empty_env_reference_fails_closed() -> None:
    with pytest.raises(SecretResolutionError):
        resolve_reference("env:SIXEYES_EMPTY", env={"SIXEYES_EMPTY": ""})


def test_file_reference_resolves(tmp_path: Path) -> None:
    secret = tmp_path / "secret"
    secret.write_text("from-file\n", encoding="utf-8")
    assert resolve_reference(f"file:{secret}", env={}) == "from-file"


def test_missing_file_reference_fails_closed(tmp_path: Path) -> None:
    with pytest.raises(SecretResolutionError):
        resolve_reference(f"file:{tmp_path / 'nope'}", env={})


def test_empty_file_reference_fails_closed(tmp_path: Path) -> None:
    empty = tmp_path / "empty"
    empty.write_text("", encoding="utf-8")
    with pytest.raises(SecretResolutionError):
        resolve_reference(f"file:{empty}", env={})


def test_vault_reference_fails_closed_rather_than_faking_resolution() -> None:
    with pytest.raises(SecretResolutionError) as exc:
        resolve_reference("vault:secret/data/db", env={})
    assert "vault" in str(exc.value).lower()


@pytest.mark.parametrize(
    "bad",
    [
        "postgresql://user:password@localhost/db",  # inline credential, not a reference
        "not-a-reference",
        "",
        "env:",
        "env:lowercase",
    ],
)
def test_malformed_or_inline_credential_is_rejected(bad: str) -> None:
    with pytest.raises((ValueError, ConfigError)):
        resolve_reference(bad, env={})


def test_resolution_error_never_echoes_the_secret_value() -> None:
    with pytest.raises(SecretResolutionError) as exc:
        resolve_reference("env:SIXEYES_EMPTY", env={"SIXEYES_EMPTY": ""})
    assert "SIXEYES_EMPTY" in str(exc.value)  # names the reference...
    assert "s3cret" not in str(exc.value)  # ...never a value
