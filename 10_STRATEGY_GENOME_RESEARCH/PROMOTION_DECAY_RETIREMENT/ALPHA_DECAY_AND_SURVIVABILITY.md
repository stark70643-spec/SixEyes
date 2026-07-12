# Alpha Decay and Survivability

**Document ID:** `SIXEYES-ALPHA-DECAY-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Alpha decay

Alpha decay is a sustained deterioration in the Strategy's expected edge relative to validated baseline.

It is not automatically:

- one loss,
- one drawdown,
- temporary low frequency,
- regime mismatch already declared by the Strategy.

## Decay dimensions

```text
EXPECTANCY_DECAY
WIN_RATE_DECAY
PAYOFF_DECAY
DRAWNDOWN_EXPANSION
SLIPPAGE_EXPANSION
FEE_SENSITIVITY
SIGNAL_FREQUENCY_SHIFT
REGIME_COVERAGE_LOSS
FEATURE_DRIFT
PROVIDER_DEPENDENCY_DRIFT
NEWS_SENSITIVITY_CHANGE
OPTIONS_RELATIONSHIP_DECAY
ACCOUNT_COMPATIBILITY_DECAY
CORRELATION_CROWDING
```

## Survivability

Candidate survivability dimensions:

- edge persistence,
- regime breadth,
- parameter stability,
- cost resilience,
- provider resilience,
- data quality resilience,
- News resilience,
- options-data dependency resilience,
- Account-rule compatibility,
- capacity,
- uniqueness,
- operational simplicity,
- Failure Memory exposure.

## States

```text
HEALTHY
WATCH
DEGRADED
DECAYED
QUARANTINED
REVALIDATION_REQUIRED
RETIRED
UNKNOWN
```

## Decay response

```text
WATCH
→ increase monitoring

DEGRADED
→ reduce production scope or move to limited

DECAYED
→ block new production activation

QUARANTINED
→ isolate pending investigation

REVALIDATION_REQUIRED
→ new Campaign or validation run

RETIRED
→ remove from production eligibility
```

No state automatically closes an open Trade.
