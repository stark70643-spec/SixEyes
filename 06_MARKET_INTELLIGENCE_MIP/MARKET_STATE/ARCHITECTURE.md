# Market State Engine Architecture

**Document ID:** `SIXEYES-MIP-STATE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Market State describes the current measurable and derived condition of NQ or GC at a defined time and contract.

It answers:

```text
What is the market doing now?
```

It does not answer whether the user should take a Trade.

---

## 2. State families

### Price structure

- trend direction,
- swing structure,
- range position,
- distance from key references,
- gap state,
- breakout/reclaim state.

### Volatility

- realized volatility,
- ATR state,
- compression/expansion,
- volatility percentile,
- shock state.

### Volume and participation

- volume state,
- relative volume,
- trade count,
- participation concentration,
- session participation.

### Order flow

- trade delta,
- cumulative delta,
- top-of-book imbalance,
- absorption,
- initiative versus responsive activity,
- unknown-side share.

### Liquidity

- spread,
- depth,
- liquidity concentration,
- sweep/replenishment,
- thin-book state,
- liquidity voids.

### Session

- exchange session,
- research sub-session,
- time since session open,
- settlement proximity,
- maintenance proximity.

### Options and dealer

- GEX/DEX state,
- IV state,
- dealer-level proximity,
- options freshness,
- degraded/unavailable state.

### News and macro

- active News Risk,
- scheduled-event proximity,
- breaking-news state,
- macro regime reference.

### Data trust

- source quality,
- provider health,
- freshness,
- sequence continuity,
- missing capabilities.

---

## 3. State object

```text
market_state_id
instrument
contract_id
event_time
created_at
state_version
certification_state
overall_confidence
price_state
volatility_state
volume_state
order_flow_state
liquidity_state
session_state
options_state
news_state
data_trust_state
supporting_evidence
negative_evidence
conflicts
warnings
fresh_until
```

---

## 4. State transitions

A state is a snapshot, but material changes produce transition records.

Examples:

```text
VOLATILITY_COMPRESSION → VOLATILITY_EXPANSION
BALANCED → TRENDING_UP
LIQUID → THIN
NEWS_LOW → NEWS_CRITICAL
OPTIONS_HEALTHY → OPTIONS_STALE
```

Transition thresholds are versioned formulas or policies.

---

## 5. Certification

Market State cannot be certified when:

- contract identity is unresolved,
- Instrument Registry is unverified,
- critical event quality failed,
- required calendar is unknown,
- required capability is failed,
- state calculation version is missing.

A state may be `CERTIFIED_WITH_WARNINGS` when optional inputs are missing or degraded.

---

## 6. Account separation

Account and Trade state are not part of Market State.

The market remains the same market even when different Accounts permit different actions.
