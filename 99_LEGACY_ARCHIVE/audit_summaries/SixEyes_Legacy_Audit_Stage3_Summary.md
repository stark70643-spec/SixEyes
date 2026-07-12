# SixEyes Legacy Audit — Stage 3 Summary

## Scope completed

All **12 chapters of TDS-001** were audited against the current SixEyes freezes and Master Architecture Index.

- Documents audited: **12**
- Combined size: **2646 lines**
- Combined words: **4875**
- Chapter 1 legacy status: **Frozen v1.0**
- Chapters 2–12 legacy status: **Draft**

## Main conclusion

TDS-001 contains a strong engineering foundation, especially its human-authority rule, modular Kernel, plugin lifecycle, event contracts, typed configuration, observability, security principles, testing, versioning, coding governance, and readiness gates.

It cannot remain authoritative unchanged because it predates the current frozen architecture and contains no executable implementation evidence.

## Highest-value parts to retain

- Human authority and no automated trade execution
- Deterministic and explainable processing
- Immutable raw data and versioned artifacts
- Lightweight Kernel and plugin lifecycle
- Capability and health registries
- Structured events and replay compatibility
- Typed configuration and dependency injection
- Structured logs, metrics, traces, and immutable audit
- Least privilege and secure sessions
- Correctness before performance
- Multi-layer testing and release gates
- ADRs, manifests, rollback, incident, and readiness governance

## Most important supersessions

1. **Signal lifecycle**
   - Only `ACTIVE + TRADABLE` signals are tradable.
   - Fired signals must contain the full setup, account, News Risk, evidence, invalidation, targets, expiry conditions, and health context.
   - After expiry, status changes to `EXPIRED`, `TAKE TRADE` is disabled, and the signal remains in history for theoretical outcome analysis.

2. **Signal versus Trade**
   - A generated or fired signal is not a confirmed trade.
   - Trade exists only after account selection, actual position entry, validation, and user confirmation.

3. **Theme**
   - The current dark-purple/lime-green theme with larger bold typography remains authoritative.
   - No legacy cyan/blue styling is restored.

4. **Secrets**
   - Environment variables alone are no longer the canonical secret system.
   - The encrypted Credential Vault is authoritative.

5. **Historical data**
   - Imports/replay are extended by Historical Data Manager and Historical Data Creator.

6. **News**
   - Macro alerts are extended by World Monitor, News Intelligence, and per-signal News Risk.

7. **Accounts**
   - Funded Accounts and Broker Accounts, versioned funded rules, and account-aware signals are required.

## Readiness finding

TDS-001 Chapter 12 is a useful readiness specification, but its legacy acceptance cannot be treated as implementation certification because the legacy ZIP contains documentation rather than a running Kernel, Event Bus, security service, CI/CD pipeline, or tested deployment.

## Next stage

Stage 4 should audit **TDS-002 Chapter 2**, beginning with provider/data acquisition, live pipelines, Market State, context, memory, Market DNA, knowledge graph, institutional intelligence, signals, signal status, and risk.
