# Provider Registry Architecture

**Document ID:** `SIXEYES-PROVIDER-REGISTRY-001-LEGACY-7E521B5A`
**Version:** `1.0.0-candidate.1`  
**Status:** `ARCHIVED — SUPERSEDED BY FROZEN RC1`

## Purpose

The Provider Registry is the canonical inventory of external and internal data/service providers.

It stores metadata and verified capability status, not credentials.

## Provider types

```text
LIVE_MARKET_DATA
HISTORICAL_DATA
OPTIONS_ANALYTICS
NEWS
ECONOMIC_CALENDAR
BROKER
OBJECT_STORAGE
NOTIFICATION
INTERNAL
```

## Provider fields

```text
provider_id
name
provider_type
status
official_website_reference
adapter_id
supported_markets
supported_capabilities
pricing_status
license_review_status
health_status
primary_or_fallback_role
last_verified_at
verification_source
notes
```

## Status

```text
NOT_CONFIGURED
CONFIGURED
ACTIVE
DEGRADED
STALE
AUTHENTICATION_FAILED
ENTITLEMENT_MISSING
DISABLED
FAILED
UNVERIFIED
```

## Hard rules

- Credentials are referenced by ID only.
- Capability claims require verification.
- Pricing may be UNKNOWN or QUOTE_REQUIRED.
- License restrictions override convenience.
- Provider name alone never proves API rights.
- Domain engines request capabilities, not provider names.
