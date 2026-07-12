# 0DTE and Expiry Risk Architecture

**Document ID:** `SIXEYES-OPT-0DTE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Purpose

0DTE and near-expiry options can create rapid changes in Delta, Gamma, Charm, liquidity, and hedging pressure.

## Exact definition

`0DTE` means the option expiration timestamp occurs on the same exchange trading date as the valuation timestamp.

It is not defined only by local calendar date.

## Required fields

```text
is_zero_dte
minutes_to_expiry
expiration_timestamp
settlement_reference
exercise_style
liquidity_state
spread_state
gamma_concentration
charm_concentration
volume_concentration
open_interest_freshness
quality_state
warnings
```

## Risk states

```text
NORMAL
ELEVATED
HIGH
CRITICAL
EXPIRED
UNKNOWN
```

## Near-expiry safeguards

- exact clock synchronization,
- no stale chain use,
- no stale underlying reference,
- field-level timestamp checks,
- wider numerical tolerances only when documented,
- IV non-convergence visible,
- rapidly changing exposure expiry times,
- Signal options evidence receives a short freshness window.

## Expired options

Expired option contracts:

- leave the active chain,
- remain in historical records,
- cannot contribute to live exposure,
- retain settlement and outcome references when available.

## Trade boundary

0DTE risk may block or caution a new Signal according to strategy policy.

It does not automatically modify a confirmed Trade.
