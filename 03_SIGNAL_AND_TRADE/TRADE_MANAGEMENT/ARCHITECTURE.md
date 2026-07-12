# SixEyes Manual Trade Management Architecture

**Document ID:** `SIXEYES-TRADE-ARCH-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
**Owner:** `Trade Management`  
**Primary markets:** `NQ`, `GC`

---

## 1. Purpose

Trade Management records and evaluates a Trade only after the user explicitly chooses a valid Signal, supplies actual position details, passes fresh validation, and confirms the Trade.

It supports:

- manual Trade confirmation,
- entry and exit fills,
- multiple entry fills,
- partial exits,
- weighted-average entry,
- realized and unrealized PnL,
- commissions, exchange fees, and slippage,
- lifecycle and Account updates,
- Signal-versus-Trade comparison,
- Trade journal,
- daily, weekly, and monthly reporting,
- correction and audit workflows.

It does not route orders or execute Trades automatically.

---

## 2. Constitutional separation

```text
Signal
≠ Trade

Theoretical Signal outcome
≠ Actual Trade outcome

Suggested position
≠ Confirmed position

Target reached theoretically
≠ Actual exit fill

Broker connection
≠ Execution permission
```

---

## 3. Canonical workflow

```text
ACTIVE + TRADABLE Signal
→ TAKE TRADE
→ current-state revalidation
→ actual position form
→ confirmation summary
→ explicit user confirmation
→ Trade created
→ Signal consumed
→ Account Daily State updated
→ manual/imported fills recorded
→ PnL recalculated
→ Trade partially closed or closed
→ journal and reports updated
```

---

## 4. Manual-control boundary

Trade Management may:

- validate entered position data,
- calculate position and PnL,
- record fills,
- calculate costs and slippage,
- show warnings,
- compare Signal and Trade outcomes,
- prepare reports.

It may not:

- submit an order,
- cancel an order,
- modify a broker position,
- move a stop automatically,
- close a Trade automatically,
- infer an unreported actual fill as fact.

---

## 5. Core artifacts

```text
TradeConfirmationRequest
Trade
TradeLifecycleSnapshot
TradeFill
TradeCostRecord
MarkPriceSnapshot
TradePnLSnapshot
TradeJournalEntry
SignalTradeComparison
TradeReport
TradeCorrection
```

---

## 6. Position model

A Trade has one:

- Account,
- instrument,
- actual futures contract,
- direction,
- originating Signal.

It may have:

- multiple entry fills,
- multiple partial exit fills,
- multiple fee records,
- multiple mark-price snapshots,
- multiple journal entries.

A Trade cannot reverse direction inside the same Trade.

A fill that would cross the position through zero is rejected. Closing and opening the opposite direction require separate Trades.

---

## 7. Quantity invariants

```text
entered_quantity = Σ entry_fill_quantity

exited_quantity = Σ exit_fill_quantity

open_quantity =
    entered_quantity − exited_quantity
```

Required:

```text
entered_quantity ≥ 0
exited_quantity ≥ 0
open_quantity ≥ 0
```

For a confirmed open Trade:

```text
entered_quantity > 0
```

For a closed Trade:

```text
open_quantity = 0
```

---

## 8. Price and money authority

All price values must:

- reference the actual futures contract,
- align to the Instrument Registry tick,
- use the Registry point value,
- use fixed-decimal money arithmetic,
- store currency and rounding policy,
- preserve formula versions.

---

## 9. Inventory method

Stage 10 adopts a versioned weighted-average-cost method for realized PnL.

A different inventory method requires a new PnL methodology version.

---

## 10. Account state

Confirmed Trade creation and fill updates may update:

- confirmed Trade count,
- open contracts,
- open risk,
- realized PnL,
- unrealized PnL where applicable,
- daily loss remaining,
- drawdown remaining,
- profit-lock state.

Updates are transactional and idempotent.

---

## 11. Fail-closed behavior

Block Trade confirmation or fill processing when:

- Signal is not currently ACTIVE + TRADABLE,
- Account is not ACTIVE,
- Rule or Risk decision expired,
- actual quantity exceeds maximum,
- actual entry/stop/targets are invalid,
- actual contract differs without explicit revalidation,
- tick alignment fails,
- duplicate confirmation is detected,
- exit quantity exceeds open quantity,
- cost currency conflicts,
- required Account data is stale.

---

## 12. Auditability

Every material action records:

- user,
- request ID,
- prior state,
- new state,
- source,
- timestamp,
- formula versions,
- reason,
- correlation ID,
- audit reference.

Historical records are never silently rewritten.
