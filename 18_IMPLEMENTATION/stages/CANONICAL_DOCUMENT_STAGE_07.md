# Canonical Document Construction — Stage 7

**Stage ID:** `DOC-STAGE-07`  
**Status:** `FROZEN — RC1 IMPLEMENTATION BASELINE`

## Completed

- Strategy/Genome research architecture
- Strategy Engine
- Strategy Specification and JSON Schema
- Campaign lifecycle and JSON Schema
- Canonical Campaign, Genome, and Generation ID rules
- Genome identity and lineage
- Genome Engine and JSON Schema
- Mutation and crossover architecture
- Generation lifecycle
- Fitness and selection architecture
- Survivability framework
- Validation Gateway
- Strategy Vault and JSON Schema
- Genome Deck galaxy architecture
- Galaxy layout model
- Genome Deck node JSON Schema
- Frontend behavior
- Strategy/Campaign/Genome/Vault events
- Starter Pydantic contracts
- Deterministic mutation and crossover helpers
- Multi-dimensional fitness helper
- Service interfaces
- Stage 7 acceptance matrix
- Unit, integration, replay, and performance requirements

## Canonical identifiers

```text
Campaign:   #CAMP-01
Genome:     #A7X
Generation: GEN-01
```

## Permanent distinctions reinforced

```text
Strategy ≠ Genome
Genome ≠ Generation
Generation ≠ Campaign
Campaign winner ≠ Production strategy
Vaulted ≠ Active
Active strategy ≠ Fired Signal
Fired Signal ≠ Trade
```

## Not claimed

- No running Campaign scheduler
- No distributed Genome evaluator
- No production mutation policy
- No production crossover policy
- No full backtest engine
- No Monte Carlo engine
- No Strategy Vault database
- No production Genome Deck renderer
- No benchmarked 1,000-node UI
- No production promotion workflow

## Next canonical document stage

Stage 8:

- Funded Accounts
- Broker Accounts
- Account Rule Engine
- Funded Account Rules AI
- deterministic Risk Engine
- daily loss/drawdown/trade governor
- Account-aware Signal validation
- position sizing
- daily target and stop rules
