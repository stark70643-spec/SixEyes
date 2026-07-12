"""Unit tests for Research-domain identity (ACR-0001, APPROVED)."""

from __future__ import annotations

import pytest

from app.domain.research.identity import (
    CAMPAIGN_NAMESPACE,
    GENERATION_NAMESPACE,
    ResearchCodeAllocator,
    ResearchIdError,
    SequenceRegistry,
    format_campaign_code,
    format_generation_code,
    validate_campaign_code,
    validate_generation_code,
    validate_genome_id,
)

pytestmark = pytest.mark.unit


class FakeRegistry:
    """Test double for the transactional SequenceRegistry port."""

    def __init__(self) -> None:
        self.counters: dict[str, int] = {}
        self.calls: list[str] = []

    def reserve_next(self, namespace: str) -> int:
        self.calls.append(namespace)
        self.counters[namespace] = self.counters.get(namespace, 0) + 1
        return self.counters[namespace]


@pytest.mark.parametrize("value", ["#ABC", "#abc", "#AbC1", "#A1b2c3", "#XYZ789"])
def test_valid_genome_ids(value: str) -> None:
    assert validate_genome_id(value) == value


@pytest.mark.parametrize("value", ["#AB", "ABC", "#", "#AB_C", "#ABC-1", "abc", ""])
def test_invalid_genome_ids(value: str) -> None:
    with pytest.raises(ResearchIdError):
        validate_genome_id(value)


def test_genome_id_is_case_sensitive_and_never_case_folded() -> None:
    upper = validate_genome_id("#ABC")
    lower = validate_genome_id("#abc")
    assert upper == "#ABC"  # returned unchanged
    assert lower == "#abc"  # returned unchanged
    assert upper != lower  # distinct identities


@pytest.mark.parametrize("value", ["#CAMP-01", "#CAMP-99", "#CAMP-100"])
def test_valid_campaign_codes(value: str) -> None:
    assert validate_campaign_code(value) == value


@pytest.mark.parametrize("value", ["CAMP-01", "#CAMP-1", "#camp-01", "#CAMP-", "#CAMP-AB"])
def test_invalid_campaign_codes(value: str) -> None:
    with pytest.raises(ResearchIdError):
        validate_campaign_code(value)


@pytest.mark.parametrize("value", ["GEN-01", "GEN-42", "GEN-100"])
def test_valid_generation_codes(value: str) -> None:
    assert validate_generation_code(value) == value


@pytest.mark.parametrize("value", ["#GEN-01", "GEN-1", "gen-01", "GEN-", "GEN-AB"])
def test_invalid_generation_codes(value: str) -> None:
    with pytest.raises(ResearchIdError):
        validate_generation_code(value)


def test_format_codes_are_zero_padded_to_two_digits() -> None:
    assert format_campaign_code(1) == "#CAMP-01"
    assert format_generation_code(7) == "GEN-07"
    assert format_campaign_code(100) == "#CAMP-100"


@pytest.mark.parametrize("sequence", [0, -1])
def test_non_positive_sequence_rejected(sequence: int) -> None:
    with pytest.raises(ResearchIdError):
        format_campaign_code(sequence)
    with pytest.raises(ResearchIdError):
        format_generation_code(sequence)


def test_allocator_uses_transactional_registry() -> None:
    registry = FakeRegistry()
    allocator = ResearchCodeAllocator(registry)
    assert allocator.new_campaign_code() == "#CAMP-01"
    assert allocator.new_campaign_code() == "#CAMP-02"
    assert allocator.new_generation_code() == "GEN-01"
    assert registry.calls == [CAMPAIGN_NAMESPACE, CAMPAIGN_NAMESPACE, GENERATION_NAMESPACE]


def test_allocated_codes_are_unique() -> None:
    allocator = ResearchCodeAllocator(FakeRegistry())
    codes = {allocator.new_campaign_code() for _ in range(50)}
    assert len(codes) == 50


def test_registry_protocol_conformance() -> None:
    assert isinstance(FakeRegistry(), SequenceRegistry)
