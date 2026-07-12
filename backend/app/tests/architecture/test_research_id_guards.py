"""Guard tests: the generic ID generator must never issue Research codes.

Enforces approved ACR-0001 decision (a): GEN and CAMP are removed from the generic
PrefixedIdGenerator registry, and (b): Research codes come only from the dedicated
Research-domain generators.
"""

from __future__ import annotations

from datetime import UTC, datetime

import pytest

from app.core.clock import FixedClock
from app.core.errors import IdError
from app.core.ids import ID_PREFIXES, RESEARCH_RESERVED_PREFIXES, PrefixedIdGenerator

pytestmark = pytest.mark.architecture


def _generator() -> PrefixedIdGenerator:
    return PrefixedIdGenerator(clock=FixedClock(datetime(2026, 7, 12, tzinfo=UTC)))


@pytest.mark.parametrize("prefix", ["GEN", "CAMP"])
def test_generic_generator_rejects_research_prefixes(prefix: str) -> None:
    with pytest.raises(IdError):
        _generator().new_id(prefix)


@pytest.mark.parametrize("prefix", ["GEN", "CAMP"])
def test_research_prefixes_absent_from_registry(prefix: str) -> None:
    assert prefix not in ID_PREFIXES


def test_research_reserved_prefixes_declared() -> None:
    assert sorted(RESEARCH_RESERVED_PREFIXES) == ["CAMP", "GEN"]


def test_reserved_prefixes_disjoint_from_issuable_prefixes() -> None:
    assert not (RESEARCH_RESERVED_PREFIXES & ID_PREFIXES)


def test_generic_generator_cannot_emit_campaign_or_generation_shape() -> None:
    # Even the surviving prefixes must not produce a code matching Research grammars.
    generator = _generator()
    for prefix in sorted(ID_PREFIXES):
        value = generator.new_id(prefix)
        assert not value.startswith("#")
        assert not value.startswith("GEN-")
        assert not value.startswith("CAMP-")
