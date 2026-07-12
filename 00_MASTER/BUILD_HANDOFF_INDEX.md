# SixEyes Build Handoff Index

## Recommended implementation order

```text
1. Repository and CI foundation
2. Identity, authorization, audit, Credential Vault
3. Instrument/contract/calendar registries
4. Capability Registry, provider adapters, routing
5. Historical storage and live capture
6. Market-data normalization and quality
7. MIP, Options, News, Institutional engines
8. Account and deterministic Risk
9. Strategy Registry and Signal lifecycle
10. God Engine and runtime control
11. Trade Management and PnL
12. Terminal shell and page modules
13. Research/Genome and Genome Deck
14. Observability, recovery, certification
```

## First production milestone

A read-only NQ/GC terminal with:

- real-time market data,
- historical capture,
- MIP context,
- News risk,
- Account/Risk setup,
- non-tradable Signal preview,
- complete health and audit.

## Second milestone

Add governed active Signals and explicit manual Trade recording without order routing.

## Build gates

Each milestone requires:

- schema and contract tests,
- integration tests,
- security review,
- replay test,
- observability,
- rollback,
- acceptance evidence.
