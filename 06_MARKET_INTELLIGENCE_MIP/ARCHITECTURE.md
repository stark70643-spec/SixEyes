# SixEyes Market Intelligence Platform Architecture

**Document ID:** `SIXEYES-MIP-ARCH-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
**Owner:** `Market Intelligence Platform`  
**Primary markets:** `NQ`, `GC`

---

## 1. Purpose

The Market Intelligence Platform transforms validated market, options, news, historical, provider-health, and data-quality evidence into layered market understanding.

The MIP does not create a Trade.

The MIP does not bypass Account, Risk, News, or God Engine validation.

---

## 2. Canonical intelligence chain

```text
Canonical Market Events
→ Feature Values
→ Market State
→ Market Context
→ Market Memory
→ Failure Memory
→ MarketDNA
→ Market Knowledge Graph
→ Institutional Intelligence
→ Signal Candidate evidence
```

The chain is directional but not strictly linear. Some layers may query earlier certified layers through versioned interfaces.

---

## 3. Stage boundaries

### Market State

Describes what the market currently is.

### Market Context

Explains how the current State relates to time, session, structure, options, news, and recent history.

### Market Memory

Stores reusable historical patterns, outcomes, conditions, and similarity references.

### Failure Memory

Stores failed hypotheses, bad environments, false positives, degradations, and prior decision mistakes.

### MarketDNA

Produces versioned structural signatures for market-condition similarity and clustering.

### Market Knowledge Graph

Represents evidence-backed entities and relationships across time.

### Institutional Intelligence

Synthesizes certified evidence into an institutional-grade assessment.

---

## 4. Non-authority rule

No MIP layer may:

- mark a Signal as Trade taken,
- create or modify a Trade,
- override deterministic Risk or Account rules,
- ignore critical News Risk,
- hide data-quality warnings,
- convert AI output into factual market truth,
- silently change a formula or threshold.

---

## 5. Evidence requirements

Every MIP output must store:

- source inputs,
- formula/model versions,
- data-quality state,
- provider-health state,
- freshness,
- confidence,
- negative evidence,
- conflicts,
- missing capabilities,
- degraded-mode reason,
- created time,
- effective time,
- expiry or staleness rule.

---

## 6. Factual versus interpretive layers

```text
Measured evidence
Derived evidence
Heuristic evidence
Provider-derived analytics
Model output
Composite assessment
```

These categories remain visible.

A model or heuristic result must not be labeled as directly observed fact.

---

## 7. Certification

An intelligence artifact may be:

```text
DRAFT
VALIDATING
CERTIFIED
CERTIFIED_WITH_WARNINGS
DEGRADED
REJECTED
STALE
ARCHIVED
```

Only `CERTIFIED` or approved `CERTIFIED_WITH_WARNINGS` outputs may enter production Signal candidate generation.

---

## 8. Current theme and UI relationship

The MIP is backend/domain architecture.

Its visual presentation follows the current dark-purple and lime-green SixEyes terminal theme with large, bold, readable typography.

The MIP does not restore any legacy visual design.
