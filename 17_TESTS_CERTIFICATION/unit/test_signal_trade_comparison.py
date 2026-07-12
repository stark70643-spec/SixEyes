"""Architecture-stage Signal-versus-Trade comparison tests."""

from decimal import Decimal

from app.services.signal_trade_comparison import compare_execution


def test_worse_entry_and_oversized_labels() -> None:
    result = compare_execution(
        direction="LONG",
        signal_entry=Decimal("100"),
        actual_entry=Decimal("101"),
        suggested_contracts=1,
        actual_contracts=2,
        theoretical_net_pnl=Decimal("200"),
        actual_net_pnl=Decimal("150"),
    )
    assert "LATE_OR_WORSE_ENTRY" in result.labels
    assert "OVERSIZED" in result.labels
    assert "WORSE_THAN_SIGNAL" in result.labels


def test_short_better_entry() -> None:
    result = compare_execution(
        direction="SHORT",
        signal_entry=Decimal("100"),
        actual_entry=Decimal("101"),
        suggested_contracts=1,
        actual_contracts=1,
        theoretical_net_pnl=None,
        actual_net_pnl=Decimal("50"),
    )
    assert "BETTER_ENTRY" in result.labels
