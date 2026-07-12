# Signal-to-Trade Handoff

**Document ID:** `SIXEYES-SIGNAL-TRADE-HANDOFF-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
```text
ACTIVE + TRADABLE Signal
→ User clicks TAKE TRADE
→ workflow state TAKE_TRADE_STARTED
→ fresh Signal/News/Account/Risk/God revalidation
→ actual position form
→ actual entry, contracts, stop, TP1, TP2, time, fees, slippage
→ deterministic validation
→ user reviews confirmation summary
→ explicit confirmation
→ Trade and Signal consumption committed atomically
```

## Atomic commit

One transaction:

1. verify idempotency key unused,
2. verify Signal still ACTIVE + TRADABLE,
3. create Trade,
4. set Signal tradability to CONSUMED,
5. set user action to TAKEN,
6. store consumed time and Trade ID,
7. update Daily Account State,
8. create outbox events,
9. create audit records,
10. commit.

## Failure

If Trade creation fails, the Signal remains tradable unless another valid state change occurred.

## Cancellation

Cancelling the form returns action state from `TAKE_TRADE_STARTED` to the previous allowed state, usually `NONE` or `WATCHING`.

## Trade-count rule

Only the successfully confirmed Trade updates default Trade count.

## Expiry race

If expiry and confirmation race, transactional locking and version checks permit only one valid result.

A confirmation cannot consume an already-expired Signal.
