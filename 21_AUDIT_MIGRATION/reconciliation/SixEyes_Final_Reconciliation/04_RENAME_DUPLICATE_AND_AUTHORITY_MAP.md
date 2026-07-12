# Rename, Duplicate, and Authority Map

## Canonical names

| Legacy or ambiguous term | Canonical term |
|---|---|
| Six_Eyes / Six Eyes | SixEyes |
| GOD Engine | God Engine |
| Execution Advisory Layer | Execution and Trade Management Advisory Layer |
| Historical Repository | Historical Data Management |
| Published / Active Signal | ACTIVE + TRADABLE Fired Signal |
| Execution object | Trade-management advisory object unless explicitly a user-confirmed Trade |
| Market DNA | MarketDNA |
| Strategy DNA | StrategyGenome DNA |
| Broker in event infrastructure | Message Broker |
| Broker trading account | Broker Account |

## Authority boundaries

- God Engine: supervisory synthesis and final activation governance
- Governance Controller: policy, approvals, change control, and fail-closed decisions
- Runtime Control: scoped operational state application and recovery
- Risk Engine: non-overridable deterministic safety
- Account Rule Engine: selected account policy
- News Risk Engine: event actionability and risk windows
- Human user: final Trade creation and live modification authority

## Duplicate handling

Exact duplicate legacy package copies are not imported into canonical domains.

They remain only in `99_LEGACY_ARCHIVE/DUPLICATE_PACKAGE/`.
