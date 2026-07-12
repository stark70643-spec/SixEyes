# Validation Scorecard

Candidate dimensions normalized to `[0, 100]`:

```text
RETURN_QUALITY
DRAWDOWN_CONTROL
EXPECTANCY
TAIL_RESILIENCE
REGIME_STABILITY
PARAMETER_STABILITY
COST_RESILIENCE
SLIPPAGE_RESILIENCE
DATA_SOURCE_STABILITY
ACCOUNT_COMPATIBILITY
NEWS_COMPLIANCE
OPTIONS_DEPENDENCY_STABILITY
DIVERSIFICATION_VALUE
REPRODUCIBILITY
FAILURE_MEMORY_RISK
```

## Hard failures

Examples:

- future leakage,
- critical data quality failure,
- invalid Account compatibility,
- impossible fill model,
- insufficient sample,
- rights invalid,
- reproducibility failure,
- policy breach,
- hidden parameter search,
- severe single-regime dependence.

Hard failure prevents promotion regardless of aggregate score.

## Confidence ceiling

The validation score cannot exceed the weakest required critical dimension.
