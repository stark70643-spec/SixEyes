"""Schema-parity tests for Research identifiers (ACR-0001, APPROVED).

Proves the Python grammars in ``app.domain.research.identity`` are identical to the
canonical JSON Schema patterns, and that generated codes validate against them.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import pytest

from app.domain.research.identity import (
    CAMPAIGN_CODE_PATTERN,
    GENERATION_CODE_PATTERN,
    GENOME_ID_PATTERN,
    format_campaign_code,
    format_generation_code,
)

pytestmark = pytest.mark.contract

_SCHEMA_PATH = Path(__file__).resolve().parents[4] / "schemas" / "research_identity.schema.json"


def _schema() -> dict[str, Any]:
    with _SCHEMA_PATH.open(encoding="utf-8") as handle:
        data: dict[str, Any] = json.load(handle)
    return data


def _pattern(field: str) -> str:
    properties: dict[str, Any] = _schema()["properties"]
    pattern: str = properties[field]["pattern"]
    return pattern


def test_schema_file_exists() -> None:
    assert _SCHEMA_PATH.is_file()


@pytest.mark.parametrize(
    ("field", "compiled"),
    [
        ("genome_id", GENOME_ID_PATTERN),
        ("campaign_id", CAMPAIGN_CODE_PATTERN),
        ("generation_id", GENERATION_CODE_PATTERN),
    ],
)
def test_python_pattern_matches_schema_pattern(field: str, compiled: re.Pattern[str]) -> None:
    assert compiled.pattern == _pattern(field)


def test_frozen_rc1_patterns_are_preserved() -> None:
    # Verbatim from Frozen RC1 / approved ACR-0001.
    assert _pattern("genome_id") == r"^#[A-Za-z0-9]{3,}$"
    assert _pattern("campaign_id") == r"^#CAMP-[0-9]{2,}$"
    assert _pattern("generation_id") == r"^GEN-[0-9]{2,}$"


@pytest.mark.parametrize("sequence", [1, 9, 10, 99, 100, 1234])
def test_generated_campaign_codes_validate_against_schema(sequence: int) -> None:
    code = format_campaign_code(sequence)
    assert re.fullmatch(_pattern("campaign_id"), code)


@pytest.mark.parametrize("sequence", [1, 9, 10, 99, 100, 1234])
def test_generated_generation_codes_validate_against_schema(sequence: int) -> None:
    code = format_generation_code(sequence)
    assert re.fullmatch(_pattern("generation_id"), code)


@pytest.mark.parametrize("value", ["#ABC", "#abc", "#AbC1", "#A1b2c3"])
def test_genome_id_is_case_sensitive_and_accepts_mixed_case(value: str) -> None:
    assert re.fullmatch(_pattern("genome_id"), value)


@pytest.mark.parametrize("value", ["#AB", "ABC", "#", "#AB_C", "#ABC ", "abc"])
def test_invalid_genome_ids_rejected_by_schema(value: str) -> None:
    assert not re.fullmatch(_pattern("genome_id"), value)


@pytest.mark.parametrize("value", ["CAMP-01", "#CAMP-1", "#CAMP-", "#camp-01"])
def test_invalid_campaign_codes_rejected_by_schema(value: str) -> None:
    assert not re.fullmatch(_pattern("campaign_id"), value)


@pytest.mark.parametrize("value", ["#GEN-01", "GEN-1", "GEN-", "gen-01"])
def test_invalid_generation_codes_rejected_by_schema(value: str) -> None:
    assert not re.fullmatch(_pattern("generation_id"), value)


def test_internal_record_id_fields_are_separate() -> None:
    properties = _schema()["properties"]
    for field in ("genome_record_id", "campaign_record_id", "generation_record_id"):
        assert field in properties
        assert "pattern" not in properties[field]  # opaque; not a public Research code
