# Transactional Outbox and Idempotency

**Document ID:** `SIXEYES-EVENT-OUTBOX-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Purpose

Critical state changes and their domain events must not diverge.

Example:

```text
Signal becomes EXPIRED
+
SignalExpired event is recorded
```

Both must commit in one database transaction.

## Outbox workflow

```text
Application transaction
├── update aggregate state
└── insert outbox event

Commit
→ Outbox worker claims event
→ Publish to transport
→ Mark published
```

## Delivery semantics

The initial target is:

```text
AT LEAST ONCE DELIVERY
+
IDEMPOTENT CONSUMERS
```

Exactly-once claims are prohibited unless proven end to end.

## Event states

```text
PENDING
CLAIMED
PUBLISHED
FAILED_RETRYABLE
FAILED_PERMANENT
DEAD_LETTERED
```

## Retry policy

Retry classification is explicit:

- transient transport failure,
- provider unavailable,
- database timeout,
- invalid event schema,
- consumer business rejection,
- authorization failure,
- poison payload.

Permanent failures move to dead-letter review.

## Idempotency

Idempotency keys are scoped by operation.

Examples:

```text
take_trade:{signal_id}:{account_id}
credential_rotate:{credential_id}:{request_id}
funded_rules_apply:{account_id}:{profile_version}
historical_import:{provider}:{instrument}:{date_range}
```

Duplicate requests return the original successful result where safe.

## Consumer deduplication

Consumers record processed event IDs or deterministic deduplication keys.

Repeated events must not:

- create duplicate Trades,
- double-count fills,
- apply the same rule version twice,
- rotate a credential twice,
- create duplicate historical datasets.

## Ordering

Ordering guarantees are scoped to an aggregate.

Examples:

- Signal lifecycle events ordered by Signal ID.
- Trade events ordered by Trade ID.
- Credential events ordered by Credential ID.
- Account rule events ordered by Account ID.

No global ordering is assumed.

## Expiry safety

Signal expiry uses a single transaction:

1. verify Signal is ACTIVE + TRADABLE,
2. update lifecycle to EXPIRED,
3. update tradability to NOT_TRADABLE,
4. write expiry reason/time,
5. insert SignalExpired event,
6. insert audit event,
7. commit.

If any step fails, none of the state change is committed.
