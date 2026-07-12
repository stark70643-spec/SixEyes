# SixEyes v3 Implementation Gap Register

**Document ID:** `SIXEYES-IMPLEMENTATION-GAPS-001`  
**Version:** `1.0.0-rc.1`  
**Status:** `OPEN`

| Gap | Domain | Component | Current state | Priority | Impact | Required action |
|---|---|---|---|---|---|---|
| GAP-001 | Foundation | Repository/build tooling | Starter structure exists; production monorepo/build pipelines not deployed. | P0 | BLOCKS_BUILD | Create executable monorepo, dependency locks, local dev environment, CI. |
| GAP-002 | Identity/Security | Authentication and RBAC | Architecture exists; production auth, sessions, RBAC, audit auth not implemented. | P0 | BLOCKS_PRODUCTION | Implement identity provider integration, roles, session hardening, tests. |
| GAP-003 | Credential Vault | Secret storage | Contracts exist; production Vault/KMS integration not deployed. | P0 | BLOCKS_INTEGRATIONS | Choose Vault/KMS, implement scoped resolution, rotation, revocation. |
| GAP-004 | Data Plane | Rithmic adapter | Profile only; API rights and implementation unverified. | P0 | BLOCKS_LIVE_MARKET | Verify rights, obtain SDK/API access, build adapter and entitlement checks. |
| GAP-005 | Historical Data | dxFeed import adapter | Profile only; packages and storage rights unverified. | P1 | BLOCKS_HISTORICAL_SCALE | Verify package/rights, build import and quality pipeline. |
| GAP-006 | Options | MenthorQ integration | No assumed public API; commercial integration unverified. | P1 | BLOCKS_VENDOR_OPTIONS | Confirm integration rights or implement alternative raw-options analytics. |
| GAP-007 | News | World Monitor adapter | Contract exists; live adapter not implemented. | P1 | DEGRADABLE | Verify repository/interface/license and implement replaceable adapter. |
| GAP-008 | Market Intelligence | MIP services | Canonical contracts exist; live orchestration not deployed. | P0 | BLOCKS_SIGNAL_CONTEXT | Implement Market State, Context, Memory, MarketDNA, Failure Memory services. |
| GAP-009 | Signals | Signal lifecycle service | Architecture/starter contracts exist; transactional service not deployed. | P0 | BLOCKS_CORE_PRODUCT | Implement candidate, QA, activation, expiry, user action, audit. |
| GAP-010 | Accounts/Risk | Account Rule and deterministic Risk services | Architecture exists; production rule engine absent. | P0 | BLOCKS_SAFE_SIGNALS | Implement rule versioning, daily state, sizing, hard blocks, replay. |
| GAP-011 | God Engine | Supervisory service | Deterministic helpers exist; production service/control plane absent. | P1 | BLOCKS_FINAL_ACTIVATION | Implement evidence assembly, trust, conflict, health, final decision. |
| GAP-012 | Runtime Control | Kill switches and degraded modes | Contracts exist; propagation/control plane not deployed. | P0 | BLOCKS_PRODUCTION | Implement scoped directives, release workflow, propagation tests. |
| GAP-013 | Historical Data | Capture writer/data lake | Architecture exists; storage and capture infrastructure absent. | P0 | BLOCKS_REPLAY | Implement object storage, writers, checkpoints, manifests, quality. |
| GAP-014 | Research | Distributed backtester | Contracts exist; no distributed execution engine. | P1 | BLOCKS_GENOME_SCALE | Implement backtest workers, deterministic fixtures, validation pipeline. |
| GAP-015 | Genome Deck | 1,000-node UI | Data contracts/layout helper exist; WebGL/Canvas UI not built. | P2 | UI_ONLY | Implement virtualized galaxy, filters, accessibility, list alternative. |
| GAP-016 | Trade Management | Manual Trade journal service | Architecture exists; production persistence and UI absent. | P1 | BLOCKS_OUTCOME_TRACKING | Implement confirmed Trade/fill/PnL/journal flows without order routing. |
| GAP-017 | Observability | Metrics/logging/tracing | Architecture exists; production stack absent. | P0 | BLOCKS_OPERATIONS | Implement telemetry, freshness/correctness alerts, SLOs. |
| GAP-018 | Deployment | Environment and release pipeline | Deployment architecture exists; infrastructure not provisioned. | P0 | BLOCKS_PRODUCTION | Implement IaC, environments, secrets, backups, release gates. |
| GAP-019 | Vendor Verification | Prices, APIs, licenses, entitlements | Profiles intentionally unverified. | P0 | BLOCKS_VENDOR_USE | Verify current official terms before purchase or implementation. |
| GAP-020 | Certification | End-to-end integration/chaos/performance | Requirements exist; live tests not executed. | P0 | BLOCKS_PRODUCTION | Execute against production-like infrastructure and record evidence. |

## Priority model

```text
P0 — required before production-capable core
P1 — required for complete intended product
P2 — valuable enhancement or advanced UX
```

## Implementation rule

Closing a gap requires evidence:

- code,
- automated tests,
- security review,
- migration and rollback,
- observability,
- current provider/license verification where applicable,
- acceptance sign-off.

A document update alone does not close an implementation gap.
