# Implementation Stage Index

| Stage | Name | Scope |
|---:|---|---|
| 01 | Repository foundation | Repository, CI, linting, type checking, dependency locks, documentation validation. |
| 02 | Security and Credential Vault | Authentication, sessions, encrypted credentials, masking, redaction, audit. |
| 03 | Database, events, audit, observability | Migrations, event envelope, outbox/idempotency, logs, metrics, traces. |
| 04 | Plugin/provider/model registries | Capabilities, health, routers, mock adapters, provider/model status. |
| 05 | Historical Data Manager | Catalog, imports, coverage, quality, repair, storage. |
| 06 | Historical Data Creator | Live capture, raw/normalized/compiled pipeline, daily compilation. |
| 07 | Data Engine and Feature Store | Canonical events, features, sessions, formula registry. |
| 08 | Accounts and deterministic risk | Funded/Broker accounts, rules, account validation, daily governor. |
| 09 | Signal lifecycle and fired-Signal contract | Candidate, QA, ACTIVE-only tradability, expiry, full payload. |
| 10 | Manual Trade and PnL | TAKE TRADE, actual position, fills, partial exits, PnL. |
| 11 | News Intelligence | World Monitor adapter, sources, News Risk, signal/active-Trade alerts. |
| 12 | Options and dealer intelligence | Options, Greeks, GEX, dealer/IV context. |
| 13 | Strategy, validation, replay, Genome | Campaigns, validation, Genome Engine, Genome Deck. |
| 14 | God Engine, Governance, Runtime | Final activation, approvals, scoped states, recovery. |
| 15 | AI knowledge and recommendations | Model routing, agents, journal, knowledge, funded-rule AI. |
| 16 | Alpha and advanced learning | AIDE, drift, survivability, learning, retirement/resurrection. |
| 17 | Hardening and certification | Performance, security, replay, backup/restore, incident drills. |
