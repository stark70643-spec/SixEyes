"""Versioned rule-based NQ/GC relevance helper.

Architecture-stage implementation. Production mappings belong in a Registry.
"""

from __future__ import annotations

from dataclasses import dataclass


NQ_WEIGHTS = {
    "MONETARY_POLICY": 95,
    "MACROECONOMIC_RELEASE": 85,
    "LABOR": 85,
    "INFLATION": 90,
    "CYBER": 65,
    "TECHNOLOGY": 80,
    "GEOPOLITICAL": 60,
    "EXCHANGE_NOTICE": 80,
}

GC_WEIGHTS = {
    "MONETARY_POLICY": 90,
    "MACROECONOMIC_RELEASE": 75,
    "INFLATION": 85,
    "GEOPOLITICAL": 90,
    "MILITARY_CONFLICT": 95,
    "ENERGY": 70,
    "COMMODITIES": 85,
    "TREASURY_AND_RATES": 90,
}


@dataclass(frozen=True)
class RelevanceResult:
    instrument: str
    score: int
    level: str
    channels: tuple[str, ...]


def _level(score: int) -> str:
    if score <= 0:
        return "NONE"
    if score < 30:
        return "LOW"
    if score < 60:
        return "MODERATE"
    if score < 85:
        return "HIGH"
    return "CRITICAL"


def calculate_relevance(
    *,
    instrument: str,
    event_category: str,
    additional_channels: list[str] | None = None,
) -> RelevanceResult:
    instrument_upper = instrument.upper()
    if instrument_upper == "NQ":
        score = NQ_WEIGHTS.get(event_category, 20)
    elif instrument_upper == "GC":
        score = GC_WEIGHTS.get(event_category, 20)
    else:
        raise ValueError("instrument must be NQ or GC")
    channels = tuple(
        [event_category] + sorted(set(additional_channels or []))
    )
    return RelevanceResult(
        instrument=instrument_upper,
        score=score,
        level=_level(score),
        channels=channels,
    )
