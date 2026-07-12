# Deterministic Risk Engine Architecture

**Document ID:** `SIXEYES-RISK-ENGINE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Calculate the monetary risk and validate the proposed position using the Instrument Registry, Account buffers, User Risk Policy, Signal structure, and estimated costs.

## 2. Required inputs

- instrument and actual contract,
- direction,
- proposed entry,
- proposed stop,
- TP1 and TP2,
- proposed contracts,
- Instrument Registry version,
- Account Rule decision,
- User Risk Policy,
- Daily State,
- existing open risk,
- estimated commissions, exchange fees, and stop slippage,
- data freshness.

## 3. Risk per contract

Long:

```text
price_risk = entry_price − stop_price
```

Short:

```text
price_risk = stop_price − entry_price
```

```text
market_risk_per_contract =
    price_risk × point_value

cost_adjusted_risk_per_contract =
    market_risk_per_contract
    + estimated_round_trip_cost
    + estimated_stop_slippage_cost
```

Risk must be positive and tick-aligned.

## 4. Total proposed risk

```text
total_proposed_risk =
    cost_adjusted_risk_per_contract
    × contracts
```

## 5. Reward-to-risk

Long:

```text
reward = target − entry
risk = entry − stop
```

Short:

```text
reward = entry − target
risk = stop − entry
```

```text
reward_to_risk = reward / risk
```

Actual TP1 must be at least 1:1. TP2, when used, targets 1:2 within declared tick tolerance.

## 6. Risk budgets

Candidate risk budgets:

```text
per_trade_budget
daily_loss_budget
drawdown_budget
total_open_risk_budget
margin_budget
instrument_contract_budget
Account contract budget
```

Position sizing uses the strictest budget.

## 7. Decision

```text
ALLOW
ALLOW_WITH_CAUTION
BLOCK
REVIEW_REQUIRED
```

Hard block examples:

- Account Rule decision BLOCK,
- risk per contract exceeds every available budget,
- proposed contracts exceed calculated maximum,
- reward-to-risk below 1,
- daily loss or drawdown exhausted,
- instrument economics unverified,
- stop not tick-aligned,
- required data stale.

## 8. AI boundary

AI may explain the Risk decision.

AI does not calculate or override the deterministic decision.
