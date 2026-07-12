# Signal-versus-Trade Outcome Comparison

**Document ID:** `SIXEYES-SIGNAL-TRADE-COMPARE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Purpose

Explain the difference between:

- the theoretical Signal setup,
- the user's actual Trade execution,
- the final outcomes.

## Comparison fields

### Identity

- Signal ID,
- Trade ID,
- Account,
- Strategy,
- Genome,
- instrument and contract.

### Entry

```text
Signal reference entry
Actual weighted average entry
Entry slippage
Entry delay
Entry-zone compliance
Maximum-chase compliance
```

### Position

```text
Suggested contracts
Maximum contracts
Actual entered contracts
Actual maximum open contracts
```

### Stop and targets

```text
Signal stop
Actual stop
Signal TP1/TP2
Actual exits
Target allocation difference
Stop-distance difference
```

### Outcome

```text
Theoretical Signal R result
Actual Trade R result
Theoretical gross PnL
Actual realized gross PnL
Actual net PnL
Difference due to entry
Difference due to exit timing
Difference due to quantity
Difference due to fees
Difference due to slippage
Difference due to manual management
```

## Classification

```text
MATCHED_SIGNAL_EXECUTION
BETTER_THAN_SIGNAL
WORSE_THAN_SIGNAL
LATE_ENTRY
EARLY_EXIT
STOP_MOVED
TARGET_CHANGED
OVERSIZED
UNDERSIZED
PARTIAL_FILL
MANUAL_OVERRIDE
INSUFFICIENT_DATA
```

Multiple labels may apply.

## No blame rule

The comparison is analytical.

It must not rewrite the Signal outcome or imply that every difference is an error.

## Formula transparency

Every contribution and residual must be visible.

Unexplained residual beyond tolerance produces a reconciliation warning.

## Use

The comparison supports:

- Trade journal,
- execution-quality reporting,
- Strategy research,
- Failure Memory,
- user behavior analysis,
- Alpha Decay and survivability studies.

It does not modify the historical Trade.
