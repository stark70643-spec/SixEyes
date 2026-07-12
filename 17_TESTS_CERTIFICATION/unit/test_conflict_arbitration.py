"""Architecture-stage conflict arbitration tests."""

from decimal import Decimal

from app.services.conflict_arbitration import Claim, arbitrate


def test_clear_official_winner_resolves() -> None:
    result = arbitrate(
        claims=[
            Claim(
                claim_id="OFFICIAL",
                authority_rank=5,
                trust_score=Decimal("0.95"),
                primary_or_official=True,
                current=True,
                value_fingerprint="A",
            ),
            Claim(
                claim_id="AGGREGATOR",
                authority_rank=3,
                trust_score=Decimal("0.70"),
                primary_or_official=False,
                current=True,
                value_fingerprint="B",
            ),
        ],
        severity="HIGH",
    )
    assert result.state == "RESOLVED"
    assert result.winning_claim_id == "OFFICIAL"


def test_critical_conflict_without_clear_winner_requires_review() -> None:
    result = arbitrate(
        claims=[
            Claim(
                claim_id="A",
                authority_rank=5,
                trust_score=Decimal("0.90"),
                primary_or_official=True,
                current=True,
                value_fingerprint="A",
            ),
            Claim(
                claim_id="B",
                authority_rank=5,
                trust_score=Decimal("0.88"),
                primary_or_official=True,
                current=True,
                value_fingerprint="B",
            ),
        ],
        severity="CRITICAL",
    )
    assert result.state == "REVIEW_REQUIRED"
    assert result.production_impact == "BLOCK"


def test_equal_semantic_claims_are_not_conflict() -> None:
    result = arbitrate(
        claims=[
            Claim("A", 4, Decimal("0.8"), True, True, "SAME"),
            Claim("B", 3, Decimal("0.7"), False, True, "SAME"),
        ],
        severity="LOW",
    )
    assert result.state == "RESOLVED"
