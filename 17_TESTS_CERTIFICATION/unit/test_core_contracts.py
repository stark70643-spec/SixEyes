"""Architecture-stage contract tests.

These tests become executable after the backend development environment is installed.
"""

from datetime import UTC, datetime, timedelta

import pytest
from pydantic import ValidationError

from app.schemas.core_contracts import (
    AccountContext,
    FiredSignal,
    NewsRisk,
    NewsRiskLevel,
    SignalLifecycle,
    SignalStatus,
    TradabilityStatus,
    UserActionStatus,
)


def test_non_active_signal_cannot_be_tradable() -> None:
    with pytest.raises(ValidationError):
        SignalStatus(
            lifecycle_status=SignalLifecycle.VALIDATING,
            tradability_status=TradabilityStatus.TRADABLE,
            user_action_status=UserActionStatus.NONE,
        )


def test_expired_signal_requires_reason_and_timestamp() -> None:
    with pytest.raises(ValidationError):
        SignalStatus(
            lifecycle_status=SignalLifecycle.EXPIRED,
            tradability_status=TradabilityStatus.NOT_TRADABLE,
            user_action_status=UserActionStatus.NONE,
        )


def test_already_taken_signal_must_be_consumed() -> None:
    with pytest.raises(ValidationError):
        SignalStatus(
            lifecycle_status=SignalLifecycle.ACTIVE,
            tradability_status=TradabilityStatus.TRADABLE,
            user_action_status=UserActionStatus.TAKEN,
            already_taken=True,
        )


def _account_context(decision: str = "ALLOW") -> AccountContext:
    return AccountContext(
        account_id="acct_001",
        account_type="FUNDED",
        provider="Example",
        variant="50K",
        rule_profile_version="v1",
        maximum_contracts=2,
        suggested_contracts=1,
        risk_per_contract=180,
        total_trade_risk=180,
        daily_loss_remaining=700,
        drawdown_remaining=1600,
        trades_remaining=2,
        daily_pnl=120,
        news_trading_allowed=True,
        overnight_holding_allowed=False,
        account_rule_decision=decision,
    )


def _news_risk(action: str = "ALLOW") -> NewsRisk:
    return NewsRisk(
        level=NewsRiskLevel.LOW,
        score=15,
        source_confidence=0.95,
        data_freshness="LIVE",
        recommended_action=action,
    )


def _fired_signal(**overrides) -> FiredSignal:
    now = datetime.now(UTC)
    data = dict(
        signal_id="sig_001",
        instrument="NQ",
        direction="LONG",
        strategy_id="strategy_001",
        tier="A",
        created_at=now - timedelta(minutes=1),
        activated_at=now,
        status=SignalStatus(
            lifecycle_status=SignalLifecycle.ACTIVE,
            tradability_status=TradabilityStatus.TRADABLE,
            user_action_status=UserActionStatus.NONE,
        ),
        entry_zone_low=21480,
        entry_zone_high=21486,
        current_price=21483,
        maximum_chase_price=21492,
        stop_price=21450,
        structural_invalidation_price=21450,
        stop_reason="Below reclaimed structural low",
        tp1_price=21516,
        tp2_price=21550,
        account_context=_account_context(),
        news_risk=_news_risk(),
        god_score=84,
        technical_confidence=87,
        market_confidence=81,
        options_confidence=76,
        conflict_score=12,
        negative_evidence=["Resistance near TP2"],
        why_direction="Bullish reclaim",
        why_now="Buyer absorption",
        why_entry="Reclaimed VWAP",
        why_stop="Structural invalidation",
        why_targets="1:1 and 1:2",
        provider_health_summary="Healthy",
        data_freshness="LIVE",
        final_decision="ACTIVE_TRADABLE",
    )
    data.update(overrides)
    return FiredSignal(**data)


def test_blocked_account_cannot_create_fired_signal() -> None:
    with pytest.raises(ValidationError):
        _fired_signal(account_context=_account_context("BLOCK"))


def test_block_entry_news_cannot_create_fired_signal() -> None:
    with pytest.raises(ValidationError):
        _fired_signal(news_risk=_news_risk("BLOCK_ENTRY"))
