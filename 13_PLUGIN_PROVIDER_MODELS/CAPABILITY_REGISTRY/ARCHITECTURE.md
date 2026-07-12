# Capability Registry

**Document ID:** `SIXEYES-CAPABILITY-REGISTRY-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Define every integration and AI capability independently from provider names.

## 2. Capability families

### Market data

```text
LIVE_FUTURES_TRADES
LIVE_FUTURES_QUOTES
LIVE_FUTURES_DEPTH
LIVE_FUTURES_ORDER_FLOW
LIVE_FUTURES_SESSION_STATUS
HISTORICAL_FUTURES_TICKS
HISTORICAL_FUTURES_QUOTES
HISTORICAL_FUTURES_DEPTH
HISTORICAL_FUTURES_BARS
CONTRACT_METADATA
EXCHANGE_CALENDAR
```

### Options

```text
OPTIONS_CHAIN
OPTIONS_TRADES
OPTIONS_QUOTES
OPTIONS_OPEN_INTEREST
OPTIONS_IMPLIED_VOLATILITY
OPTIONS_GREEKS
OPTIONS_GEX
OPTIONS_DEX
OPTIONS_VANNA
OPTIONS_CHARM
OPTIONS_0DTE
OPTIONS_FLOW
OPTIONS_DEALER_LEVELS
```

### News

```text
NEWS_OFFICIAL
NEWS_GLOBAL
NEWS_GEOPOLITICAL
NEWS_ECONOMIC_CALENDAR
NEWS_EXCHANGE_NOTICES
NEWS_CYBER
NEWS_INFRASTRUCTURE
NEWS_COMMODITIES
```

### Broker/Account

```text
BROKER_ACCOUNT_READ
BROKER_BALANCE_READ
BROKER_POSITION_READ
BROKER_ORDER_READ
BROKER_FILL_READ
BROKER_MARGIN_READ
```

Order routing remains constitutionally disabled.

### AI

```text
AI_STRUCTURED_EXTRACTION
AI_SUMMARIZATION
AI_CLASSIFICATION
AI_RECOMMENDATION
AI_RULE_RESEARCH
AI_EXPLANATION
AI_EMBEDDING
AI_RERANKING
```

## 3. Capability record

```text
capability_id
name
family
description
criticality
required_for_domains
input_contract
output_contract
freshness_policy
latency_class
storage_requirements
licensing_requirements
privacy_class
degraded_mode_policy
fallback_allowed
verification_tests
schema_version
```

## 4. Criticality

```text
OPTIONAL
ADVISORY
REQUIRED
CRITICAL
```

## 5. Compatibility

A route must satisfy:

- schema compatibility,
- market/instrument coverage,
- session coverage,
- freshness,
- latency,
- rights,
- entitlement,
- security,
- quality,
- cost policy.

## 6. Unknown capability

Unknown provider claims do not become registered capabilities.

They remain `UNVERIFIED_CLAIM`.
