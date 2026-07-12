"""Architecture-stage theoretical Signal outcome tests."""

from datetime import UTC, datetime, timedelta
from decimal import Decimal

from app.services.theoretical_signal_outcome import (
    PriceEvent,
    track_long_first_touch,
)


def test_no_entry_expires_without_entry() -> None:
    now = datetime.now(UTC)
    result = track_long_first_touch(
        events=[
            PriceEvent(now, Decimal("105")),
            PriceEvent(now + timedelta(minutes=1), Decimal("106")),
        ],
        entry_low=Decimal("99"),
        entry_high=Decimal("101"),
        stop=Decimal("95"),
        tp1=Decimal("105"),
        tp2=Decimal("110"),
        expiry_time=now + timedelta(minutes=5),
    )
    assert result.state == "EXPIRED_NO_ENTRY"
    assert result.entry_achieved is False


def test_tp2_outcome() -> None:
    now = datetime.now(UTC)
    result = track_long_first_touch(
        events=[
            PriceEvent(now, Decimal("100")),
            PriceEvent(now + timedelta(minutes=1), Decimal("105")),
            PriceEvent(now + timedelta(minutes=2), Decimal("110")),
        ],
        entry_low=Decimal("99"),
        entry_high=Decimal("101"),
        stop=Decimal("95"),
        tp1=Decimal("105"),
        tp2=Decimal("110"),
        expiry_time=now + timedelta(minutes=5),
    )
    assert result.tp1_reached is True
    assert result.tp2_reached is True
    assert result.state == "TP2_REACHED"
