# News Deduplication and Event Clustering

**Document ID:** `SIXEYES-NEWS-DEDUP-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Distinctions

```text
Source duplicate
Syndicated copy
Event duplicate
Related development
Correction
Retraction
Independent confirmation
```

These must not be collapsed into one undifferentiated duplicate state.

## 2. Deterministic source duplicate

Possible exact keys:

- source-native ID and version,
- canonical URL and content hash,
- source ID and publication time and title hash.

## 3. Event similarity

Candidate features:

- normalized title tokens,
- named entities,
- geography,
- event category,
- scheduled event ID,
- time distance,
- original source,
- semantic embedding,
- quoted numbers,
- correction language.

## 4. Cluster decision

```text
SAME_EVENT
RELATED_EVENT
INDEPENDENT_CONFIRMATION
CORRECTION
RETRACTION
DISTINCT_EVENT
REVIEW_REQUIRED
```

## 5. Conservative merging

Critical events use conservative merge thresholds.

A false merge can hide independent confirmation or contradictory details.

## 6. Cluster identity

An event cluster stores:

```text
news_cluster_id
member_event_ids
primary_event_id
independent_source_count
original_source_count
authority_distribution
first_seen_time
latest_update_time
conflicts
corrections
retractions
cluster_confidence
deduplication_version
```

## 7. Source-count integrity

Ten aggregator copies of one original story do not equal ten independent confirmations.

Independence is derived from source lineage.

## 8. Cluster splitting

A cluster may split when later evidence proves it contained distinct events.

Prior cluster versions remain historical.

## 9. AI boundary

AI may suggest similarity.

A deterministic policy decides production clustering, or marks review required.
