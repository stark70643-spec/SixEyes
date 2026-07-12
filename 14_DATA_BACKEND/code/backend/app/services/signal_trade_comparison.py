"""Signal-versus-Trade comparison helpers."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class ComparisonResult:
    entry_difference_points: Decimal
    quantity_difference: int
    net_performance_difference: Decimal | None
    labels: tuple[str, ...]


def compare_execution(
    *,
    direction: str,
    signal_entry: Decimal,
    actual_entry: Decimal,
    suggested_contracts: int,
    actual_contracts: int,
    theoretical_net_pnl: Decimal | None,
    actual_net_pnl: Decimal,
) -> ComparisonResult:
    direction_upper = direction.upper()
    if direction_upper == "LONG":
        entry_difference = actual_entry - signal_entry
    elif direction_upper == "SHORT":
        entry_difference = signal_entry - actual_entry
    else:
        raise ValueError("direction must be LONG or SHORT")

    labels: list[str] = []
    if entry_difference > 0:
        labels.append("LATE_OR_WORSE_ENTRY")
    elif entry_difference < 0:
        labels.append("BETTER_ENTRY")

    quantity_difference = actual_contracts - suggested_contracts
    if quantity_difference > 0:
        labels.append("OVERSIZED")
    elif quantity_difference < 0:
        labels.append("UNDERSIZED")

    performance_difference = (
        None
        if theoretical_net_pnl is None
        else actual_net_pnl - theoretical_net_pnl
    )
    if performance_difference is not None:
        if performance_difference > 0:
            labels.append("BETTER_THAN_SIGNAL")
        elif performance_difference < 0:
            labels.append("WORSE_THAN_SIGNAL")
        else:
            labels.append("MATCHED_SIGNAL_EXECUTION")

    return ComparisonResult(
        entry_difference_points=entry_difference,
        quantity_difference=quantity_difference,
        net_performance_difference=performance_difference,
        labels=tuple(labels),
    )
