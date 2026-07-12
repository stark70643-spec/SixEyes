# Formula Rewrite Queue

Every formula specification must include:

- Name and version
- Purpose
- Exact equation
- Inputs and units
- NQ/GC applicability
- Tick-size and multiplier source
- Timeframe and session semantics
- Lookback and initialization
- Missing/stale-data behavior
- Numerical precision and rounding
- Invalid-input behavior
- Calibration method
- Expected output range
- Deterministic test vectors
- Property-based tests
- Source and owner
- Deprecation and migration policy

## P0 — Safety and Trade Accounting

1. Long/short gross and net PnL
2. Partial-exit weighted PnL
3. Risk per contract and total risk
4. Actual R:R and 1:1 / 1:2 targets
5. Daily loss and drawdown remaining
6. Trade-count and daily-target state
7. Signal expiry conditions
8. Tradability predicate
9. Account-aware maximum contracts
10. Fees and slippage

## P1 — Signal Decision

1. Technical confidence
2. Market confidence
3. Options confidence
4. Confluence
5. Conflict score
6. Negative evidence
7. News Risk
8. Final actionability
9. Signal decay
10. Data-quality confidence propagation

## P2 — Market and Options

1. Market regime
2. Liquidity sweep/reclaim
3. Order-flow and delta
4. Volatility compression/expansion
5. GEX/DEX
6. Vanna/Charm
7. IV surface and skew
8. Session profiles
9. Market DNA similarity
10. Knowledge-graph confidence

## P3 — Alpha and Learning

1. Alpha health
2. Alpha decay
3. Drift
4. Survivability
5. Expected edge lifetime
6. Genome fitness
7. Institutional Alpha Score
8. Engine trust weighting
9. Confidence calibration
10. Strategy resurrection criteria
