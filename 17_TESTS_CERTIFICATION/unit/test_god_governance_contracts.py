"""Architecture-stage God/Governance contract tests."""

from datetime import UTC, datetime, timedelta
from decimal import Decimal

import pytest
from pydantic import ValidationError

from app.schemas.god_governance_contracts import (
    GodDecision,
    GodDecisionState,
    RuntimeDirective,
    RuntimeState,
)


def test_hard_block_cannot_be_approved() -> None:
    now = datetime.now(UTC)
    with pytest.raises(ValidationError):
        GodDecision(
            god_decision_id="GOD-1",
            signal_candidate_id="SIG-C-1",
            policy_id="P-1",
            policy_version="v1",
            evidence_trust_assessment_ids=[],
            conflict_ids=[],
            health_snapshot_ids=[],
            runtime_directive_ids=[],
            hard_block_records=[{"code": "RISK_BLOCK"}],
            god_score=Decimal("90"),
            score_components={},
            confidence_ceiling=Decimal("90"),
            decision=GodDecisionState.APPROVE,
            reason_codes=[],
            created_at=now,
            expires_at=now + timedelta(minutes=1),
            decision_trace_id="TRACE-1",
        )


def test_score_cannot_exceed_ceiling() -> None:
    now = datetime.now(UTC)
    with pytest.raises(ValidationError):
        GodDecision(
            god_decision_id="GOD-1",
            signal_candidate_id="SIG-C-1",
            policy_id="P-1",
            policy_version="v1",
            evidence_trust_assessment_ids=[],
            conflict_ids=[],
            health_snapshot_ids=[],
            runtime_directive_ids=[],
            hard_block_records=[],
            god_score=Decimal("90"),
            score_components={},
            confidence_ceiling=Decimal("80"),
            decision=GodDecisionState.REVIEW_REQUIRED,
            reason_codes=[],
            created_at=now,
            expires_at=now + timedelta(minutes=1),
            decision_trace_id="TRACE-1",
        )


def test_restrictive_directive_valid() -> None:
    now = datetime.now(UTC)
    directive = RuntimeDirective(
        directive_id="D-1",
        scope_type="MARKET",
        scope_id="NQ",
        target_state=RuntimeState.HALTED,
        reason_code="DATA_CORRUPTION",
        description="Halt new NQ Signals",
        source="HUMAN",
        severity="CRITICAL",
        created_by="user",
        created_at=now,
        effective_at=now,
        release_requirements=["health pass"],
    )
    assert directive.target_state == RuntimeState.HALTED


def test_healthy_is_not_created_by_restrictive_directive() -> None:
    now = datetime.now(UTC)
    with pytest.raises(ValidationError):
        RuntimeDirective(
            directive_id="D-1",
            scope_type="MARKET",
            scope_id="NQ",
            target_state=RuntimeState.HEALTHY,
            reason_code="RECOVERED",
            description="invalid direct healthy",
            source="HUMAN",
            severity="LOW",
            created_by="user",
            created_at=now,
            effective_at=now,
            release_requirements=[],
        )
