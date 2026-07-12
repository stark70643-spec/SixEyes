# Complete Fired Signal Contract

**Document ID:** `SIXEYES-FIRED-SIGNAL-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
A fired Signal must be complete enough for the user to understand the setup, risk, timing, evidence, Account compatibility, and remaining uncertainty without opening another screen.

## 1. Identity

- Signal ID
- candidate ID
- NQ or GC
- actual futures contract
- LONG or SHORT
- setup type
- Strategy ID, version, and family
- Genome ID
- Campaign ID
- Generation ID
- tier
- created time
- activated time
- lifecycle state
- tradability state
- user-action state
- schema version

## 2. Entry and timing

- suggested entry
- entry-zone low/high
- current price
- maximum chase price
- entry-window start/end
- session
- market trading date
- time remaining
- prerequisite confirmation
- price-expiry condition
- session cutoff

## 3. Risk and target geometry

- stop price
- stop distance in points and ticks
- cost-adjusted risk per contract
- structural invalidation level and condition
- stop-placement explanation
- TP1 price
- TP1 distance and reward-to-risk
- TP2 price
- TP2 distance and reward-to-risk
- target allocation
- target rationale
- tick-alignment verification

## 4. Selected Account

- Account ID and display name
- Funded or Broker type
- provider or broker
- program
- variant
- stage
- Account status
- Rule Profile ID/version
- User Risk Policy ID/version
- Account Rule decision
- Risk decision
- Position Proposal ID
- suggested contracts
- maximum contracts
- total suggested risk
- daily PnL
- daily loss remaining
- drawdown remaining
- confirmed Trades remaining
- open contracts
- open risk
- profit-lock state
- Account warnings
- Account decision expiry

## 5. News Risk

- News Risk ID
- level and score
- primary event
- category
- scheduled time
- risk-window start/end
- breaking-news state
- NQ relevance
- GC relevance
- expected volatility
- source confidence
- freshness
- recommended action
- summary
- source references

## 6. Market intelligence

- Market State ID
- Market Context ID
- Institutional Assessment ID
- structure state
- trend
- regime
- liquidity
- order flow
- volatility
- session context
- multi-timeframe alignment
- historical analogies
- Failure Memory matches
- MarketDNA references

## 7. Options and dealer intelligence

- options availability
- analytics snapshot ID
- provider and methodology
- chain completeness
- OI as-of time
- GEX
- DEX
- Vanna
- Charm
- IV regime
- skew
- term structure
- dealer levels
- 0DTE state
- flow summary
- dealer-position assumption
- options freshness
- degraded or unavailable reason

Missing values remain null and visibly unavailable.

## 8. God and confidence

- God decision ID
- God Score
- final activation decision
- technical confidence
- market confidence
- options confidence
- News confidence
- Account confidence
- data-trust confidence
- conflict score
- confidence ceiling
- warnings

## 9. Evidence and explanation

- supporting evidence
- negative evidence
- unresolved noncritical conflicts
- why direction
- why now
- why entry
- why stop
- why TP1
- why TP2
- strongest opposing evidence
- remaining risk
- invalidation conditions
- expiry conditions

## 10. System health

- primary live-data provider
- provider health
- plugin health
- data freshness
- observed latency
- sequence-gap state
- required capability state
- AI-model health for advisory text
- degraded-mode state

## 11. Actions

```text
TAKE TRADE
WATCH
IGNORE
FULL ANALYSIS
```

`TAKE TRADE` is enabled only while the Signal is currently `ACTIVE + TRADABLE`.

## 12. Hard validation

A fired Signal cannot exist when:

- lifecycle is not ACTIVE,
- tradability is not TRADABLE,
- Account Rule decision is BLOCK,
- Risk decision is BLOCK,
- News action is BLOCK_ENTRY,
- God decision rejects activation,
- required evidence is stale,
- expiry is not in the future,
- actual contract is unresolved,
- TP1 reward-to-risk is below 1.
