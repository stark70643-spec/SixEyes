"""Architecture-stage Account and Risk contract tests."""

from datetime import UTC, datetime, timedelta
from decimal import Decimal

import pytest
from pydantic import ValidationError

from app.schemas.account_risk_contracts import (
    BudgetConstraint,
    Decision,
    FundedRuleProfile,
    PositionProposal,
)


def test_active_funded_profile_requires_verification() -> None:
    with pytest.raises(ValidationError):
        FundedRuleProfile(
            rule_profile_id="RULE-1",
            account_id="ACC-1",
            provider="Provider",
            program="Program",
            variant="50K",
            stage="EVALUATION",
            version="v1",
            status="ACTIVE",
            effective_from=datetime.now(UTC),
            source_record_ids=["SRC-1"],
            overall_confidence=Decimal("0.9"),
            rules={},
        )


def test_active_profile_rejects_unknown_critical_rules() -> None:
    with pytest.raises(ValidationError):
        FundedRuleProfile(
            rule_profile_id="RULE-1",
            account_id="ACC-1",
            provider="Provider",
            program="Program",
            variant="50K",
            stage="EVALUATION",
            version="v1",
            status="ACTIVE",
            effective_from=datetime.now(UTC),
            source_record_ids=["SRC-1"],
            overall_confidence=Decimal("0.9"),
            unknown_critical_rules=["drawdown_type"],
            rules={},
            verified_at=datetime.now(UTC),
            reviewed_by="user",
        )


def _proposal(**overrides) -> PositionProposal:
    now = datetime.now(UTC)
    data = dict(
        position_proposal_id="POS-1",
        signal_id="SIG-1",
        account_id="ACC-1",
        instrument="NQ",
        contract_id="NQU6",
        direction="LONG",
        entry_price=Decimal("20000"),
        stop_price=Decimal("19990"),
        tp1_price=Decimal("20010"),
        tp2_price=Decimal("20020"),
        risk_per_contract=Decimal("200"),
        cost_adjusted_risk_per_contract=Decimal("210"),
        suggested_contracts=1,
        maximum_contracts=2,
        total_suggested_risk=Decimal("210"),
        budget_constraints=[
            BudgetConstraint(
                name="PER_TRADE",
                monetary_budget=Decimal("500"),
            )
        ],
        reward_to_risk_tp1=Decimal("1"),
        reward_to_risk_tp2=Decimal("2"),
        decision=Decision.ALLOW,
        reason_codes=[],
        created_at=now,
        expires_at=now + timedelta(minutes=1),
    )
    data.update(overrides)
    return PositionProposal(**data)


def test_suggested_cannot_exceed_maximum() -> None:
    with pytest.raises(ValidationError):
        _proposal(suggested_contracts=3, maximum_contracts=2)


def test_rr_below_one_is_rejected() -> None:
    with pytest.raises(ValidationError):
        _proposal(reward_to_risk_tp1=Decimal("0.9"))


def test_zero_maximum_requires_block() -> None:
    with pytest.raises(ValidationError):
        _proposal(
            suggested_contracts=0,
            maximum_contracts=0,
            total_suggested_risk=Decimal("0"),
            decision=Decision.ALLOW,
        )
