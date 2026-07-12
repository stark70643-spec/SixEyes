# Signal User Actions: WATCH, IGNORE, and TAKE TRADE

**Document ID:** `SIXEYES-SIGNAL-ACTIONS-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. WATCH

WATCH means the user wants continued visibility.

Effects:

- user-action state becomes `WATCHING`,
- Signal remains tradable if lifecycle permits,
- prominent updates may be surfaced,
- expiry/invalidation continues normally,
- no Trade is created,
- no Account Trade count is consumed.

WATCH may be removed before expiry.

## 2. IGNORE

IGNORE means the user does not intend to act on the Signal.

Effects:

- user-action state becomes `IGNORED`,
- the Signal may leave the default personal action queue,
- theoretical outcome tracking continues,
- no Trade is created,
- no Account Trade count is consumed.

IGNORE does not change objective lifecycle state.

## 3. TAKE TRADE

Clicking TAKE TRADE:

```text
ACTIVE + TRADABLE
→ TAKE_TRADE_STARTED
→ current-state revalidation
→ actual position form
→ user confirmation
→ Trade creation
→ Signal CONSUMED + TAKEN
```

Starting the workflow does not yet consume the Signal.

Consumption occurs atomically with confirmed Trade creation.

## 4. Revalidation

The workflow revalidates:

- Signal still ACTIVE + TRADABLE,
- current time before expiry,
- current price within permitted range,
- actual Account still ACTIVE,
- Rule decision current,
- Risk decision current,
- actual contracts within maximum,
- actual entry/stop/targets valid,
- News Risk still permits entry,
- God decision still current.

## 5. Idempotency

Trade confirmation uses an idempotency key such as:

```text
confirm_trade:{signal_id}:{account_id}:{confirmation_id}
```

Duplicate confirmation cannot create duplicate Trades.

## 6. Action history

Every user action stores:

- action ID,
- Signal ID,
- user ID,
- action,
- prior action state,
- new action state,
- timestamp,
- optional reason,
- client request ID,
- correlation ID.

## 7. Expired or invalid Signal

TAKE TRADE is disabled.

WATCH and IGNORE may remain available as organizational actions where UI policy permits.
