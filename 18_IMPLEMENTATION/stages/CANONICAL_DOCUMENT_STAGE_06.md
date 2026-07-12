# Canonical Document Construction — Stage 6

**Stage ID:** `DOC-STAGE-06`  
**Status:** `FROZEN — RC1 IMPLEMENTATION BASELINE`

## Completed

- Options and Dealer Intelligence architecture
- Source and methodology classification
- Options Methodology JSON Schema
- Option Contract Registry
- Option Contract JSON Schema
- Chain normalization
- Option Chain Snapshot JSON Schema
- Greeks and IV architecture
- GEX, DEX, Vanna, and Charm exposure architecture
- Option Analytics Snapshot JSON Schema
- Dealer-position assumption framework
- Dealer levels
- Dealer Scenario Assessment JSON Schema
- Options Regime Engine
- 0DTE and expiry-risk architecture
- Options Flow Intelligence
- Freshness, quality, and degraded modes
- Historical and replay architecture
- Options domain events
- Starter Pydantic contracts
- Black-76 candidate implementation
- Exposure normalization helpers
- Options service interfaces
- Stage 6 acceptance matrix
- Unit, integration, and replay test requirements

## Permanent distinctions reinforced

```text
Raw provider data ≠ Provider-derived analytics
Provider-derived analytics ≠ SixEyes-derived analytics
Unsigned exposure ≠ Signed dealer exposure
Open interest ≠ Dealer position
Volume ≠ Open interest
Valid zero ≠ Missing value
Directional options evidence ≠ Trade permission
```

## Not claimed

- No live options provider adapter
- No production chain database
- No exchange contract ingestion
- No production IV solver
- No full higher-order Greek implementation
- No production volatility-surface engine
- No verified dealer-position model
- No live GEX/DEX/Vanna/Charm service
- No options-flow production classifier
- No options replay runner

## Next canonical document stage

Stage 7:

- Strategy Engine
- Campaign lifecycle
- Genome Engine
- Genome identity and generations
- mutation/crossover/evolution
- validation and survivability
- Strategy Vault
- Genome Deck data contracts
- 1,000+ categorized strategy-galaxy rendering model
