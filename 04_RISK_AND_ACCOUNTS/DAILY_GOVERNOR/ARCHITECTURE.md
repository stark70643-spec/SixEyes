# Daily Loss, Drawdown, and Trade Governor

**Document ID:** `SIXEYES-DAILY-GOVERNOR-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Maintain deterministic Account-day state and block new Trades when daily or drawdown restrictions are exhausted.

## 2. Trading-day identity

The Account trading day follows the verified provider/broker Rule Profile and calendar.

It may differ from UTC date.

## 3. Daily State

```text
daily_state_id
account_id
trading_date
rule_profile_version
risk_policy_version
starting_balance
current_balance
realized_pnl
unrealized_pnl
high_water_mark
daily_loss_threshold
daily_loss_remaining
drawdown_threshold
drawdown_remaining
confirmed_trades_taken
trades_remaining
open_contracts
open_risk
profit_lock_state
breach_state
source_timestamp
freshness_state
created_at
updated_at
```

## 4. Trade count

Default:

```text
confirmed Trade created = one Trade counted
```

Generated, watched, ignored, expired, invalidated, or blocked Signals do not count.

Provider-specific counting rules must be explicit and verified.

## 5. Daily loss

A profile defines:

- starting reference,
- realized/unrealized inclusion,
- fees inclusion,
- reset time,
- threshold behavior,
- breach moment.

The engine does not assume one universal formula.

## 6. Drawdown

The profile supplies an exact algorithm.

Examples:

### Static

```text
threshold = fixed_reference − max_loss_amount
```

### Trailing intraday equity

```text
high_water_mark =
    max(previous_high_water_mark, current_equity)

threshold =
    max(
        profile_floor,
        high_water_mark − trailing_amount
    )
```

### Trailing end-of-day

The high-water mark updates only from the defined end-of-day equity or balance snapshot.

### Realized-balance trailing

The high-water mark changes only from realized balance.

These examples are templates, not provider assumptions.

## 7. Profit lock and daily stop

A policy may define:

```text
NORMAL
RISK_REDUCED
NEW_TRADES_BLOCKED
USER_REVIEW_REQUIRED
```

Reaching a daily profit target does not automatically close an open Trade.

## 8. Breach

A breach is append-only and auditable.

A corrected data source may create a superseding state, but the original breach decision remains historical.

## 9. Stale state

If daily Account data is stale beyond policy:

```text
new Trade decision = BLOCK or REVIEW_REQUIRED
```
