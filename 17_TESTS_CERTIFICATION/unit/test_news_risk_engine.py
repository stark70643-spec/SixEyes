"""Architecture-stage News Risk Engine tests."""

from app.services.news_risk_engine import (
    NewsRiskInput,
    evaluate_news_risk,
)


def test_account_prohibition_blocks() -> None:
    result = evaluate_news_risk(
        NewsRiskInput(
            relevance_score=10,
            event_severity_score=10,
            time_proximity_score=10,
            source_confidence=1,
            event_confidence=1,
            account_prohibited=True,
        )
    )
    assert result.risk_level == "CRITICAL"
    assert result.recommended_action == "BLOCK_NEW_ENTRY"


def test_unknown_source_health_requires_review() -> None:
    result = evaluate_news_risk(
        NewsRiskInput(
            relevance_score=80,
            event_severity_score=80,
            time_proximity_score=80,
            source_confidence=0.5,
            event_confidence=0.5,
            source_health_unknown=True,
        )
    )
    assert result.risk_level == "UNKNOWN"
    assert result.recommended_action == "REVIEW_REQUIRED"


def test_low_confidence_caps_score() -> None:
    result = evaluate_news_risk(
        NewsRiskInput(
            relevance_score=100,
            event_severity_score=100,
            time_proximity_score=100,
            source_confidence=0.2,
            event_confidence=0.4,
        )
    )
    assert result.risk_score == 20.0
    assert result.risk_level == "LOW"
