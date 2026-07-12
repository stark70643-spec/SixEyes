# Signal Quality Assurance Architecture

**Document ID:** `SIXEYES-SIGNAL-QA-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Signal QA validates the candidate's identity, evidence, price geometry, freshness, explainability, conflict state, and production readiness before activation gates run.

## 2. QA families

```text
IDENTITY
SCHEMA
INSTRUMENT
PRICE_GEOMETRY
REWARD_TO_RISK
EVIDENCE
NEGATIVE_EVIDENCE
FRESHNESS
QUALITY
PROVIDER_HEALTH
SESSION
NEWS
OPTIONS
ACCOUNT_REQUIREMENTS
EXPLAINABILITY
REPLAY_COMPATIBILITY
DUPLICATE_DETECTION
```

## 3. Required checks

### Identity

- unique candidate identity,
- valid Strategy and Genome references,
- actual contract resolved,
- no duplicate active Signal for the same configured setup key.

### Price geometry

For LONG:

```text
stop < entry
tp1 > entry
tp2 > tp1
```

For SHORT:

```text
stop > entry
tp1 < entry
tp2 < tp1
```

All levels must align to tick size.

### Reward-to-risk

- TP1 at least 1:1,
- TP2 approximately 1:2 within configured tick tolerance,
- structural target viability.

### Evidence

- required evidence present,
- lineage complete,
- no failed critical evidence,
- negative evidence explicitly present or explicit no-material-negative marker,
- conflict state visible.

### Freshness

- Market State fresh,
- Market Context fresh,
- News Risk fresh,
- Account decision fresh,
- Position Proposal fresh,
- options data fresh where required,
- provider health current.

### Explainability

Required text:

- why direction,
- why now,
- why entry,
- why stop,
- why targets,
- strongest supporting evidence,
- strongest opposing evidence,
- remaining risk.

## 4. QA result

```text
PASS
PASS_WITH_WARNINGS
FAIL
REVIEW_REQUIRED
```

A QA failure cannot be overridden by God Engine.

## 5. Score

A QA score may summarize check quality but does not replace hard gates.

Every failed check remains visible.

## 6. Duplicate policy

A duplicate key may include:

- Strategy and version,
- Genome,
- instrument and contract,
- direction,
- setup type,
- entry zone,
- activation window.

A configured duplicate policy may:

```text
SUPPRESS_NEW
REPLACE_STALE
ALLOW_PARALLEL
REQUIRE_REVIEW
```

It must never accidentally create duplicate Tradable Signals.
