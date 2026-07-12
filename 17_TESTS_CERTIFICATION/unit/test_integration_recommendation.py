"""Architecture-stage deterministic recommendation tests."""

from decimal import Decimal

from app.services.integration_recommendation import Option, rank_options


def test_unknowns_reduce_confidence() -> None:
    results = rank_options([
        Option(
            option_id="A",
            hard_requirements_met=True,
            capability_fit=Decimal("0.9"),
            reliability=Decimal("0.9"),
            licensing_fit=Decimal("0.9"),
            security_fit=Decimal("0.9"),
            cost_fit=Decimal("0.9"),
            migration_fit=Decimal("0.9"),
            unknown_count=3,
        )
    ])
    assert results[0].confidence == Decimal("0.70")


def test_ineligible_option_not_ranked() -> None:
    results = rank_options([
        Option(
            option_id="A",
            hard_requirements_met=False,
            capability_fit=Decimal("1"),
            reliability=Decimal("1"),
            licensing_fit=Decimal("1"),
            security_fit=Decimal("1"),
            cost_fit=Decimal("1"),
            migration_fit=Decimal("1"),
            unknown_count=0,
        )
    ])
    assert results == []


def test_higher_fit_ranks_first() -> None:
    results = rank_options([
        Option("A", True, Decimal("0.8"), Decimal("0.8"), Decimal("0.8"), Decimal("0.8"), Decimal("0.8"), Decimal("0.8"), 0),
        Option("B", True, Decimal("0.9"), Decimal("0.9"), Decimal("0.9"), Decimal("0.9"), Decimal("0.9"), Decimal("0.9"), 0),
    ])
    assert results[0].option_id == "B"
