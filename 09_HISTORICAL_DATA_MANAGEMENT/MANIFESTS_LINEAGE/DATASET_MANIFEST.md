# Dataset Manifest

**Document ID:** `SIXEYES-HIST-MANIFEST-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
A dataset manifest seals:

- dataset identity,
- layer,
- source class,
- coverage,
- partition list,
- partition checksums,
- aggregate checksum,
- schemas,
- adapters,
- compilers,
- formulas,
- calendars,
- roll policies,
- rights,
- quality,
- lineage,
- readiness,
- creation time.

## Aggregate checksum

Canonical candidate method:

```text
dataset_checksum =
    SHA256(
        canonical_json(
            ordered partition identities and checksums
            + manifest metadata affecting semantics
        )
    )
```

Storage paths that do not affect semantics are excluded or separately recorded.

## Immutability

A sealed manifest is immutable.

Changes create a new manifest and dataset version.
