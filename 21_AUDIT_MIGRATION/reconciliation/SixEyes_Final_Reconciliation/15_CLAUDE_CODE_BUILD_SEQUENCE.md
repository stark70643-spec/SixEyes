# Claude Code Build Sequence

## Mandatory agent instruction

```text
Read:
1. User-approved v3 freeze
2. Master Architecture Index
3. Current stage implementation specification
4. Relevant contracts and tests

Build only the requested stage.
Do not modify frozen architecture.
Do not invent provider APIs.
Do not create automatic trade execution.
Run all tests.
Return:
- files created
- files changed
- tests run and results
- assumptions
- unresolved issues
- security considerations

Stop after the requested stage.
```

## Build stages

1. Repository foundation
2. Security and Credential Vault
3. Database, audit, events, observability
4. Plugin/provider/model registries and mock adapters
5. Historical Data Manager
6. Historical Data Creator
7. Data Engine and Feature Store
8. Funded/Broker Accounts and deterministic Risk
9. Signal lifecycle, expiry, and full fired-signal contract
10. Manual Signal-to-Trade and PnL
11. News Intelligence and World Monitor
12. Options and dealer intelligence
13. Strategy, validation, replay, Genome Engine, Genome Deck
14. God Engine, Governance, Runtime Control
15. AI knowledge, recommendations, and journal
16. Alpha/edge learning and advanced engines
17. Production hardening and certification
