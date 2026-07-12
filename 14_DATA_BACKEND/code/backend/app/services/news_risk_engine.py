"""Deterministic News Risk aggregation.

Architecture-stage implementation.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class NewsRiskInput:
    relevance_score: float
    event_severity_score: float
    time_proximity_score: float
    source_confidence: float
    event_confidence: float
    account_prohibited: bool = False
    strategy_prohibited: bool = False
    unresolved_critical_conflict: bool = False
    source_health_unknown: bool = False


@dataclass(frozen=True)
class NewsRiskResult:
    risk_score: float
    risk_level: str
    recommended_action: str
    reason_codes: tuple[str, ...]


def _bounded(value: float) -> float:
    return max(0.0, min(100.0, value))


def _level(score: float) -> str:
    if score == 0:
        return "NONE"
    if score < 25:
        return "LOW"
    if score < 50:
        return "MODERATE"
    if score < 75:
        return "HIGH"
    return "CRITICAL"


def evaluate_news_risk(value: NewsRiskInput) -> NewsRiskResult:
    numeric = (
        value.relevance_score,
        value.event_severity_score,
        value.time_proximity_score,
    )
    if any(item < 0 or item > 100 for item in numeric):
        raise ValueError("scores must be within [0, 100]")
    confidence = (value.source_confidence, value.event_confidence)
    if any(item < 0 or item > 1 for item in confidence):
        raise ValueError("confidence must be within [0, 1]")

    if value.account_prohibited:
        return NewsRiskResult(
            risk_score=100.0,
            risk_level="CRITICAL",
            recommended_action="BLOCK_NEW_ENTRY",
            reason_codes=("ACCOUNT_NEWS_PROHIBITION",),
        )
    if value.strategy_prohibited:
        return NewsRiskResult(
            risk_score=100.0,
            risk_level="CRITICAL",
            recommended_action="BLOCK_NEW_ENTRY",
            reason_codes=("STRATEGY_NEWS_PROHIBITION",),
        )
    if value.unresolved_critical_conflict or value.source_health_unknown:
        reasons = []
        if value.unresolved_critical_conflict:
            reasons.append("CRITICAL_SOURCE_CONFLICT")
        if value.source_health_unknown:
            reasons.append("SOURCE_HEALTH_UNKNOWN")
        return NewsRiskResult(
            risk_score=75.0,
            risk_level="UNKNOWN",
            recommended_action="REVIEW_REQUIRED",
            reason_codes=tuple(reasons),
        )

    raw = (
        0.40 * value.relevance_score
        + 0.35 * value.event_severity_score
        + 0.25 * value.time_proximity_score
    )
    confidence_ceiling = min(
        value.source_confidence,
        value.event_confidence,
    )
    score = _bounded(raw * confidence_ceiling)
    level = _level(score)

    action = {
        "NONE": "NORMAL",
        "LOW": "MONITOR",
        "MODERATE": "CAUTION_NEW_ENTRY",
        "HIGH": "REDUCE_NEW_ENTRY_RISK",
        "CRITICAL": "BLOCK_NEW_ENTRY",
    }[level]
    return NewsRiskResult(
        risk_score=score,
        risk_level=level,
        recommended_action=action,
        reason_codes=(),
    )
