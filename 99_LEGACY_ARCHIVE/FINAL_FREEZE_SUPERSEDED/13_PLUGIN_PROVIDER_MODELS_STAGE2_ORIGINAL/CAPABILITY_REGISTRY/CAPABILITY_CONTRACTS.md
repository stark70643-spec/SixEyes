# Capability Registry Contracts

**Document ID:** `SIXEYES-CAPABILITY-001-LEGACY-E6749BD8`
**Version:** `1.0.0-candidate.1`  
**Status:** `ARCHIVED — SUPERSEDED BY FROZEN RC1`

## Capability record

```text
capability_id
provider_or_model_id
capability_type
markets
instruments
data_types
availability
plan_requirement
entitlement_requirement
api_requirement
historical_depth
latency_class
storage_rights
export_rights
research_rights
retention_rights
verification_status
verification_source
verified_at
```

## Availability states

```text
AVAILABLE
NOT_AVAILABLE
PLAN_DEPENDENT
ENTITLEMENT_REQUIRED
API_REQUIRED
UNVERIFIED
DEGRADED
DISABLED
```

## Verification states

```text
VERIFIED
PROVIDER_DOCUMENTED
INVOICE_BASED
USER_CONFIRMED
ESTIMATED
QUOTE_REQUIRED
UNKNOWN
OUTDATED
```

## Required capability families

### Market data

- live futures
- trades
- quotes
- ticks
- DOM
- time-and-sales
- historical bars
- historical ticks
- replay

### Options

- options chain
- Greeks
- GEX
- DEX
- Vanna
- Charm
- IV surface
- dealer levels

### News

- global news
- official releases
- economic calendar
- geopolitical alerts
- infrastructure/cyber alerts

### AI

- reasoning
- coding
- embedding
- summarization
- structured output
- vision
- local execution
