# Retention, Archival, and Legal Deletion

**Document ID:** `SIXEYES-HIST-RETENTION-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Retention inputs

- source rights,
- exchange terms,
- provider agreement,
- dataset family,
- layer,
- user privacy,
- research value,
- storage cost,
- legal obligations,
- recovery requirements.

## Retention actions

```text
KEEP_HOT
KEEP_WARM
KEEP_COLD
ARCHIVE
DELETE_RAW_KEEP_DERIVED
DELETE_BY_POLICY
DELETE_BY_RIGHTS
LEGAL_HOLD
REVIEW_REQUIRED
```

## Legal deletion

When deletion is required:

- affected artifacts are identified,
- lineage impact is calculated,
- dependent datasets are marked,
- deletion is approved where required,
- permitted tombstone metadata is retained,
- manifests and checksums are updated,
- audit is preserved.

## Archival

Archived data remains cataloged with:

- retrieval time class,
- storage location,
- integrity state,
- rights,
- last verification.

## No accidental deletion

Compaction, superseding, and archival do not imply deletion.
