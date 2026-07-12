# SixEyes Strategy, Campaign, Genome, and Vault Architecture

**Document ID:** `SIXEYES-STRAT-ARCH-001-LEGACY-8F6366FD`
**Version:** `1.0.0-candidate.1`  
**Status:** `ARCHIVED — SUPERSEDED BY FROZEN RC1`
**Owner:** `Strategy, Genome, and Research`  
**Primary markets:** `NQ`, `GC`

---

## 1. Purpose

This subsystem creates, tests, evolves, validates, stores, compares, retires, and visualizes research strategies for NQ and GC.

It produces strategy evidence and Signal candidates.

It never creates a Trade.

---

## 2. Canonical chain

```text
Research hypothesis
→ Strategy Specification
→ Campaign
→ Generation
→ Genome population
→ Backtest / replay / stress tests
→ Fitness and survivability
→ Validation
→ Strategy Vault
→ Production-eligible strategy
→ Signal candidate
```

Production eligibility does not mean automatic Signal activation.

Signal QA, Account, Risk, News, MIP, Options, and God Engine checks still apply.

---

## 3. Permanent distinctions

```text
Strategy ≠ Genome
Genome ≠ Generation
Generation ≠ Campaign
Campaign ≠ Production deployment
Backtest success ≠ Survivability
Vaulted strategy ≠ Active strategy
Active strategy ≠ Fired Signal
Fired Signal ≠ Trade
```

---

## 4. Research-only evolution

Mutation, crossover, random search, genetic search, Bayesian search, and AI-assisted hypothesis generation run only inside isolated research Campaigns.

Research evolution cannot modify production behavior directly.

---

## 5. Promotion chain

```text
Research candidate
→ Reproducible test evidence
→ Validation
→ Robustness
→ Survivability
→ Independent replay
→ Governance review
→ User approval
→ Versioned Strategy Vault promotion
→ Monitored production eligibility
```

---

## 6. Supported strategy families

Candidate families include:

- trend continuation,
- breakout,
- failed breakout,
- mean reversion,
- range rotation,
- VWAP reclaim/rejection,
- liquidity sweep/reclaim,
- order-flow imbalance,
- volatility expansion,
- volatility compression release,
- opening range,
- session transition,
- options/dealer level interaction,
- news-aware avoidance or post-event stabilization,
- multi-factor composites.

Every family must define its assumptions and failure modes.

---

## 7. Market scope

The active research scope is:

```text
NQ
GC
```

Cross-market research may compare NQ and GC but must preserve instrument-specific economics, calendars, data quality, and provider coverage.

---

## 8. No hidden logic

A strategy must expose:

- required inputs,
- features and versions,
- formulas and versions,
- entry conditions,
- stop logic,
- target logic,
- expiry logic,
- invalidation,
- session rules,
- News policy,
- options requirements,
- Account compatibility,
- degraded-mode policy,
- parameter ranges,
- known failure modes.

---

## 9. AI boundary

AI may propose hypotheses, summarize failures, generate experiment plans, and explain results.

AI may not:

- promote a strategy,
- alter production parameters silently,
- bypass validation,
- choose a Trade,
- fabricate backtest results,
- change Account or Risk rules.
