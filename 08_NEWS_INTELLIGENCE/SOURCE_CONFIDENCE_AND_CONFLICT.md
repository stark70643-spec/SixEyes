# News Source Confidence, Verification, and Conflict

**Document ID:** `SIXEYES-NEWS-CONFIDENCE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Confidence dimensions

- source authority,
- original-source availability,
- historical reliability,
- independent confirmation,
- timestamp quality,
- correction history,
- content integrity,
- source health,
- event consistency,
- language/translation quality.

## Verification states

```text
UNVERIFIED
SINGLE_SOURCE
MULTI_SOURCE
PRIMARY_SOURCE_CONFIRMED
OFFICIAL_CONFIRMED
CONFLICTED
CORRECTED
RETRACTED
UNKNOWN
```

## Independence

Source independence requires lineage analysis.

Syndicated copies do not count as independent.

## Confidence output

```text
source_confidence
event_confidence
cluster_confidence
relevance_confidence
risk_confidence
```

These remain separate.

## Conflict families

- event occurred versus did not occur,
- time conflict,
- location conflict,
- severity conflict,
- casualty/quantity conflict,
- market relevance conflict,
- correction/retraction conflict.

## Resolution

```text
RESOLVED_BY_PRIMARY_SOURCE
RESOLVED_BY_OFFICIAL_SOURCE
RESOLVED_BY_CORRECTION
RESOLVED_BY_TIME
UNRESOLVED
REVIEW_REQUIRED
```

## Conservative policy

Unresolved critical conflict may:

- raise risk to UNKNOWN,
- block new entry,
- prevent directional claims,
- require human review.

## AI boundary

AI may summarize disagreement.

It cannot silently choose one source as truth without the versioned authority policy.
