# Strategy Survivability Framework

**Document ID:** `SIXEYES-SURVIVABILITY-001-LEGACY-2A288F67`
**Version:** `1.0.0-candidate.1`  
**Status:** `ARCHIVED — SUPERSEDED BY FROZEN RC1`

## Purpose

Survivability tests whether an edge remains usable across time, regimes, costs, parameter changes, and adverse conditions.

## Required validation families

### Data separation

- in-sample,
- validation,
- out-of-sample,
- walk-forward,
- untouched holdout.

### Regime

- trend,
- range,
- high volatility,
- low volatility,
- news-heavy,
- options-driven,
- thin liquidity,
- session transitions.

### Cost stress

- commissions,
- exchange fees,
- slippage,
- spread,
- delayed entry,
- partial fill,
- missed entry.

### Parameter stress

- local perturbation,
- lookback change,
- threshold change,
- session-boundary shift,
- stop/target sensitivity.

### Time stability

- rolling windows,
- yearly/quarterly splits,
- pre/post structural changes,
- contract-roll periods.

### Monte Carlo

- Trade-order reshuffle,
- outcome bootstrap,
- slippage distribution,
- missed-signal simulation,
- latency perturbation.

## Survivability states

```text
UNTESTED
WEAK
CONDITIONAL
ROBUST
HIGHLY_ROBUST
FAILED
UNKNOWN
```

## Survival criteria

A candidate cannot be promoted solely because of high average performance.

It must survive:

- adverse cost assumptions,
- multiple time periods,
- required regimes,
- parameter neighborhoods,
- minimum sample constraints.

## Failure Memory integration

Survivability queries Failure Memory for matching historical failures.

Critical recurring failures reduce or block promotion.

## Alpha decay

Survivability stores:

- recent versus historical performance,
- edge decay estimate,
- confidence,
- deterioration trigger,
- retirement threshold.

Alpha Decay Engine may later update these values, but cannot silently retire a production strategy without governance.
