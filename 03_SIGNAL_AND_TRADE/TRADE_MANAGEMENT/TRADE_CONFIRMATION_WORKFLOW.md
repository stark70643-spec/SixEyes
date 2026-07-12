# Actual Position Confirmation Workflow

**Document ID:** `SIXEYES-TRADE-CONFIRM-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Preconditions

The selected Signal must currently be:

```text
lifecycle_status = ACTIVE
tradability_status = TRADABLE
```

The selected Account and every required decision must remain valid.

## 2. Actual position form

The user enters or confirms:

- selected Account,
- actual futures contract,
- LONG or SHORT,
- intended contracts,
- actual or planned entry price,
- actual stop,
- TP1,
- TP2,
- target allocation,
- expected commissions and fees,
- expected slippage,
- entry time or intended entry window,
- notes.

## 3. Revalidation

Before showing the confirmation summary:

- re-read Signal lifecycle version,
- re-read Account state,
- re-read Rule Profile,
- re-read Daily State,
- re-run Account Rule decision,
- re-run deterministic Risk,
- re-check News Risk,
- re-check God decision,
- verify current price and maximum chase,
- verify expiry,
- verify tick alignment,
- verify whole-contract quantity,
- verify TP1 at least 1:1,
- verify actual contracts do not exceed current maximum.

## 4. Confirmation summary

Show:

- Signal identity,
- Account identity,
- current lifecycle and expiry countdown,
- intended entry,
- stop,
- TP1 and TP2,
- contracts,
- risk per contract,
- cost-adjusted total risk,
- daily loss remaining after proposed risk,
- drawdown remaining after proposed risk,
- expected maximum loss,
- News Risk,
- warnings,
- explicit statement that no order will be submitted.

## 5. Explicit confirmation

The user must take a deliberate confirm action.

The confirmation carries:

```text
confirmation_id
client_request_id
idempotency_key
expected_signal_version
expected_account_state_version
confirmation_timestamp
```

## 6. Atomic creation

One transaction:

1. verify idempotency key unused,
2. lock or compare-and-set Signal,
3. verify Signal still ACTIVE + TRADABLE,
4. verify all decisions still current,
5. create Trade,
6. create initial lifecycle snapshot,
7. consume Signal,
8. increment confirmed Trade count,
9. reserve open risk where policy requires,
10. write outbox events,
11. write audit records,
12. commit.

## 7. Initial Trade state

When actual entry fill is recorded at confirmation:

```text
Trade state = OPEN
```

When confirmation creates a manual Trade shell awaiting actual fill:

```text
Trade state = CONFIRMED_AWAITING_ENTRY
```

A Trade shell does not claim an actual fill.

## 8. Cancellation

Cancelling before commit:

- creates no Trade,
- does not consume Signal,
- does not increment Trade count,
- returns user action to the prior state.

## 9. Race conditions

Confirmation loses when:

- Signal expires first,
- Signal invalidates first,
- another confirmation consumes the Signal first,
- Account becomes blocked,
- Risk maximum drops below entered quantity.

The user receives the exact blocking reason.

## 10. No automatic execution

The confirmation screen must state:

```text
This records a Trade in SixEyes.
It does not place an order with a broker.
```
