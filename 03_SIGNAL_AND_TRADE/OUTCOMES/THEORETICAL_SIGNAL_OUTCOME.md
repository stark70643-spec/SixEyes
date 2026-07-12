# Theoretical Signal Outcome Tracking

**Document ID:** `SIXEYES-SIGNAL-OUTCOME-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Measure what happened to the Signal setup independently of whether the user took a Trade.

## 2. Separation

```text
Theoretical Signal outcome
≠ Actual Trade outcome
```

A valid Signal may win theoretically while the actual Trade loses because of a different entry, stop, quantity, exit, fee, or user action.

## 3. Evaluation basis

The outcome policy defines:

- reference entry,
- entry-zone fill policy,
- maximum chase,
- stop,
- TP1,
- TP2,
- target allocation,
- activation time,
- expiry time,
- invalidation behavior,
- session boundary,
- ambiguous same-event ordering,
- data resolution.

## 4. Outcome states

```text
PENDING
NO_THEORETICAL_ENTRY
ENTRY_ASSUMED
TP1_REACHED
TP2_REACHED
STOP_REACHED
EXPIRED_NO_ENTRY
INVALIDATED_NO_ENTRY
PARTIAL_TARGET_THEN_STOP
AMBIGUOUS
DATA_INSUFFICIENT
CANCELLED
FINALIZED
```

## 5. Entry policy

Candidate policies:

```text
FIRST_TOUCH
MIDPOINT_TOUCH
SUGGESTED_ENTRY_TOUCH
WORST_PRICE_IN_ZONE
BEST_PRICE_IN_ZONE
REPLAY_FILL_MODEL
```

The policy is versioned.

## 6. Same-bar ambiguity

Bar-only data may not reveal whether stop or target occurred first.

Possible handling:

```text
MARK_AMBIGUOUS
CONSERVATIVE_STOP_FIRST
REQUIRE_LOWER_TIMEFRAME_DATA
REPLAY_EVENT_ORDER
```

SixEyes must not silently choose the favorable result.

## 7. Tracking after expiry

If no theoretical entry occurred before expiry:

```text
EXPIRED_NO_ENTRY
```

Post-expiry price movement may be stored for research, but it does not change the official outcome.

## 8. Tracking after consumption

Theoretical tracking continues after a Trade is confirmed.

This enables comparison with actual Trade execution.

## 9. Metrics

- entry achieved,
- time to entry,
- maximum favorable excursion,
- maximum adverse excursion,
- TP1 reached,
- TP2 reached,
- stop reached,
- time to targets,
- theoretical gross PnL,
- theoretical R result,
- expiry efficiency,
- missed-opportunity result,
- ambiguity state,
- data-quality state.

## 10. Data lineage

Every result references:

- historical/live event dataset,
- Instrument Registry,
- fill policy,
- outcome policy,
- formula version,
- calendar version,
- quality warnings.

## 11. No Account mutation

Theoretical outcomes do not alter:

- Account balance,
- daily PnL,
- drawdown,
- Trade count,
- actual Trade PnL.
