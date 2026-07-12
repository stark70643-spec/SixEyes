"""Architecture-stage Genome Deck layout tests."""

from app.services.genome_deck_layout import stable_position


def test_layout_is_deterministic() -> None:
    a = stable_position(
        node_id="#ABC",
        category_index=0,
        category_count=5,
    )
    b = stable_position(
        node_id="#ABC",
        category_index=0,
        category_count=5,
    )
    assert a == b


def test_category_changes_anchor() -> None:
    a = stable_position(
        node_id="#ABC",
        category_index=0,
        category_count=5,
    )
    b = stable_position(
        node_id="#ABC",
        category_index=1,
        category_count=5,
    )
    assert a != b
