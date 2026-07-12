# News Source Registry

**Document ID:** `SIXEYES-NEWS-SOURCE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

The Source Registry defines approved News sources, capabilities, authority, health, licensing, and provenance behavior.

## 2. Source record

```text
source_id
name
source_class
operator
capabilities
regions
languages
delivery_modes
original_source_behavior
correction_behavior
publication_time_support
update_time_support
source_priority
base_confidence
licensing_status
storage_rights
redistribution_rights
attribution_requirements
credential_requirement
health_policy
rate_limit_policy
retention_policy
effective_from
effective_to
verification_status
source_references
```

## 3. Delivery modes

```text
API
WEBHOOK
RSS
ATOM
WEBSOCKET
FILE
EMAIL
SCRAPE_APPROVED
PLUGIN_ADAPTER
MANUAL
```

Scraping is allowed only when legal, technically approved, and compliant with source terms.

## 4. Authority tiers

Candidate tiers:

```text
TIER_1_PRIMARY_OFFICIAL
TIER_2_HIGH_AUTHORITY
TIER_3_REPUTABLE_SECONDARY
TIER_4_AGGREGATOR
TIER_5_UNVERIFIED
```

Authority is not identical to speed.

An aggregator may detect an event first but still require original-source confirmation.

## 5. Source health

```text
HEALTHY
WARNING
DEGRADED
STALE
RATE_LIMITED
AUTHENTICATION_FAILED
LICENSE_RESTRICTED
FAILED
DISABLED
UNKNOWN
```

Health is capability-specific.

## 6. Licensing and retention

The Registry explicitly records whether SixEyes may:

- ingest,
- store raw content,
- store metadata only,
- store excerpts,
- derive analytics,
- replay historically,
- redistribute in exports.

Unknown rights default to restrictive handling.

## 7. Corrections

A source declares how it communicates:

- correction,
- retraction,
- update,
- replacement,
- deletion.

SixEyes preserves original and corrected lineage.

## 8. Original-source behavior

Aggregators and OSINT platforms should return original source references where available.

The absence of an original source reduces verification confidence.

## 9. Critical-source policy

A critical Signal block may rely on:

- one verified primary official source, or
- multiple independent high-authority sources, or
- an approved emergency heuristic with `UNKNOWN` or `CRITICAL` uncertainty state.

The exact policy is versioned.
