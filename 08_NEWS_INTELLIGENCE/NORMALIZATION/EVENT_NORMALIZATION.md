# News Event Normalization

**Document ID:** `SIXEYES-NEWS-NORMALIZE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Convert heterogeneous source items into canonical News events without losing provenance or uncertainty.

## 2. Normalized event

```text
news_event_id
event_type
event_category
event_status
headline
summary
scheduled
scheduled_time
event_start_time
event_end_time
first_seen_time
last_updated_time
countries
regions
locations
organizations
people
assets
commodities
currencies
topics
severity
source_item_ids
primary_source_item_ids
correction_of_event_id
retraction_state
verification_state
event_confidence
normalization_version
```

## 3. Event status

```text
SCHEDULED
UPCOMING
RELEASED
DEVELOPING
CONFIRMED
CORRECTED
RETRACTED
RESOLVED
HISTORICAL
UNKNOWN
```

## 4. Fact and interpretation

The normalized event separates:

```text
facts
claims
estimates
interpretations
model_summaries
```

A claim is not promoted to fact solely because multiple aggregators copied it.

## 5. Entity extraction

Entity extraction may use deterministic mappings, NLP, or AI.

Every derived entity stores:

- method,
- model/version,
- confidence,
- source text reference.

## 6. Time normalization

Times preserve:

- original timezone,
- normalized UTC,
- precision,
- uncertainty,
- source.

Approximate time remains approximate.

## 7. Geography

Store country, region, coordinates, and geographic uncertainty separately.

## 8. Revisions

A corrected event creates a new event version or correction relationship.

The first-seen historical record remains available.

## 9. Missing values

Unknown fields remain null or UNKNOWN.

They do not receive invented defaults.
