"""Architecture-stage Account Rule Engine tests."""

from app.services.account_rule_engine import RuleCheck, evaluate_rule_checks


def test_critical_failure_blocks() -> None:
    result = evaluate_rule_checks([
        RuleCheck(
            rule_id="daily_loss",
            passed=False,
            critical=True,
            reason_code="DAILY_LOSS_EXHAUSTED",
        )
    ])
    assert result.decision == "BLOCK"


def test_noncritical_failure_allows_with_caution() -> None:
    result = evaluate_rule_checks([
        RuleCheck(
            rule_id="soft_profit_lock",
            passed=False,
            critical=False,
            reason_code="PROFIT_LOCK_CAUTION",
        )
    ])
    assert result.decision == "ALLOW_WITH_CAUTION"


def test_no_checks_requires_review() -> None:
    result = evaluate_rule_checks([])
    assert result.decision == "REVIEW_REQUIRED"
