# Fitness and Selection Architecture

**Document ID:** `SIXEYES-FITNESS-001-LEGACY-F065B796`
**Version:** `1.0.0-candidate.1`  
**Status:** `ARCHIVED — SUPERSEDED BY FROZEN RC1`

## Fitness is multi-dimensional

A single return score is prohibited as the only selection criterion.

Candidate dimensions:

```text
NET_RETURN
EXPECTANCY
PROFIT_FACTOR
MAX_DRAWDOWN
RECOVERY_FACTOR
SHARPE
SORTINO
CALMAR
WIN_RATE
TRADE_COUNT
AVG_WIN
AVG_LOSS
PAYOFF_RATIO
MAX_LOSS_STREAK
TAIL_LOSS
STABILITY
LINEARITY
PERSISTENCE
REGIME_COVERAGE
SESSION_COVERAGE
DATA_QUALITY
COST_SENSITIVITY
SLIPPAGE_SENSITIVITY
PARAMETER_STABILITY
OUT_OF_SAMPLE_PERFORMANCE
WALK_FORWARD_PERFORMANCE
MONTE_CARLO_SURVIVABILITY
SIGNAL_EXPIRY_EFFICIENCY
ACCOUNT_COMPATIBILITY
NEWS_ROBUSTNESS
OPTIONS_ROBUSTNESS
```

## Fitness specification

```text
fitness_spec_id
version
dimensions
normalization_methods
weights
hard_minimums
penalties
missing_metric_policy
sample_minimums
confidence_adjustment
quality_adjustment
selection_method
```

## Hard gates

Examples:

- minimum trade count,
- maximum drawdown,
- minimum out-of-sample performance,
- minimum data quality,
- maximum cost sensitivity,
- no critical rule violation,
- no future leakage,
- reproducible result.

## Normalization

Metric normalization is versioned.

Possible methods:

```text
MIN_MAX
ROBUST_Z_SCORE
PERCENTILE
TARGET_DISTANCE
BINARY_GATE
PIECEWISE
```

## Composite score

A composite score may be calculated only after hard gates.

It stores every component contribution.

## Pareto selection

Multi-objective Pareto selection is preferred when dimensions conflict.

A single weighted score may be used only with explicit rationale.

## Diversity preservation

Selection may penalize:

- highly correlated return paths,
- identical Signal timing,
- near-identical genotype,
- same regime dependence,
- same failure profile.

## Missing metrics

Missing metrics do not default to favorable values.

Campaign policy chooses:

```text
FAIL
PENALIZE
EXCLUDE
REQUIRE_REVIEW
```
