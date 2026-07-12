# Canonical Document Construction — Stage 10 Acceptance Matrix

**Document ID:** `SIXEYES-TEST-STAGE10-001`  
**Status:** `FROZEN — RC1`
## Human control

- [ ] Trade is created only after explicit user confirmation.
- [ ] Recording a Trade does not place an order.
- [ ] WATCH/IGNORE never create Trades.
- [ ] Signal consumption and Trade creation are atomic.
- [ ] Duplicate confirmation cannot create duplicate Trades.
- [ ] Expired or invalidated Signal cannot be consumed.

## Trade identity and state

- [ ] Trade references one Signal, Account, instrument, and actual contract.
- [ ] Planned and actual values remain separate.
- [ ] Lifecycle is consistent with fill quantities.
- [ ] Closed Trade has zero open quantity.
- [ ] Trade cannot reverse direction inside one record.
- [ ] Terminal Trade cannot accept ordinary fills.

## Fills and partial exits

- [ ] Fill quantity is a positive whole number.
- [ ] Prices align to instrument tick.
- [ ] Exit quantity cannot exceed open quantity.
- [ ] Partial exit produces PARTIALLY_CLOSED.
- [ ] Final exit produces CLOSED.
- [ ] Scale-in after exit is blocked by default.
- [ ] Duplicate fills are idempotent.
- [ ] Fills are append-only and corrected through lineage.

## PnL and costs

- [ ] Weighted-average entry is deterministic.
- [ ] Long and short realized PnL are correct.
- [ ] Unrealized PnL uses fresh mark source.
- [ ] Commissions, exchange, clearing, platform, and other fees remain separate.
- [ ] Slippage reference and sign are explicit.
- [ ] Realized and unrealized PnL remain separate.
- [ ] Estimated net liquidation PnL is labeled estimated.
- [ ] Fixed-decimal money arithmetic is used.
- [ ] PnL snapshots preserve formula and Registry versions.

## Account integration

- [ ] Confirmed Trade count updates once.
- [ ] Open contracts and open risk update transactionally.
- [ ] Fill correction recomputes Account state.
- [ ] Theoretical Signal outcome never changes Account state.
- [ ] Stale required Account data blocks confirmation.

## Signal comparison

- [ ] Signal and Trade outcomes remain separate.
- [ ] Entry, quantity, exit, fees, and slippage differences are explicit.
- [ ] Reconciliation residual is checked.
- [ ] Comparison does not rewrite either history.

## Journal and reports

- [ ] Journal entries are revisioned and append-only.
- [ ] AI journal text is labeled.
- [ ] Daily, weekly, monthly, and custom reports are supported.
- [ ] Open Trades remain separate from realized results.
- [ ] Report input IDs and methodology are recorded.
- [ ] Exports preserve user isolation and redact secrets.

## Corrections and audit

- [ ] No destructive silent delete exists.
- [ ] Material correction may void and replace a Trade.
- [ ] Original and replacement records remain linked.
- [ ] Audit includes every Trade, fill, PnL, correction, journal, and report action.
