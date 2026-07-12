# Service Boundaries and Ownership

**Document ID:** `SIXEYES-SERVICE-BOUNDARIES-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Canonical bounded services

```text
Identity and Access
Credential Vault
Capability Registry and Router
Market Data Ingestion
Options/Dealer Intelligence
News Intelligence
Historical Data Manager
Historical Data Creator
Market Intelligence Platform
Research/Strategy/Genome
Signal Lifecycle
Account and Risk
Trade Management
God Engine
Governance and Runtime Control
Terminal Backend Gateway
Observability and Audit
```

## Ownership rules

- one service owns each mutable aggregate,
- other services consume immutable snapshots or events,
- no shared database writes across service ownership,
- credentials are resolved only by approved adapters,
- Signal lifecycle is owned by Signal service,
- Trade lifecycle is owned by Trade Management,
- Account rules and Risk are owned by Account/Risk,
- God decisions are owned by God Engine,
- dataset manifests are owned by Historical Data Management.

## Cross-service consistency

Use:

- idempotency keys,
- transactional outbox,
- inbox deduplication,
- correlation and causation IDs,
- optimistic concurrency,
- append-only audit events,
- explicit compensating actions.

Distributed transactions are not assumed.

## Forbidden coupling

- frontend direct database access,
- plugin direct write to Signal or Trade stores,
- AI model direct runtime control,
- MIP direct Account mutation,
- research direct production activation,
- News direct Trade closure.
