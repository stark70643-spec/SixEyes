# Claude Build Handoff — SixEyes v3

## What are you trying to achieve?

Build SixEyes v3 as a personal-use market-intelligence and trading-signal terminal for NQ and GC futures.

The system researches, validates, supervises, and displays Signals. It does not place orders.

The canonical repository defines the required architecture, domain boundaries, schemas, deterministic helpers, UI contracts, safety controls, and tests.

## Primary product outcomes

- live NQ and GC market context,
- Market Intelligence Platform,
- Market Memory and MarketDNA,
- options and dealer intelligence,
- News Intelligence and News Risk,
- Strategy/Genome research lifecycle,
- Genome Deck galaxy with up to 1,000 active Strategy nodes,
- Account-aware Signal generation,
- funded-account rule awareness,
- deterministic Risk and position suggestions,
- explicit Signal expiry and tradability,
- manual Trade confirmation and outcome tracking,
- Historical Data Manager and Creator,
- plugin and AI Model Settings Control Center,
- God Engine supervisory governance,
- audit, replay, rollback, and kill switches.

## Constitutional boundaries

```text
Signal ≠ Trade
Suggested position ≠ Confirmed position
No order routing
No automated execution
No automatic Trade closing
No automatic Strategy promotion
AI model ≠ God Engine
Recommendation ≠ production change
Credential plaintext never leaves Vault
Unknown ≠ safe
Architecture complete ≠ production complete
```

## How to use the repository

1. Read `README.md`.
2. Read Stage 16 integration closure.
3. Read Stage 17 final audit and gap register.
4. Build in the order defined by `IMPLEMENTATION_ORDER.md`.
5. Use canonical schemas and IDs; do not invent alternatives silently.
6. Keep domain ownership strict.
7. Make every cross-service operation idempotent and auditable.
8. Add tests before marking a gap closed.
9. Preserve all hard-authority boundaries.
10. Ask for verification when a provider API, price, license, or entitlement is unknown.

## Non-negotiable implementation rules

- One service owns each mutable aggregate.
- Database tables are not shared-write integration points.
- Cross-service integration uses explicit APIs/events.
- Production decisions are deterministic.
- AI may summarize, classify, extract, recommend, or explain only in approved roles.
- AI output never overrides hard rules.
- Historical replay cannot use future knowledge.
- Actual futures contracts remain primary identity.
- Continuous contracts are derived.
- Open Trades are never auto-modified.
- Broker integrations remain read-only.
- Every production-impacting decision stores versioned evidence and audit lineage.

## Deliverable standard

Every implementation milestone must include:

- code,
- schemas,
- migrations,
- unit tests,
- integration tests,
- replay tests where applicable,
- security tests,
- observability,
- migration/rollback,
- updated gap register,
- acceptance evidence.

Do not describe a component as complete because an interface or mock exists.
