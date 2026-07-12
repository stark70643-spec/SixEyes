# Market Intelligence Platform Integration Closure

**Document ID:** `SIXEYES-MIP-INTEGRATION-CLOSURE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
**Owner:** `Market Intelligence Platform`

## 1. Purpose

Close the canonical integration model across Market Memory, MarketDNA, Institutional Intelligence, Options/Dealer Intelligence, News Intelligence, Strategy/Genome Research, Signal generation, Account/Risk, God Engine governance, Historical Data Management, and the terminal.

## 2. MIP role

The MIP is the evidence-composition and market-context layer.

It may:

- assemble certified market evidence,
- construct Market State and Market Context,
- query Market Memory,
- generate MarketDNA descriptors,
- integrate institutional, options, News, and regime evidence,
- publish normalized intelligence artifacts,
- expose confidence, conflicts, health, and freshness.

It may not:

- bypass Account or deterministic Risk,
- approve a Trade,
- route an order,
- treat provider analytics as exchange truth,
- conceal missing or conflicting evidence.

## 3. Canonical orchestration

```text
Live and Historical Sources
→ Capability Router
→ Source Adapters
→ Raw/Normalized Evidence
→ Quality and Health
→ Market State
→ Market Context
→ Market Memory Retrieval
→ MarketDNA
→ Institutional Intelligence
→ Options/Dealer Intelligence
→ News Intelligence
→ Strategy Eligibility
→ Signal Candidate
→ Signal QA
→ Account and Risk
→ God Engine
→ Signal Activation Transaction
→ User Trade Confirmation
→ Trade and PnL
→ Historical Capture and Learning
```

## 4. MIP composition package

Every MIP package contains:

```text
mip_context_id
instrument
actual_contract
market_state_id
market_context_id
market_memory_match_ids
market_dna_id
institutional_assessment_id
options_state_id
news_risk_ids
source_health_snapshot_ids
conflict_ids
evidence_trust_ids
quality_state
freshness_state
confidence_ceiling
warnings
created_at
expires_at
```

## 5. Critical distinctions

```text
MIP context ≠ Signal
Market Memory match ≠ forecast certainty
MarketDNA ≠ Strategy
Institutional assessment ≠ confirmed institution position
Options analytics ≠ exchange truth
News relevance ≠ direction
MIP confidence ≠ probability of profit
```

## 6. Expiry

The MIP package expires at the earliest expiry of any required dependency.

Expired context cannot activate a new Signal.

## 7. Conflict handling

Material conflicts remain attached to the MIP package.

Critical unresolved conflicts produce:

```text
quality_state = BLOCKED or UNKNOWN
production_eligibility = false
```

## 8. Historical integration

Every production MIP package is captured by Historical Data Creator and references the exact source, methodology, health, and policy versions required for replay.
