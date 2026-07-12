# User Risk Policy

**Document ID:** `SIXEYES-RISK-POLICY-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Policy fields

```text
risk_policy_id
name
version
currency
max_risk_per_trade
max_risk_percent_per_trade
max_daily_loss
max_daily_trades
max_open_contracts
max_instrument_contracts
max_total_open_risk
max_drawdown
daily_profit_lock
daily_stop_after_profit
allowed_sessions
news_policy
overnight_policy
weekend_policy
instrument_limits
minimum_reward_to_risk
position_rounding_policy
effective_from
effective_to
status
```

## Strictest limit

```text
effective_limit = minimum(valid applicable limits)
```

For boolean permissions, any hard prohibition wins.

## Minimum reward-to-risk

```text
minimum_reward_to_risk = 1.0
```

SixEyes supports:

```text
TP1 = 1:1
TP2 = 1:2
```

## Profit controls

A daily target or profit lock may:

- lower subsequent risk,
- lower maximum contracts,
- block new Trades,
- require a reasoned user override where policy permits.

It cannot close an open Trade automatically.

## Policy versioning

A lower limit may become effective immediately after confirmation.

A higher limit requires explicit confirmation and a new version.

Historical decisions retain the prior policy version.
