"""Architecture-stage NQ/GC relevance tests."""

from app.services.news_relevance import calculate_relevance


def test_inflation_is_high_relevance_for_nq() -> None:
    result = calculate_relevance(
        instrument="NQ",
        event_category="INFLATION",
    )
    assert result.level == "CRITICAL"


def test_geopolitical_is_high_relevance_for_gc() -> None:
    result = calculate_relevance(
        instrument="GC",
        event_category="GEOPOLITICAL",
    )
    assert result.level == "CRITICAL"


def test_unknown_category_is_not_zero() -> None:
    result = calculate_relevance(
        instrument="NQ",
        event_category="UNKNOWN_CATEGORY",
    )
    assert result.score == 20
