"""Unit tests for the prefixed ID generator (offline; pure stdlib).

The example tests below pin fixed edge cases. The Hypothesis properties at the end pin the
*invariants* those examples only sample — most importantly time-sortability, which the
zero-padding exists to guarantee and which a single hardcoded 5 ms step cannot prove.
"""

from __future__ import annotations

from collections.abc import Callable
from datetime import UTC, datetime, timedelta

import pytest
from hypothesis import given
from hypothesis import strategies as st

from app.core.clock import FixedClock
from app.core.errors import IdError
from app.core.ids import ID_PREFIXES, IdGenerator, PrefixedIdGenerator

pytestmark = pytest.mark.unit

_TS_HEX_WIDTH = 12
_RAND_HEX_WIDTH = 16

# Instants that produce a non-negative epoch and leave room to advance without overflowing
# `datetime`. Below 1970 the generator fails closed by design (see the negative-epoch test).
_INSTANTS = st.datetimes(
    min_value=datetime(1970, 1, 2),
    max_value=datetime(9000, 1, 1),
    timezones=st.just(UTC),
)
_PREFIXES = st.sampled_from(sorted(ID_PREFIXES))
_ENTROPY_BYTES = st.binary(min_size=8, max_size=8)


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


def test_negative_epoch_rejected() -> None:
    """A pre-1970 clock fails closed rather than emitting an unsortable identifier.

    A negative epoch would format as a hex string with a leading `-`, breaking both the
    fixed 28-character token width and the lexicographic ordering the whole scheme rests
    on. A misconfigured clock must stop the generator, not silently corrupt the ID space.
    """
    gen = _gen(FixedClock(datetime(1969, 12, 31, 23, 59, tzinfo=UTC)))
    with pytest.raises(IdError, match="negative epoch"):
        gen.new_id("SIG")


# --------------------------------------------------------------------------- #
# Properties.
#
# The examples above sample fixed points. These pin the invariants across the whole input
# space. No `assume()` is used anywhere: the strategies are bounded so that every generated
# example is a valid input and none are filtered away.
# --------------------------------------------------------------------------- #


@given(instant=_INSTANTS, prefix=_PREFIXES, entropy=_ENTROPY_BYTES)
def test_property_id_format_is_invariant(instant: datetime, prefix: str, entropy: bytes) -> None:
    """For ANY instant, registered prefix and 8-byte entropy: `PREFIX-<28 hex chars>`.

    The fixed width is what makes IDs comparable as plain strings; a variable-width token
    would silently break every ordering the system does on them.
    """
    gen = PrefixedIdGenerator(clock=FixedClock(instant), entropy=lambda _n: entropy)
    identifier = gen.new_id(prefix)

    head, sep, token = identifier.partition("-")
    assert sep == "-"
    assert head == prefix
    assert len(token) == _TS_HEX_WIDTH + _RAND_HEX_WIDTH
    int(token, 16)  # the whole token is valid hex
    assert token[_TS_HEX_WIDTH:] == entropy.hex()


@given(
    instant=_INSTANTS,
    prefix=_PREFIXES,
    advance_ms=st.integers(min_value=1, max_value=1_000_000),
)
def test_property_timestamp_prefix_is_lexicographically_time_sortable(
    instant: datetime, prefix: str, advance_ms: int
) -> None:
    """Chronological order implies LEXICOGRAPHIC order of the timestamp prefix.

    This is the invariant zero-padding exists to guarantee, and the one the single 5 ms
    example cannot establish. Without the `rjust`, `format(millis, "x")` produces
    variable-width hex and a later instant can sort *before* an earlier one as a string —
    the exact failure a time-sortable ID scheme must never have.

    Entropy is held constant so the timestamp is the only thing that moves.
    """
    clock = FixedClock(instant)
    gen = _gen(clock)

    earlier = gen.new_id(prefix).split("-")[1][:_TS_HEX_WIDTH]
    clock.advance(timedelta(milliseconds=advance_ms))
    later = gen.new_id(prefix).split("-")[1][:_TS_HEX_WIDTH]

    assert len(earlier) == len(later) == _TS_HEX_WIDTH
    assert earlier < later


@given(instant=_INSTANTS, prefix=_PREFIXES, entropy=_ENTROPY_BYTES)
def test_property_generation_is_deterministic(
    instant: datetime, prefix: str, entropy: bytes
) -> None:
    """Same injected clock and entropy ⇒ identical ID. Determinism is the whole point.

    Replay and deterministic research fixtures depend on this: nothing may leak in from
    ambient state.
    """
    first = PrefixedIdGenerator(clock=FixedClock(instant), entropy=lambda _n: entropy)
    second = PrefixedIdGenerator(clock=FixedClock(instant), entropy=lambda _n: entropy)
    assert first.new_id(prefix) == second.new_id(prefix)


@given(
    instant=_INSTANTS,
    prefix=_PREFIXES,
    wrong_length=st.sampled_from([n for n in range(33) if n != 8]),
)
def test_property_entropy_of_any_wrong_length_is_rejected(
    instant: datetime, prefix: str, wrong_length: int
) -> None:
    """Exactly 8 bytes, always. Any other length fails closed (ACR-0001 correction).

    The example test checks 7 and 9; this sweeps 0-32. A short entropy source would
    quietly shrink the collision-resistant space while still producing a plausible ID.
    """
    gen = PrefixedIdGenerator(
        clock=FixedClock(instant),
        entropy=lambda _n: b"\x00" * wrong_length,
    )
    with pytest.raises(IdError, match="exactly 8 bytes"):
        gen.new_id(prefix)


@given(instant=_INSTANTS, entropy=_ENTROPY_BYTES)
def test_property_research_prefixes_are_never_issued(instant: datetime, entropy: bytes) -> None:
    """ACR-0001: `GEN` and `CAMP` belong to Research and must never come from here.

    Research codes are sequential and allocated transactionally; a time-sortable
    lookalike from this generator would be a counterfeit.
    """
    gen = PrefixedIdGenerator(clock=FixedClock(instant), entropy=lambda _n: entropy)
    for reserved in ("GEN", "CAMP"):
        with pytest.raises(IdError, match="Research code"):
            gen.new_id(reserved)
