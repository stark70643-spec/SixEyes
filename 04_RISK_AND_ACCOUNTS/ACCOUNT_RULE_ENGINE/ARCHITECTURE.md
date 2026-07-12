# Account Rule Engine Architecture

**Document ID:** `SIXEYES-ACCOUNT-RULE-ENGINE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Evaluate a proposed position against the selected Account's active Rule Profile and produce a deterministic decision.

## 2. Inputs

```text
Account snapshot
active Rule Profile
User Risk Policy
Daily Account State
Signal snapshot
proposed position
Instrument Registry
News Risk
session/calendar
open positions
current time
```

## 3. Rule evaluation order

```text
Account status
→ Rule Profile validity
→ Instrument permission
→ Session and holding permission
→ News permission
→ Contract limits
→ Trade-count limits
→ Daily loss
→ Drawdown
→ Open-risk limits
→ Consistency/profit-lock restrictions
→ Position-specific validation
```

## 4. Decision

```text
ALLOW
ALLOW_WITH_CAUTION
REVIEW_REQUIRED
BLOCK
```

A decision includes:

- evaluated rule IDs,
- effective values,
- source profiles,
- pass/fail per rule,
- blocking reasons,
- warnings,
- calculated buffers,
- expiry,
- audit reference.

## 5. Reason codes

Examples:

```text
ACCOUNT_NOT_ACTIVE
RULE_PROFILE_MISSING
RULE_PROFILE_OUTDATED
CRITICAL_RULE_CONFLICT
INSTRUMENT_NOT_ALLOWED
SESSION_NOT_ALLOWED
NEWS_TRADING_PROHIBITED
OVERNIGHT_NOT_ALLOWED
MAX_CONTRACTS_EXCEEDED
MAX_DAILY_TRADES_REACHED
DAILY_LOSS_EXHAUSTED
DRAWDOWN_EXHAUSTED
OPEN_RISK_EXCEEDED
CONSISTENCY_RESTRICTION
PROFIT_LOCK_ACTIVE
STALE_ACCOUNT_DATA
```

## 6. Provider extension

Provider-specific rules use registered extension evaluators.

An extension evaluator must be versioned, deterministic, tested, and linked to Rule Profile fields.

## 7. No silent default

Missing critical input produces `BLOCK` or `REVIEW_REQUIRED`.

It never produces `ALLOW`.

## 8. Replay

The historical evaluator uses the Rule Profile and Daily State versions effective at the historical time.
