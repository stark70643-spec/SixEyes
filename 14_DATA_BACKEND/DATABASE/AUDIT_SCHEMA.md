# Audit Schema

**Document ID:** `SIXEYES-AUDIT-SCHEMA-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Purpose

Audit records answer:

- who or what acted,
- what changed,
- when it changed,
- why it changed,
- what evidence supported it,
- what approval existed,
- whether the action succeeded,
- what the previous and new states were.

## Required fields

```text
audit_id
audit_type
actor_type
actor_id
action
target_type
target_id
occurred_at
correlation_id
causation_id
source_component
decision_id
approval_id
previous_state_reference
new_state_reference
reason_code
human_readable_reason
result
risk_classification
security_classification
metadata_without_secrets
previous_hash
record_hash
```

## Audit categories

- authentication,
- credential lifecycle,
- provider/model routing,
- funded-rule changes,
- account overrides,
- Signal lifecycle,
- Signal expiry,
- TAKE TRADE,
- Trade confirmation,
- Trade modifications,
- fills and exits,
- News Risk changes,
- God decisions,
- governance decisions,
- runtime-control changes,
- historical repair,
- license decisions,
- production promotion.

## Immutability

Audit records are append-only.

A correction creates a new compensating audit record.

## Tamper evidence

Audit records may be hash-chained by partition or time window.

Tamper evidence does not replace database and infrastructure security.

## Secret prohibition

Audit payloads must never contain:

- credentials,
- tokens,
- passwords,
- private certificates,
- full broker account numbers,
- raw AI keys,
- decrypted connection strings.
