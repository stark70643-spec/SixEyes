# News Ingestion Pipeline

**Document ID:** `SIXEYES-NEWS-INGEST-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Raw item lifecycle

```text
RECEIVED
VALIDATING
ACCEPTED
QUARANTINED
DUPLICATE_SOURCE_ITEM
REJECTED
RETRACTED
ARCHIVED
```

## 2. Raw item identity

Preferred identity inputs:

- source ID,
- provider-native ID,
- canonical URL,
- publication time,
- content hash,
- update version.

A source replay must not create a second raw item for the same native version.

## 3. Required timestamps

```text
source_publication_time
source_update_time
provider_first_seen_time
sixeyes_received_time
sixeyes_normalized_time
```

Missing timestamps remain null with warnings.

## 4. Validation

- source approved and enabled,
- rights permit intended handling,
- payload size within limit,
- content type accepted,
- timestamp parseable,
- URL and redirect safe,
- no executable content,
- source item not previously processed,
- language recognized or declared unknown,
- integrity checksum captured.

## 5. Quarantine

Quarantine reasons:

```text
UNKNOWN_SOURCE
LICENSE_UNKNOWN
MALFORMED_PAYLOAD
UNSAFE_CONTENT
TIMESTAMP_INVALID
IDENTITY_CONFLICT
EXCESSIVE_SIZE
POSSIBLE_PROMPT_INJECTION
UNSUPPORTED_LANGUAGE
ADAPTER_SCHEMA_MISMATCH
```

Quarantined content cannot affect News Risk.

## 6. Backpressure

The ingestion system prioritizes:

1. official emergency notices,
2. scheduled high-impact releases,
3. breaking high-authority sources,
4. approved aggregators,
5. low-priority background feeds.

Backpressure never silently drops critical items.

## 7. Raw storage

Store only what rights allow.

Possible policies:

```text
FULL_RAW
METADATA_AND_HASH
SHORT_EXCERPT
REFERENCE_ONLY
NO_STORAGE
```

## 8. Correction and retraction

Updates create a new raw version linked to the prior version.

Retractions never delete historical evidence.

## 9. Idempotency

Every ingestion command has:

- source item key,
- adapter version,
- request ID,
- idempotency key,
- checksum.
