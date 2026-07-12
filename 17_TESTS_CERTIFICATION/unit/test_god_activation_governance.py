"""Architecture-stage God activation tests."""

from decimal import Decimal

from app.services.god_activation_governance import (
    ConflictInput,
    HealthInput,
    TrustInput,
    evaluate_god_activation,
)


def _trust(score: str = "0.90") -> list[TrustInput]:
    return [
        TrustInput(
            evidence_id="E-1",
            score=Decimal(score),
            required=True,
            critical=True,
            usable=True,
        )
    ]


def _health(score: str = "90", state: str = "HEALTHY") -> list[HealthInput]:
    return [
        HealthInput(
            scope_id="MIP",
            score=Decimal(score),
            state=state,
            required=True,
        )
    ]


def test_hard_block_rejects() -> None:
    result = evaluate_god_activation(
        trust_inputs=_trust(),
        health_inputs=_health(),
        conflicts=[],
        runtime_states=["HEALTHY"],
        hard_blocks=["RISK_BLOCK"],
    )
    assert result.decision == "REJECT"


def test_restrictive_runtime_rejects() -> None:
    result = evaluate_god_activation(
        trust_inputs=_trust(),
        health_inputs=_health(),
        conflicts=[],
        runtime_states=["HALTED"],
        hard_blocks=[],
    )
    assert result.decision == "REJECT"


def test_critical_conflict_rejects() -> None:
    result = evaluate_god_activation(
        trust_inputs=_trust(),
        health_inputs=_health(),
        conflicts=[
            ConflictInput(
                conflict_id="C-1",
                severity="CRITICAL",
                state="UNRESOLVED",
            )
        ],
        runtime_states=["HEALTHY"],
        hard_blocks=[],
    )
    assert result.decision == "REJECT"


def test_degraded_health_approves_with_caution() -> None:
    result = evaluate_god_activation(
        trust_inputs=_trust(),
        health_inputs=_health("75", "DEGRADED"),
        conflicts=[],
        runtime_states=["HEALTHY"],
        hard_blocks=[],
    )
    assert result.decision == "APPROVE_WITH_CAUTION"


def test_all_good_approves() -> None:
    result = evaluate_god_activation(
        trust_inputs=_trust("0.95"),
        health_inputs=_health("95", "HEALTHY"),
        conflicts=[],
        runtime_states=["HEALTHY"],
        hard_blocks=[],
    )
    assert result.decision == "APPROVE"
    assert result.god_score == Decimal("95.00")


def test_low_score_requires_review() -> None:
    result = evaluate_god_activation(
        trust_inputs=_trust("0.60"),
        health_inputs=_health("60", "HEALTHY"),
        conflicts=[],
        runtime_states=["HEALTHY"],
        hard_blocks=[],
    )
    assert result.decision == "REVIEW_REQUIRED"
