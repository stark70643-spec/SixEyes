# Position Sizing Architecture

**Document ID:** `SIXEYES-POSITION-SIZING-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Calculate suggested and maximum whole-contract quantity.

## 2. Budget candidates

```text
per_trade_budget
daily_remaining_budget
drawdown_remaining_budget
open_risk_remaining_budget
margin_budget
provider_contract_cap
user_contract_cap
strategy_contract_cap
instrument_contract_cap
```

## 3. Monetary maximum

For each monetary budget:

```text
contracts_by_budget =
    floor(
        usable_budget
        / cost_adjusted_risk_per_contract
    )
```

A safety reserve may reduce usable budget:

```text
usable_budget = max(0, budget − reserve)
```

## 4. Final maximum

```text
maximum_contracts =
    minimum(
        contracts_by_per_trade_budget,
        contracts_by_daily_budget,
        contracts_by_drawdown_budget,
        contracts_by_open_risk_budget,
        contracts_by_margin,
        provider_contract_cap,
        user_contract_cap,
        strategy_contract_cap,
        instrument_contract_cap
    )
```

Only applicable and verified limits participate.

## 5. Suggested contracts

Suggested contracts may be lower than the maximum based on:

- Signal confidence,
- data quality,
- provider health,
- News Risk,
- options quality,
- daily PnL state,
- recent loss streak,
- user policy.

Any confidence-based reduction is versioned and cannot raise quantity above the deterministic maximum.

## 6. Whole contracts

Futures quantity is a non-negative integer.

SixEyes does not round upward.

## 7. Zero-size result

When maximum contracts is zero:

```text
decision = BLOCK
reason = NO_SAFE_POSITION_SIZE
```

## 8. Actual position

At `TAKE TRADE`, the user enters actual contracts.

Actual contracts are revalidated and may be lower than suggested.

They may not exceed the current maximum.
