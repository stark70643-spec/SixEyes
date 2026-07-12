# SixEyes End-to-End Dependency Graph

**Document ID:** `SIXEYES-E2E-DEPENDENCY-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Hard authority chain

```text
Security
→ Licensing / Entitlements
→ Runtime Control
→ Instrument Registry
→ Account Rule Engine
→ Deterministic Risk
→ Hard News Policy
→ Signal QA
→ God Engine
→ Signal Activation Transaction
→ Explicit User Trade Confirmation
```

No lower layer can weaken a higher hard authority.

## 2. Evidence chain

```text
Provider/Official/User Sources
→ Credential-scoped Adapters
→ Raw Evidence
→ Normalization
→ Data Quality
→ Capability Health
→ Historical Capture
→ MIP / Options / News / Institutional Engines
→ Strategy and Genome Eligibility
→ Signal Candidate
```

## 3. Learning chain

```text
Signals and Trades
→ Theoretical vs Actual Outcomes
→ Historical Data Creator
→ Market Memory
→ Failure Memory
→ Alpha Decay
→ Research Campaign Recommendation
→ Validation
→ Governance Promotion
```

No production component is silently changed by the learning chain.

## 4. User action chain

```text
Active Tradable Signal
→ User selects Take Trade
→ Position detail form
→ Account and Risk revalidation
→ Trade record creation
→ Manual or approved read-only fill import
→ PnL and journal
```

Recording a Trade does not route an order.

## 5. Dependency classes

```text
HARD_REQUIRED
SOFT_REQUIRED
OPTIONAL
FALLBACK
SHADOW
RESEARCH_ONLY
```

## 6. Dependency failure behavior

- hard-required unavailable → block,
- soft-required unavailable → policy-defined review/degrade,
- optional unavailable → warning where material,
- fallback selected → visible degraded mode,
- shadow unavailable → no production impact,
- research-only unavailable → no production impact.
