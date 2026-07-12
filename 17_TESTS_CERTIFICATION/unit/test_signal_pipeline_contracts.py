"""Architecture-stage Signal pipeline contract tests."""

from datetime import UTC, datetime, timedelta
from decimal import Decimal

import pytest
from pydantic import ValidationError

from app.schemas.signal_pipeline_contracts import (
    ActivationDecision,
    GateResult,
    GateState,
    PriceZone,
    SignalActivationDecision,
    SignalCandidate,
    SignalLifecycle,
    SignalLifecycleSnapshot,
    Tradability,
    UserAction,
)


def _candidate(direction: str = "LONG") -> SignalCandidate:
    now = datetime.now(UTC)
    if direction == "LONG":
        stop, entry, tp1, tp2 = map(
            Decimal, ["90", "100", "110", "120"]
        )
    else:
        stop, entry, tp1, tp2 = map(
            Decimal, ["110", "100", "90", "80"]
        )
    return SignalCandidate(
        signal_candidate_id="CAND-1",
        strategy_evaluation_id="EVAL-1",
        strategy_id="STRAT-1",
        strategy_version="v1",
        instrument="NQ",
        contract_id="NQU6",
        direction=direction,
        setup_type="TEST",
        created_at=now,
        event_time=now,
        entry_zone=PriceZone(low=entry, high=entry),
        suggested_entry=entry,
        current_price=entry,
        maximum_chase_price=entry,
        entry_window_start=now,
        entry_window_end=now + timedelta(minutes=5),
        stop_candidate=stop,
        structural_invalidation={},
        tp1_candidate=tp1,
        tp2_candidate=tp2,
        expiry_candidate={},
        invalidation_conditions=[],
        supporting_evidence=["EV-1"],
        negative_evidence=["NONE_MATERIAL"],
        conflicts=[],
        missing_capabilities=[],
        quality_state="PASS",
        freshness_state="FRESH",
        candidate_confidence=Decimal("0.8"),
        result="PRODUCTION_CANDIDATE",
        schema_version="v1",
    )


def test_long_candidate_geometry() -> None:
    assert _candidate("LONG").direction == "LONG"


def test_short_candidate_geometry() -> None:
    assert _candidate("SHORT").direction == "SHORT"


def test_invalid_geometry_rejected() -> None:
    candidate = _candidate("LONG").model_dump()
    candidate["stop_candidate"] = Decimal("105")
    with pytest.raises(ValidationError):
        SignalCandidate(**candidate)


def test_invalid_lifecycle_combination_rejected() -> None:
    with pytest.raises(ValidationError):
        SignalLifecycleSnapshot(
            signal_id="SIG-1",
            lifecycle_status=SignalLifecycle.EXPIRED,
            tradability_status=Tradability.TRADABLE,
            user_action_status=UserAction.NONE,
            version=1,
            expired_at=datetime.now(UTC),
            expiry_reason="TIME",
            updated_at=datetime.now(UTC),
        )


def test_hard_gate_cannot_activate() -> None:
    now = datetime.now(UTC)
    with pytest.raises(ValidationError):
        SignalActivationDecision(
            activation_decision_id="ACT-1",
            signal_candidate_id="CAND-1",
            signal_qa_result_id="QA-1",
            news_risk_id="NEWS-1",
            account_rule_decision_id="ARD-1",
            position_proposal_id="POS-1",
            risk_decision_id="RISK-1",
            god_decision_id="GOD-1",
            gate_results=[
                GateResult(
                    gate_id="RISK",
                    state=GateState.BLOCK,
                    hard=True,
                )
            ],
            final_decision=ActivationDecision.ACTIVATE,
            reason_codes=[],
            warnings=[],
            created_at=now,
            expires_at=now + timedelta(minutes=1),
        )
