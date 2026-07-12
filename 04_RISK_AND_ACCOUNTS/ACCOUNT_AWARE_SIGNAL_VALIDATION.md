# Account-Aware Signal Validation

**Document ID:** `SIXEYES-ACCOUNT-SIGNAL-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Transform a market-valid Signal candidate into an Account-specific actionability decision.

## 2. Input

```text
Signal candidate
selected Account
active Rule Profile
User Risk Policy
Daily Account State
News Risk
Instrument Registry
current session
open positions
estimated costs
provider and data health
```

## 3. Workflow

```text
Signal candidate exists
→ Account selected
→ Account Rule Engine
→ deterministic Risk Engine
→ position sizing
→ News/session revalidation
→ Account-specific decision
```

## 4. Decision states

```text
ACCOUNT_ALLOW
ACCOUNT_ALLOW_WITH_CAUTION
ACCOUNT_REVIEW_REQUIRED
ACCOUNT_BLOCK
```

Only a valid Account allow decision may contribute to downstream `ACTIVE + TRADABLE`.

## 5. Required fired-Signal Account fields

- selected Account ID and display name,
- Funded or Broker type,
- provider/program/variant/stage,
- Rule Profile version,
- Risk Policy version,
- maximum contracts,
- suggested contracts,
- risk per contract,
- total suggested risk,
- daily loss remaining,
- drawdown remaining,
- Trades remaining,
- daily PnL,
- Account decision,
- blocking or caution reasons,
- decision expiry.

## 6. Expiry and revalidation

Account decisions expire when:

- Signal price or time window changes,
- Daily State changes,
- a Trade is confirmed,
- Account balance changes,
- Rule Profile changes,
- News Risk changes,
- session changes,
- open risk changes,
- provider data becomes stale.

## 7. TAKE TRADE revalidation

When the user selects `TAKE TRADE`, actual entry, quantity, stop, targets, fees, and slippage are revalidated.

A prior suggested proposal does not guarantee that the actual position is allowed.

## 8. Signal expiry

If a Signal expires, Account approval cannot keep it tradable.

```text
EXPIRED Signal → NOT_TRADABLE
```

## 9. No Account selected

A Signal may remain visible for research or watching, but it cannot display an Account-valid `TAKE TRADE` action.
