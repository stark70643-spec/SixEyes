# Canonical Document Construction — Stage 4

**Stage ID:** `DOC-STAGE-04`  
**Status:** `FROZEN — RC1 IMPLEMENTATION BASELINE`

## Completed

- Instrument Registry
- Officially verified candidate NQ and GC economics
- Instrument JSON Schema and Registry records
- Data Engine architecture
- Canonical Market Event contract and JSON Schema
- Normalization rules
- Session and Exchange Calendar architecture
- Session Calendar JSON Schema
- Feature Registry
- Feature Definition JSON Schema
- Formula Governance
- Core Formula Reference
- Live/Replay Equivalence
- Starter market-data Pydantic contracts
- Instrument math implementation
- Bar builder
- Core formula implementation
- Stage 4 acceptance matrix
- Instrument/formula unit tests
- Live/replay integration test requirements

## Verified candidate contract values

```text
NQ
- multiplier: $20 per index point
- minimum tick: 0.25
- tick value: $5

GC
- contract unit: 100 troy ounces
- minimum tick: $0.10 per ounce
- tick value: $10
- point value: $100
```

These values remain Registry data and require periodic exchange re-verification.

## Not claimed

- No live provider adapter
- No production symbol resolver
- No current exchange calendar ingestion
- No running Feature Store
- No full formula library
- No benchmarked latency
- No live/replay runner

## Next canonical document stage

Stage 5:

- Market State Engine
- Market Context Layer
- Market Memory
- Failure Memory
- MarketDNA
- Market Knowledge Graph
- Institutional Intelligence contracts
- data-quality and provider-health propagation through MIP
