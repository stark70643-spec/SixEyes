"""Architecture-stage News deduplication tests."""

from datetime import UTC, datetime

from app.services.news_deduplication import (
    conservative_same_event,
    exact_source_duplicate,
    fingerprint,
    normalize_title,
)


def test_title_normalization() -> None:
    assert normalize_title("  Fed: Rates Unchanged! ") == "fed rates unchanged"


def test_fingerprint_is_deterministic() -> None:
    now = datetime(2026, 1, 1, 12, 7, tzinfo=UTC)
    assert fingerprint(
        title="Test Event",
        publication_time=now,
    ) == fingerprint(
        title="Test Event",
        publication_time=now,
    )


def test_exact_source_duplicate() -> None:
    assert exact_source_duplicate(
        source_id_a="SRC",
        native_id_a="1",
        source_id_b="SRC",
        native_id_b="1",
    )


def test_conservative_merge_requires_original_source_link() -> None:
    assert not conservative_same_event(
        title_hash_a="A",
        title_hash_b="A",
        category_a="CYBER",
        category_b="CYBER",
        time_bucket_a="T",
        time_bucket_b="T",
        shared_original_source=False,
    )
