# SixEyes v3 Final Architecture Freeze Certificate

**Certificate ID:** `SIXEYES-V3-FREEZE-RC1`  
**Architecture release:** `SixEyes v3 Canonical Architecture RC1`  
**Status:** `FROZEN_ARCHITECTURE_READY_FOR_IMPLEMENTATION`  
**Approved by:** `User explicit instruction`  
**Approval date:** `2026-07-12`  
**Generated at:** `2026-07-11T19:55:04.385446+00:00`

## Frozen scope

- Constitution and authority hierarchy
- Service and aggregate ownership
- Signal/Trade separation and manual confirmation
- Account and deterministic Risk controls
- MIP, options, News, God Engine, and Runtime boundaries
- Plugin/model/credential architecture
- Historical Data Manager and Creator
- Strategy/Genome/Campaign/Generation lifecycle
- Genome Deck contracts
- Terminal, backend, event, audit, replay, deployment, observability, and recovery architecture
- Claude implementation handoff

## Constitutional protections

```text
Signal ≠ Trade
Suggested position ≠ Confirmed position
No order routing
No automated execution
No automatic Trade closing
No automatic Strategy promotion
AI model ≠ God Engine
Recommendation ≠ production change
Unknown ≠ safe
Architecture complete ≠ production complete
```

## Excluded mutable facts

Prices, vendor APIs, licenses, exchange entitlements, storage rights, redistribution rights, model availability, funded-account rules, and dependency versions must be verified during implementation.

## Change control

Any architecture change requires a superseding version, impact assessment, migration and rollback plan, tests, and approval.

## Claude entry point

`22_CLAUDE_HANDOFF/CLAUDE_START_HERE_FROZEN_RC1.md`
