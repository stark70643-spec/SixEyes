# Recommended Implementation Order

## Milestone 0 — Repository and local development

- executable monorepo,
- dependency locks,
- local services,
- environment configuration,
- CI,
- code quality,
- test runner,
- migration tooling.

## Milestone 1 — Security, identity, audit, and Credential Vault

- authentication,
- RBAC,
- user scope,
- audit event store,
- secret storage,
- secret rotation and revocation,
- no secret logging.

## Milestone 2 — Registries and reference data

- Instrument Registry,
- contracts and exchange calendars,
- Formula Registry,
- Capability Registry,
- provider/model profiles,
- schema registry.

## Milestone 3 — Data ingestion and Historical Data Creator

- provider-neutral event envelope,
- capture writer,
- partitions and checkpoints,
- manifests and checksums,
- quality reports,
- explicit gaps.

## Milestone 4 — Account and deterministic Risk

- funded and broker Account models,
- Rule Profile lifecycle,
- user Risk policy,
- daily state,
- drawdown/profit-lock state,
- position proposal.

## Milestone 5 — Market Intelligence Platform core

- Market State,
- Market Context,
- Market Memory,
- MarketDNA,
- institutional evidence,
- Failure Memory,
- health and provenance.

## Milestone 6 — News and options intelligence

- official News connectors,
- World Monitor adapter when verified,
- event normalization,
- options raw/derived separation,
- News Risk,
- NQ/GC relevance.

## Milestone 7 — Strategy and Signal lifecycle

- Strategy Registry,
- Genome Registry,
- Candidate generation,
- QA,
- expiry,
- activation transaction,
- fired Signal payload,
- user Signal actions.

## Milestone 8 — God Engine and Runtime Control

- evidence trust,
- conflict arbitration,
- health,
- final activation governance,
- kill switches,
- degraded modes,
- rollback and recovery.

## Milestone 9 — Manual Trade Management

- explicit Trade confirmation,
- fills,
- partial exits,
- realized/unrealized PnL,
- journal,
- Signal-versus-Trade comparison.

## Milestone 10 — Research system and Genome Deck

- Campaigns,
- Generations,
- distributed backtests,
- validation,
- promotion queue,
- decay/survivability,
- 1,000-node Genome Deck.

## Milestone 11 — Production hardening

- full observability,
- backups and DR,
- performance tests,
- chaos tests,
- security review,
- provider/legal verification,
- release certification.

## Rule

Do not start with the full UI while the authoritative domain services and event contracts remain mocks.
