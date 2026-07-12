# Signal Lifecycle, Expiry, Invalidation, and Tradability

**Document ID:** `SIXEYES-SIGNAL-LIFECYCLE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Lifecycle states

```text
FORMING
VALIDATING
ACTIVE
EXPIRED
INVALIDATED
BLOCKED
RESEARCH_ONLY
ARCHIVED
```

## 2. Tradability states

```text
TRADABLE
NOT_TRADABLE
CONSUMED
```

## 3. User-action states

```text
NONE
WATCHING
IGNORED
TAKE_TRADE_STARTED
TAKEN
```

## 4. Valid combinations

```text
FORMING        + NOT_TRADABLE
VALIDATING     + NOT_TRADABLE
ACTIVE         + TRADABLE
ACTIVE         + CONSUMED
EXPIRED        + NOT_TRADABLE
INVALIDATED    + NOT_TRADABLE
BLOCKED        + NOT_TRADABLE
RESEARCH_ONLY  + NOT_TRADABLE
ARCHIVED       + NOT_TRADABLE
```

No other combination is valid.

## 5. Standard transitions

```text
FORMING → VALIDATING
VALIDATING → ACTIVE
VALIDATING → BLOCKED
VALIDATING → RESEARCH_ONLY
ACTIVE → EXPIRED
ACTIVE → INVALIDATED
ACTIVE + TRADABLE → ACTIVE + CONSUMED
ACTIVE + CONSUMED → EXPIRED
ACTIVE + CONSUMED → INVALIDATED
EXPIRED → ARCHIVED
INVALIDATED → ARCHIVED
BLOCKED → ARCHIVED
RESEARCH_ONLY → ARCHIVED
```

A consumed Signal remains linked to its confirmed Trade.

## 6. Expiry

Expiry means the setup is no longer enterable because its permitted opportunity window ended.

Expiry reasons include:

```text
TIME_WINDOW_ENDED
SESSION_CUTOFF
MAXIMUM_CHASE_EXCEEDED
PRICE_MOVED_AWAY
NEWS_WINDOW_STARTED
ACCOUNT_DECISION_EXPIRED
RISK_DECISION_EXPIRED
GOD_DECISION_EXPIRED
DATA_BECAME_STALE
OPTIONS_EVIDENCE_EXPIRED
PROVIDER_CAPABILITY_LOST
MANUAL_EXPIRY
```

On expiry:

```text
ACTIVE + TRADABLE
→ EXPIRED + NOT_TRADABLE
```

Required effects:

- disable TAKE TRADE,
- remove from tradable queue,
- record time and reason,
- preserve complete history,
- continue theoretical outcome tracking where possible,
- publish event and audit record.

## 7. Invalidation

Invalidation means the market thesis or structural condition failed.

Reasons include:

```text
STRUCTURAL_LEVEL_BROKEN
SETUP_CONDITION_FAILED
OPPOSING_EVIDENCE_BECAME_CRITICAL
REGIME_CHANGED
NEWS_INVALIDATED_THESIS
OPTIONS_REGIME_CHANGED
STRATEGY_REVOKED
DATA_CORRECTION_INVALIDATED_SETUP
MANUAL_INVALIDATION
```

Invalidation is distinct from expiry.

## 8. Consumed Signal

When a user confirms a Trade:

```text
ACTIVE + TRADABLE
→ ACTIVE + CONSUMED
user_action_status = TAKEN
```

The Signal is no longer available for another ordinary TAKE TRADE action.

## 9. Trade independence

Expiry or invalidation after Trade confirmation:

- updates Signal status,
- may notify the user,
- does not automatically close or change the Trade.

## 10. Atomic transition

Every transition writes in one transaction:

- new lifecycle state,
- new tradability state,
- reason,
- effective time,
- status-history record,
- domain event,
- audit record.

## 11. Scheduler and event triggers

Expiry checks may be triggered by:

- clock schedule,
- market price event,
- session transition,
- News event,
- provider-health event,
- Account-state event,
- evidence freshness event.

The effective transition is idempotent.
