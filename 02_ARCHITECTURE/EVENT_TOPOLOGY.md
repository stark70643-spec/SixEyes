# Event Topology and Canonical Envelope

**Document ID:** `SIXEYES-EVENT-TOPOLOGY-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Canonical event envelope

```text
event_id
event_type
event_version
aggregate_type
aggregate_id
sequence_number
occurred_at
recorded_at
producer
schema_version
correlation_id
causation_id
idempotency_key
environment
market
instrument
user_scope
payload_reference
payload_checksum
classification
retention_class
```

## Topic families

```text
source.market.*
source.options.*
source.news.*
source.broker_read.*
historical.*
mip.*
research.*
signal.*
account_risk.*
trade.*
god.*
governance.*
runtime.*
settings.*
audit.*
```

## Delivery semantics

```text
AT_LEAST_ONCE_DELIVERY
+ IDEMPOTENT_CONSUMERS
+ PER_AGGREGATE_ORDERING
```

Single-application business effects require idempotent state transitions and storage constraints.

## Schema evolution

- additive compatible change preferred,
- breaking change creates new event version,
- producer and consumer compatibility recorded,
- replay retains historical schema,
- adapters perform explicit upcasting.

## Dead-letter handling

A dead-letter event includes reason, retry count, original envelope reference, first/last failure time, and review state.

Dead letters cannot silently disappear.
