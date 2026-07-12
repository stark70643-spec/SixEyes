# Trade Lifecycle

**Document ID:** `SIXEYES-TRADE-LIFECYCLE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Lifecycle states

```text
DRAFT
CONFIRMING
CONFIRMED_AWAITING_ENTRY
OPEN
PARTIALLY_CLOSED
CLOSED
CANCELLED
REJECTED
VOIDED_BY_CORRECTION
ARCHIVED
```

## 2. Standard transitions

```text
DRAFT → CONFIRMING
CONFIRMING → CONFIRMED_AWAITING_ENTRY
CONFIRMING → OPEN
CONFIRMING → CANCELLED
CONFIRMING → REJECTED
CONFIRMED_AWAITING_ENTRY → OPEN
CONFIRMED_AWAITING_ENTRY → CANCELLED
OPEN → PARTIALLY_CLOSED
OPEN → CLOSED
PARTIALLY_CLOSED → PARTIALLY_CLOSED
PARTIALLY_CLOSED → CLOSED
CLOSED → ARCHIVED
CANCELLED → ARCHIVED
REJECTED → ARCHIVED
any terminal record → VOIDED_BY_CORRECTION through controlled correction
```

## 3. State meanings

### CONFIRMED_AWAITING_ENTRY

The user confirmed an intended Trade but no actual entry fill is yet recorded.

It is not an open market position.

### OPEN

At least one entry fill exists and open quantity is positive.

No exit fill has reduced quantity, or exited quantity is zero.

### PARTIALLY_CLOSED

At least one exit fill exists and open quantity remains positive.

### CLOSED

Open quantity is zero.

### VOIDED_BY_CORRECTION

The historical Trade record was materially invalid and replaced through a controlled correction workflow.

The original record remains auditable.

## 4. Derived-state principle

Where possible, lifecycle is derived from immutable fills:

```text
no entry fills → CONFIRMED_AWAITING_ENTRY
entry quantity > 0 and exit quantity = 0 → OPEN
0 < open quantity < entry quantity → PARTIALLY_CLOSED
open quantity = 0 and entry quantity > 0 → CLOSED
```

## 5. No automatic close

A theoretical stop or target event does not close the actual Trade.

A Trade closes only from recorded actual exit fills or a controlled correction.

## 6. Concurrency

Fill application uses:

- Trade version,
- idempotency key,
- expected open quantity,
- transactional lock or compare-and-set.

Duplicate fills do not change quantity twice.

## 7. Terminal-state protection

A CLOSED, CANCELLED, REJECTED, or ARCHIVED Trade cannot accept ordinary fills.

Corrections use a separate workflow.

## 8. Trade versus Signal lifecycle

Signal expiry or invalidation may occur while the Trade remains OPEN.

The system records the relationship but does not mirror states automatically.
