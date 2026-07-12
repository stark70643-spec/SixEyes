# Canonical Document Construction — Stage 8

**Stage ID:** `DOC-STAGE-08`  
**Status:** `FROZEN — RC1 IMPLEMENTATION BASELINE`

## Completed

- Account Management and deterministic Risk architecture
- Funded Account architecture
- Funded Rule Profile
- Funded Rule Profile JSON Schema
- Funded Account Rules AI
- Funded Rules AI Result JSON Schema
- Broker Account architecture
- Broker Account JSON Schema
- Account Rule Engine
- Account Rule Decision JSON Schema
- User Risk Policy
- User Risk Policy JSON Schema
- Deterministic Risk Engine
- Position Sizing architecture
- Position Proposal JSON Schema
- Daily Loss, Drawdown, and Trade Governor
- Daily Account State JSON Schema
- Account-aware Signal validation
- Accounts/Risk domain events
- Starter Pydantic contracts
- Deterministic risk, sizing, drawdown, and rule-evaluation helpers
- Service interfaces
- Stage 8 acceptance matrix
- Unit, integration, replay, and security requirements

## Permanent distinctions reinforced

```text
Market validity ≠ Account compatibility
Account compatibility ≠ Risk approval
Risk approval ≠ Trade confirmation
Suggested contracts ≠ Actual contracts
AI-extracted rule ≠ Verified active rule
Broker connection ≠ Execution permission
Signal count ≠ Confirmed Trade count
```

## Not claimed

- No live funded-provider rule crawler
- No production Funded Rules AI service
- No provider-specific Rule Profiles
- No live broker adapter
- No Account database migrations
- No production Daily Governor
- No production risk API
- No order routing
- No automatic execution

## Next canonical document stage

Stage 9:

- Signal candidate pipeline
- Signal QA
- ACTIVE + TRADABLE lifecycle
- expiry and invalidation engine
- fired-Signal full payload
- News/Account/Risk/God activation gates
- WATCH and IGNORE
- theoretical Signal outcome tracking
