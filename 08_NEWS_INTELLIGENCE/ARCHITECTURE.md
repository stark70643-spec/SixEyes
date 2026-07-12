# SixEyes News Intelligence Engine Architecture

**Document ID:** `SIXEYES-NEWS-ARCH-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
**Owner:** `News Intelligence`  
**Primary markets:** `NQ`, `GC`

---

## 1. Purpose

The News Intelligence Engine ingests, normalizes, deduplicates, verifies, clusters, scores, and distributes scheduled and breaking-news evidence relevant to NQ and GC.

It supports:

- official economic releases,
- central-bank communications,
- exchange notices,
- government and regulator feeds,
- geopolitical and infrastructure events,
- cyber and operational incidents,
- commodity and energy events,
- approved news aggregators,
- World Monitor as one optional plugin,
- event-driven Signal risk decisions,
- historical capture and replay.

It does not determine Trade direction by itself.

It does not place or modify Trades.

---

## 2. Canonical pipeline

```text
Source Registry
→ Source adapter
→ Raw News Item
→ provenance and timestamp validation
→ normalization
→ entity and topic extraction
→ duplicate detection
→ event clustering
→ source-confidence evaluation
→ NQ/GC relevance
→ scheduled/breaking classification
→ News Risk Assessment
→ MIP / Signal / Trade warning payload
→ historical archive and replay
```

---

## 3. Permanent distinctions

```text
Source item ≠ News event
News event ≠ Event cluster
Headline ≠ Verified fact
Publication time ≠ First-seen time
Scheduled event ≠ Breaking event
Market relevance ≠ Directional prediction
News Risk ≠ Trade instruction
Aggregator ≠ Original source
Correction ≠ New unrelated event
Unknown risk ≠ No risk
```

---

## 4. Source classes

```text
OFFICIAL_EXCHANGE
OFFICIAL_CENTRAL_BANK
OFFICIAL_GOVERNMENT
OFFICIAL_REGULATOR
OFFICIAL_ECONOMIC_CALENDAR
OFFICIAL_COMPANY
NEWSWIRE
PUBLISHER
AGGREGATOR
OSINT_PLATFORM
RSS_FEED
SOCIAL_PLATFORM
USER_DEFINED
INTERNAL_DERIVED
```

The class affects authority and verification requirements.

---

## 5. Event families

```text
MONETARY_POLICY
MACROECONOMIC_RELEASE
LABOR
INFLATION
GROWTH
FISCAL_POLICY
TREASURY_AND_RATES
REGULATION
EXCHANGE_NOTICE
MARKET_STRUCTURE
GEOPOLITICAL
MILITARY_CONFLICT
ENERGY
COMMODITIES
SUPPLY_CHAIN
CYBER
INFRASTRUCTURE
NATURAL_DISASTER
PUBLIC_HEALTH
CORPORATE_SYSTEMIC
TECHNOLOGY
OTHER
UNKNOWN
```

---

## 6. News Risk levels

```text
NONE
LOW
MODERATE
HIGH
CRITICAL
UNKNOWN
```

`UNKNOWN` is not equivalent to `NONE`.

---

## 7. Recommended actions

```text
NORMAL
MONITOR
CAUTION_NEW_ENTRY
REDUCE_NEW_ENTRY_RISK
BLOCK_NEW_ENTRY
EXPIRE_PENDING_SIGNAL
REVIEW_REQUIRED
TRADE_WARNING_ONLY
```

For an existing confirmed Trade, News Intelligence may warn but cannot automatically close or alter it.

---

## 8. Required evidence

Every News Risk Assessment stores:

- source records,
- original-source references where known,
- publication time,
- first-seen time,
- last-updated time,
- scheduled event time where applicable,
- event category,
- affected entities and regions,
- NQ relevance,
- GC relevance,
- expected volatility class,
- source confidence,
- event confidence,
- conflict state,
- freshness,
- risk window,
- recommended action,
- methodology version,
- warnings.

---

## 9. Source independence

Domain consumers request capabilities:

```text
SCHEDULED_ECONOMIC_EVENTS
BREAKING_GLOBAL_NEWS
GEOPOLITICAL_EVENTS
EXCHANGE_NOTICES
CENTRAL_BANK_COMMUNICATIONS
CYBER_AND_INFRASTRUCTURE_EVENTS
COMMODITY_EVENTS
```

They do not depend directly on World Monitor or any other provider name.

---

## 10. Authority

News Intelligence may:

- block a new Signal entry under approved policy,
- expire a pending Signal when a prohibited risk window starts,
- warn an active Trade,
- reduce confidence,
- mark risk unknown,
- request review.

It may not:

- create a Trade,
- modify an Account rule,
- override deterministic Risk,
- silently suppress conflicting sources,
- present AI summaries as original facts.
