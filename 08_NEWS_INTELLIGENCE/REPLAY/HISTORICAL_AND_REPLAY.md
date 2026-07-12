# News Historical Capture and Replay

**Document ID:** `SIXEYES-NEWS-REPLAY-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Historical source classes

```text
RAW_PROVIDER_NEWS
NORMALIZED_NEWS_EVENTS
NEWS_EVENT_CLUSTERS
MARKET_RELEVANCE
NEWS_RISK_ASSESSMENTS
SIGNAL_NEWS_PAYLOADS
SOURCE_HEALTH
CORRECTIONS_AND_RETRACTIONS
```

These remain separate.

## Required historical timestamps

- source publication time,
- source update time,
- provider first seen,
- SixEyes received,
- normalized,
- clustered,
- risk assessment created,
- Signal decision effective.

## No future leakage

Replay cannot expose:

- later correction before it occurred,
- official confirmation before publication,
- source item before first seen,
- revised economic value at initial release time,
- current source confidence at historical time,
- current AI summary as historical fact.

## Replay bundle

```text
source_registry_version
adapter_versions
raw_item_dataset_ids
normalization_version
deduplication_version
entity_model_versions
relevance_methodology
risk_methodology
calendar_version
source-health fixtures
correction timeline
checksums
```

## Publication versus ingestion latency

Historical analysis may measure detection latency:

```text
sixeyes_received_time − source_publication_time
```

This does not change what was available at decision time.

## Rights

Replay availability depends on historical storage rights.

When raw content cannot be stored, the bundle uses permitted metadata, hashes, and references.

## Determinism

Deterministic fixtures are required for:

- AI summaries,
- entity extraction models,
- semantic embeddings,
- translations.

## Retractions

A retracted event remains replayable at the time it was believed, together with later retraction.
