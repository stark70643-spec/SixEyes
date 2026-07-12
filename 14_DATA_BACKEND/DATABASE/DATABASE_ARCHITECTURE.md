# SixEyes v3 Database Architecture

**Document ID:** `SIXEYES-DATA-DB-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
**Owner:** `Data and Backend`  
**Dependencies:** `PROJECT_CONSTITUTION`, `CORE_TYPED_CONTRACTS`, `EVENT_BUS_DOMAIN_EVENTS`

---

## 1. Purpose

This document defines the canonical persistence architecture for SixEyes v3.

The design separates:

- relational state,
- high-volume historical market data,
- live cache and queues,
- vector retrieval,
- audit records,
- immutable source data,
- derived/versioned intelligence.

---

## 2. Storage topology

```text
PostgreSQL
├── application state
├── Accounts and rule profiles
├── Signals and Trades
├── strategies, Genomes, Campaigns
├── provider/model/plugin metadata
├── historical dataset catalog
├── jobs and state machines
├── governance/runtime decisions
├── outbox and idempotency
└── immutable audit metadata

Object Storage / Filesystem
├── raw provider events
├── normalized events
├── Parquet partitions
├── compiled bars and features
├── replay bundles
├── exported reports
└── model/research artifacts

Redis
├── short-lived locks
├── current-session state
├── rate limits
├── task coordination
├── WebSocket fan-out
└── temporary cache

Vector Store
├── Market Memory
├── Failure Memory
├── Research Journal
└── Global Knowledge retrieval
```

---

## 3. Relational schemas

Recommended logical schemas:

```text
core
security
accounts
signals
trades
market
research
genome
news
historical
providers
ai
governance
runtime
audit
integration
```

Schema separation is logical and may be implemented through PostgreSQL schemas or strongly named table prefixes.

---

## 4. Core relational entities

### Security

- users
- sessions
- credentials
- credential_versions
- credential_access_audit
- permissions
- security_incidents

### Accounts

- accounts
- funded_accounts
- broker_accounts
- funded_rule_profiles
- funded_rule_fields
- account_rule_overrides
- account_daily_state
- account_risk_limits

### Signals and Trades

- signal_candidates
- signals
- signal_status_history
- signal_evidence
- signal_negative_evidence
- signal_account_context
- signal_news_risk
- trades
- trade_fills
- trade_modifications
- trade_exit_legs
- trade_pnl_snapshots

### Providers and AI

- plugins
- providers
- provider_capabilities
- provider_subscriptions
- provider_licenses
- provider_costs
- provider_health_snapshots
- ai_providers
- ai_models
- ai_model_capabilities
- ai_model_health_snapshots
- routing_policies

### Historical

- historical_datasets
- historical_partitions
- historical_import_jobs
- historical_capture_jobs
- historical_quality_reports
- historical_gap_records
- historical_repair_jobs
- replay_bundles

### Governance and Runtime

- god_decisions
- governance_decisions
- runtime_states
- change_requests
- approvals
- rollback_records

### Integration

- outbox_events
- inbox_deduplication
- idempotency_keys
- background_jobs
- dead_letter_records

### Audit

- audit_events
- audit_event_hashes
- audit_exports
- retention_actions

---

## 5. Primary-key and identifier policy

All public domain identifiers use stable prefixed IDs.

Examples:

```text
SIG-
TRD-
ACC-
FRA-
BRA-
RULE-
GEN-
CAMP-
DS-
EVT-
AUD-
PLG-
PRV-
AIM-
GOD-
GOV-
RT-
```

Internal database primary keys may use UUIDv7 or another time-sortable unique identifier.

No business logic depends on sequential numeric IDs.

---

## 6. Time policy

All database timestamps are timezone-aware UTC.

Where market events are involved, preserve distinct times:

- exchange timestamp,
- provider timestamp,
- ingestion timestamp,
- processing timestamp,
- replay timestamp.

No timestamp field may be ambiguous about its meaning.

---

## 7. Money and price policy

Use fixed-precision numeric fields.

Never use binary floating point for persisted money.

Recommended categories:

- price: instrument-defined precision,
- quantity/contracts: integer,
- currency amount: fixed decimal with currency code,
- percentage/score: bounded decimal,
- exchange fees: fixed decimal.

Frontend formatting must not change persisted precision.

---

## 8. Immutable and append-only records

Append-only:

- raw market event references,
- Signal status history,
- Trade fills,
- Trade modification history,
- funded-rule version history,
- audit events,
- God/Governance/Runtime decision history,
- provider/model health history,
- historical data quality reports.

Corrections create new versions or compensating records.

---

## 9. High-volume data policy

Ticks, quotes, time-and-sales, DOM, and options snapshots are not stored as ordinary relational rows by default.

They are stored in compressed partitioned files such as Parquet with metadata in PostgreSQL.

Every partition stores:

- dataset ID,
- provider,
- instrument,
- contract,
- date/hour partition,
- schema version,
- record count,
- checksum,
- quality state,
- license classification,
- storage URI.

---

## 10. Retention policy

Retention is controlled by:

- provider license,
- exchange entitlement,
- research value,
- storage cost,
- data quality,
- operational need,
- legal or contractual restriction.

No `keep forever` rule may override provider rights.

Retention actions are auditable.

---

## 11. Migrations

All schema changes use versioned migrations.

Rules:

- forward migrations must be deterministic,
- destructive changes require backup and explicit approval,
- down migrations are not assumed safe,
- forward-fix and restore plans are required,
- migration tests run against representative data,
- audit tables are never truncated by ordinary migration scripts.

---

## 12. Backup and recovery

Backups include:

- PostgreSQL,
- encrypted credential records,
- object-storage metadata,
- historical dataset catalog,
- audit records,
- routing policies,
- account rules.

The Vault master key is backed up separately.

Recovery tests must verify referential integrity, version history, revoked credentials, historical checksums, and audit continuity.
