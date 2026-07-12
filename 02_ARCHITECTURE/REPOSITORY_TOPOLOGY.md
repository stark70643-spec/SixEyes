# SixEyes v3 Repository Topology

**Document ID:** `SIXEYES-ARCH-REPO-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
**Owner:** `Core Architecture`

---

## 1. Purpose

This document defines the canonical repository topology, dependency direction, package ownership, artifact boundaries, and implementation rules for SixEyes v3.

---

## 2. Repository principles

- One canonical responsibility per module.
- No business logic in the frontend.
- No provider SDK usage inside domain engines.
- No credentials in source code.
- No circular domain dependencies.
- Cross-domain events are versioned.
- Transactional validation may use stable synchronous interfaces.
- High-volume market data is not stored as ordinary relational rows by default.
- Every critical contract has executable schemas and tests.
- Legacy sources remain read-only in the archive.

---

## 3. Canonical layers

```text
Presentation
→ API / Application Services
→ Domain Services and Engines
→ Repositories and Event Publication
→ Databases / Object Storage / External Adapters
```

The presentation layer cannot bypass application services.

Adapters cannot inject provider-specific objects into domain logic.

---

## 4. Runtime package boundaries

### 4.1 Core

```text
backend/app/core/
├── config
├── dependency_injection
├── security
├── credential_vault
├── logging
├── telemetry
├── events
├── errors
└── clock
```

### 4.2 Domain

```text
backend/app/domain/
├── signals
├── trades
├── accounts
├── risk
├── news
├── historical
├── market
├── options
├── genome
├── god
├── governance
├── runtime
├── providers
├── ai_models
└── research
```

### 4.3 Infrastructure

```text
backend/app/infrastructure/
├── database
├── cache
├── object_storage
├── event_transport
├── providers
├── ai
├── news
├── monitoring
└── encryption
```

### 4.4 Application services

```text
backend/app/services/
├── signal_service
├── trade_service
├── account_service
├── risk_service
├── news_service
├── historical_service
├── provider_service
├── ai_model_service
├── governance_service
└── runtime_service
```

---

## 5. Dependency rules

Allowed:

```text
API → Application Service
Application Service → Domain Interface
Domain Service → Repository Interface
Infrastructure Adapter → Domain Interface implementation
Domain Event Publisher → Event Transport Interface
```

Forbidden:

```text
Frontend → Database
Frontend → Provider SDK
API Router → SQL
Domain Engine → Rithmic SDK
Domain Engine → MenthorQ SDK
Domain Engine → World Monitor implementation
Domain Engine → Credential database
News AI → Credential Vault plaintext
```

---

## 6. Event versus synchronous communication

Use synchronous interfaces for:

- transactional validation,
- permission checks,
- risk checks,
- account checks,
- direct queries,
- user-confirmation workflows.

Use events for:

- state propagation,
- asynchronous processing,
- audit trails,
- historical capture,
- notifications,
- learning pipelines,
- replay.

The Event Bus is primary for asynchronous cross-domain integration, but not the only communication mechanism.

---

## 7. Data-storage placement

### PostgreSQL

Use for:

- Accounts,
- rule profiles,
- Signals,
- Trades,
- fills,
- strategies,
- Genomes,
- Campaigns,
- decisions,
- provider/model records,
- job metadata,
- catalog metadata,
- audit records.

### Parquet/object storage

Use for:

- ticks,
- quotes,
- trades/time-and-sales,
- DOM,
- options snapshots,
- replay partitions,
- compiled bars and features.

### Redis/cache

Use for:

- current-session state,
- WebSocket fan-out,
- job coordination,
- rate limits,
- short-lived locks.

### Vector storage

Use for:

- Market Memory retrieval,
- Failure Memory,
- Journal retrieval,
- knowledge search.

---

## 8. Naming rules

- Python packages: `snake_case`
- TypeScript files: `PascalCase` for components, `camelCase` for utilities
- API routes: plural resource nouns
- Events: `PastTenseDomainAction`
- IDs: stable prefixed identifiers
- Canonical project name: `SixEyes`
- Canonical engine name: `God Engine`

---

## 9. Document/source-code separation

Architecture documents live outside runtime source trees.

Runtime source code may reference document IDs but must not contain large copied architecture prose.

Every implementation stage maps documents to source modules through an implementation manifest.

---

## 10. Legacy handling

The legacy ZIP is read-only.

Canonical documents record:

- source legacy file,
- adopted sections,
- superseded sections,
- migration decision,
- canonical destination.

Duplicate package files are never copied into active canonical domains.

---

## 11. Build order

1. repository/CI foundation,
2. authentication and Credential Vault,
3. database/events/audit/observability,
4. provider/model registries,
5. Historical Data Manager,
6. Historical Data Creator,
7. Data Engine and Feature Store,
8. Accounts and deterministic Risk,
9. Signal lifecycle and expiry,
10. Trade/fill/PnL,
11. News Intelligence,
12. Options,
13. Strategy/Genome,
14. God/Governance/Runtime,
15. AI knowledge,
16. advanced learning,
17. hardening/certification.
