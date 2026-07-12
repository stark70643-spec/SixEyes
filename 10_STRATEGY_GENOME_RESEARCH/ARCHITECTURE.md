# SixEyes Strategy, Genome, Campaign, and Research Architecture

**Document ID:** `SIXEYES-RESEARCH-ARCH-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
**Owner:** `Research, Strategy, and Genome`

---

## 1. Purpose

This domain governs the full lifecycle of Strategies and Genomes:

- idea formation,
- Strategy Specification,
- Genome encoding,
- Campaign orchestration,
- Generation production,
- backtesting,
- walk-forward validation,
- stress testing,
- survivability analysis,
- promotion,
- production observation,
- alpha-decay monitoring,
- quarantine,
- retirement,
- Failure Memory,
- reproducibility,
- visualization through the Genome Deck.

---

## 2. Canonical structure

```text
RESEARCH, STRATEGY, AND GENOME
├── Strategy Registry
├── Genome System
├── Campaign Orchestration
├── Generation Lifecycle
├── Backtest and Validation
├── Promotion Governance
├── Alpha Decay and Survivability
├── Retirement and Quarantine
├── Failure Memory
└── Genome Deck
```

---

## 3. Permanent distinctions

```text
Strategy ≠ Genome
Genome ≠ Generation
Generation ≠ Campaign
Backtest result ≠ validation result
Validation result ≠ production approval
Research winner ≠ production-ready Strategy
High return ≠ robust edge
Correlation ≠ independence
Alpha decay ≠ temporary drawdown
Retired ≠ deleted
Failure Memory ≠ blacklist
Visualization node ≠ executable Strategy
```

---

## 4. Identity model

### Strategy ID

Persistent conceptual identity.

Example:

```text
STRAT-NQ-MOMENTUM-0001
```

### Genome ID

Immutable parameterized implementation identity.

Required format:

```text
# + alphanumeric string
minimum 3 characters after #
```

Examples:

```text
#A7X
#NQ01B
#GCMOM23
```

### Campaign ID

Sequential:

```text
#CAMP-01
#CAMP-02
...
```

### Generation ID

Sequential within Campaign:

```text
GEN-01
GEN-02
...
```

### Research Run ID

Unique executable run identity.

---

## 5. Lifecycle hierarchy

```text
Research Thesis
→ Strategy Specification
→ Genome Encoding
→ Campaign
→ Generation
→ Backtest Runs
→ Validation
→ Survivability Review
→ Promotion Candidate
→ Governance Approval
→ Shadow
→ Limited Production
→ Active
→ Monitored
→ Decayed / Quarantined / Retired
```

---

## 6. Production boundary

This domain may propose and validate Strategies.

It may not:

- activate a Strategy without Governance approval,
- bypass Account/Risk/News/God gates,
- alter live Strategy parameters silently,
- use future data,
- route orders,
- convert a research result directly into a Trade.

---

## 7. Reproducibility

Every result references:

- exact Strategy Specification,
- Genome,
- Campaign,
- Generation,
- historical dataset manifests,
- replay/backtest bundle,
- code version,
- formula versions,
- feature versions,
- seed,
- environment,
- cost/slippage assumptions,
- Account constraints,
- validation methodology,
- output checksums.

---

## 8. Research integrity

Required protections:

- no future leakage,
- no hidden survivorship bias,
- no unreported parameter search,
- no silent removal of failed Genomes,
- no post-hoc metric substitution,
- no cherry-picking only best periods,
- no contamination between train/validation/test,
- no production promotion from in-sample performance alone.

---

## 9. Active Strategy scale

The Genome Deck is designed to display up to 1,000 active Strategies as a galaxy-like swarm of bubbles.

The visualization is a view over the Strategy and Genome registries.

It is not the source of truth.
