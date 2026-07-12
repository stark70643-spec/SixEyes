"""Unit tests for the prefixed ID generator (offline; pure stdlib)."""

from __future__ import annotations

from collections.abc import Callable
from datetime import UTC, datetime, timedelta

import pytest

from app.core.clock import FixedClock
from app.core.errors import IdError
from app.core.ids import ID_PREFIXES, IdGenerator, PrefixedIdGenerator

pytestmark = pytest.mark.unit


def _zero_entropy(n: int) -> bytes:
    return b"\x00" * n


def _gen(
    clock: FixedClock,
    entropy: Callable[[int], bytes] = _zero_entropy,
) -> PrefixedIdGenerator:
    return PrefixedIdGenerator(clock=clock, entropy=entropy)


def test_id_format() -> None:
    gen = _gen(FixedClock(datetime(2026, 7, 12, tzinfo=UTC)))
    sig = gen.new_id("SIG")
    prefix, _, token = sig.partition("-")
    assert prefix == "SIG"
    assert len(token) == 12 + 16  # ts hex + rand hex
    int(token, 16)  # token is valid hex


def test_unknown_prefix_rejected() -> None:
    gen = _gen(FixedClock(datetime(2026, 7, 12, tzinfo=UTC)))
    with pytest.raises(IdError):
        gen.new_id("XXX")


def test_all_registered_prefixes_accepted() -> None:
    gen = _gen(FixedClock(datetime(2026, 7, 12, tzinfo=UTC)))
    for prefix in ID_PREFIXES:
        assert gen.new_id(prefix).startswith(f"{prefix}-")


def test_time_sortable() -> None:
    clock = FixedClock(datetime(2026, 7, 12, tzinfo=UTC))
    gen = _gen(clock)
    earlier = gen.new_id("TRD")
    clock.advance(timedelta(milliseconds=5))
    later = gen.new_id("TRD")
    assert earlier.split("-")[1] < later.split("-")[1]


def test_deterministic_with_injected_clock_and_entropy() -> None:
    clock = FixedClock(datetime(2026, 7, 12, tzinfo=UTC))
    a = _gen(clock).new_id("ACC")
    b = _gen(clock).new_id("ACC")
    assert a == b


def test_collision_resistant_within_same_millisecond() -> None:
    clock = FixedClock(datetime(2026, 7, 12, tzinfo=UTC))
    counter = {"n": 0}

    def counting_entropy(n: int) -> bytes:
        counter["n"] += 1
        return counter["n"].to_bytes(n, "big")

    gen = PrefixedIdGenerator(clock=clock, entropy=counting_entropy)
    ids = {gen.new_id("EVT") for _ in range(100)}
    assert len(ids) == 100


def test_entropy_wrong_length_rejected() -> None:
    clock = FixedClock(datetime(2026, 7, 12, tzinfo=UTC))

    def short_entropy(n: int) -> bytes:
        return b"\x00" * 7

    def long_entropy(n: int) -> bytes:
        return b"\x00" * 9

    with pytest.raises(IdError):
        PrefixedIdGenerator(clock=clock, entropy=short_entropy).new_id("SIG")
    with pytest.raises(IdError):
        PrefixedIdGenerator(clock=clock, entropy=long_entropy).new_id("SIG")


def test_entropy_exact_length_accepted() -> None:
    clock = FixedClock(datetime(2026, 7, 12, tzinfo=UTC))

    def eight_bytes(n: int) -> bytes:
        return b"\x01" * 8

    gen = PrefixedIdGenerator(clock=clock, entropy=eight_bytes)
    assert gen.new_id("SIG").split("-")[1].endswith("01" * 8)


def test_canonical_id_length_preserved() -> None:
    gen = _gen(FixedClock(datetime(2026, 7, 12, tzinfo=UTC)))
    token = gen.new_id("TRD").split("-")[1]
    assert len(token) == 28  # 12 ts hex + 16 rand hex, fixed


def test_protocol_conformance() -> None:
    gen: IdGenerator = _gen(FixedClock(datetime(2026, 1, 1, tzinfo=UTC)))
    assert isinstance(gen, IdGenerator)
    assert gen.new_id("SIG").startswith("SIG-")
