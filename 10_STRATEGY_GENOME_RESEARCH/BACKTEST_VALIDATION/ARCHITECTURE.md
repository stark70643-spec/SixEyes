# Backtest and Validation Architecture

**Document ID:** `SIXEYES-BACKTEST-VALIDATION-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Validation stages

```text
STATIC_VALIDATION
UNIT_SIMULATION
IN_SAMPLE_BACKTEST
OUT_OF_SAMPLE_BACKTEST
WALK_FORWARD
REGIME_VALIDATION
MONTE_CARLO
STRESS_TEST
COST_SLIPPAGE_STRESS
DATA_PROVIDER_CROSSCHECK
SHADOW_FORWARD_TEST
LIMITED_PRODUCTION_OBSERVATION
```

## Backtest run

Required:

```text
backtest_run_id
campaign_id
generation_id
genome_id
strategy_id
strategy_version
dataset_manifest_ids
backtest_dataset_id
instrument
actual contracts
start_time
end_time
warmup_window
capital_model
account_rule_profile
risk_policy
cost_model
slippage_model
fill_model
latency_model
news_model
options_model
seed
engine_version
code_version
configuration_checksum
status
created_at
```

## Result metrics

Core:

- net PnL,
- gross PnL,
- fees and slippage,
- win rate,
- average win/loss,
- expectancy,
- profit factor,
- Sharpe-like metric,
- Sortino-like metric,
- max drawdown,
- drawdown duration,
- recovery factor,
- average R,
- tail loss,
- trade count,
- exposure,
- turnover,
- signal frequency,
- expiry rate,
- Account-rule compatibility,
- News-window compliance,
- regime coverage.

## Overfit controls

- train/validation/test separation,
- walk-forward,
- parameter sensitivity,
- neighborhood robustness,
- multiple-hypothesis correction,
- minimum trade count,
- minimum regime coverage,
- stability across contracts and periods,
- cost/slippage stress,
- provider crosscheck,
- correlation to existing active Strategies.

## Result status

```text
PASS
PASS_WITH_WARNINGS
FAIL
INVALID
UNKNOWN
```

## No single-metric promotion

A Genome cannot be promoted based only on net PnL, Sharpe, win rate, or one best period.
