"""Architecture-stage News Intelligence contract tests."""

from datetime import UTC, datetime, timedelta
from decimal import Decimal

import pytest
from pydantic import ValidationError

from app.schemas.news_intelligence_contracts import (
    NewsRiskAssessment,
    NormalizedNewsEvent,
    RecommendedAction,
    RiskLevel,
)


def test_scheduled_event_requires_time() -> None:
    now = datetime.now(UTC)
    with pytest.raises(ValidationError):
        NormalizedNewsEvent(
            news_event_id="EV-1",
            event_type="RELEASE",
            event_category="INFLATION",
            event_status="SCHEDULED",
            headline="Test",
            scheduled=True,
            first_seen_time=now,
            last_updated_time=now,
            source_item_ids=["RAW-1"],
            verification_state="OFFICIAL_CONFIRMED",
            event_confidence=Decimal("0.9"),
            normalization_version="v1",
        )


def test_unknown_risk_cannot_be_normal() -> None:
    now = datetime.now(UTC)
    with pytest.raises(ValidationError):
        NewsRiskAssessment(
            news_risk_id="NR-1",
            news_cluster_id="CL-1",
            instrument="NQ",
            risk_level=RiskLevel.UNKNOWN,
            risk_score=Decimal("75"),
            scheduled=False,
            breaking=True,
            risk_window_start=now,
            risk_window_end=now + timedelta(minutes=5),
            event_category="GEOPOLITICAL",
            relevance_score=Decimal("90"),
            source_confidence=Decimal("0.5"),
            event_confidence=Decimal("0.5"),
            verification_state="CONFLICTED",
            expected_volatility="HIGH",
            recommended_action=RecommendedAction.NORMAL,
            reason_codes=[],
            created_at=now,
            expires_at=now + timedelta(minutes=1),
            methodology_version="v1",
        )


def test_none_risk_can_monitor() -> None:
    now = datetime.now(UTC)
    assessment = NewsRiskAssessment(
        news_risk_id="NR-1",
        news_cluster_id="CL-1",
        instrument="GC",
        risk_level=RiskLevel.NONE,
        risk_score=Decimal("0"),
        scheduled=False,
        breaking=False,
        risk_window_start=now,
        risk_window_end=now + timedelta(minutes=5),
        event_category="OTHER",
        relevance_score=Decimal("0"),
        source_confidence=Decimal("1"),
        event_confidence=Decimal("1"),
        verification_state="OFFICIAL_CONFIRMED",
        expected_volatility="NONE",
        recommended_action=RecommendedAction.MONITOR,
        reason_codes=[],
        created_at=now,
        expires_at=now + timedelta(minutes=1),
        methodology_version="v1",
    )
    assert assessment.risk_level == RiskLevel.NONE
