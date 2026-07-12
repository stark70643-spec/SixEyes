"""Architecture-stage Genome selection tests."""

from decimal import Decimal

from app.services.genome_selection import GenomeCandidate, select_survivors


def test_diversity_cluster_limit() -> None:
    selected = select_survivors(
        candidates=[
            GenomeCandidate("#AAA", Decimal("90"), Decimal("90"), Decimal("0"), "C1"),
            GenomeCandidate("#AAB", Decimal("89"), Decimal("90"), Decimal("0"), "C1"),
            GenomeCandidate("#BBB", Decimal("80"), Decimal("80"), Decimal("0"), "C2"),
        ],
        maximum_survivors=2,
        maximum_per_cluster=1,
    )
    assert selected == ["#AAA", "#BBB"]


def test_hard_failure_excluded() -> None:
    selected = select_survivors(
        candidates=[
            GenomeCandidate("#AAA", Decimal("100"), Decimal("100"), Decimal("0"), "C1", hard_failure=True),
            GenomeCandidate("#BBB", Decimal("70"), Decimal("70"), Decimal("0"), "C2"),
        ],
        maximum_survivors=1,
        maximum_per_cluster=1,
    )
    assert selected == ["#BBB"]


def test_failure_memory_penalty_affects_rank() -> None:
    selected = select_survivors(
        candidates=[
            GenomeCandidate("#AAA", Decimal("90"), Decimal("90"), Decimal("30"), "C1"),
            GenomeCandidate("#BBB", Decimal("80"), Decimal("80"), Decimal("0"), "C2"),
        ],
        maximum_survivors=1,
        maximum_per_cluster=1,
    )
    assert selected == ["#BBB"]
