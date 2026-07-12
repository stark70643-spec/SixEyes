# Evidence Trust Model

**Document ID:** `SIXEYES-GOD-TRUST-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Evaluate whether an evidence artifact is sufficiently trustworthy for its intended production use.

## 2. Evidence source classes

```text
RAW_PRIMARY
RAW_SECONDARY
OFFICIAL_SOURCE
PROVIDER_DERIVED
SIXEYES_DETERMINISTIC
SIXEYES_HEURISTIC
MODEL_OUTPUT
HUMAN_CONFIRMED
IMPORTED
UNAVAILABLE
REJECTED
```

## 3. Trust dimensions

```text
source_quality
freshness
integrity
methodology_quality
provenance_completeness
reproducibility
licensing_validity
security_validity
```

Penalties:

```text
conflict_penalty
drift_penalty
health_penalty
```

## 4. Candidate conservative formula

```text
base_trust =
    minimum(
        source_quality,
        freshness,
        integrity,
        methodology_quality,
        provenance_completeness,
        reproducibility,
        licensing_validity,
        security_validity
    )

trust_score =
    max(
        0,
        base_trust
        − conflict_penalty
        − drift_penalty
        − health_penalty
    )
```

All inputs are normalized to `[0, 1]`.

The production methodology is versioned.

## 5. Trust levels

```text
VERIFIED       0.90–1.00
HIGH           0.80–0.899...
MODERATE       0.65–0.799...
LOW            0.40–0.649...
UNTRUSTED      0.00–0.399...
UNAVAILABLE    no valid evidence
REJECTED       evidence invalid
```

## 6. Required and critical evidence

Each artifact declares:

```text
required
critical
minimum_trust
allowed_degraded_states
```

Rules:

- missing required evidence blocks or requires review,
- missing critical evidence blocks,
- rejected critical evidence blocks,
- optional low-trust evidence cannot lower a decision unless policy says it is adverse evidence,
- optional high-trust evidence cannot compensate for failed critical evidence.

## 7. Provenance

Trust requires traceable lineage:

```text
source
adapter
normalizer
formula/model
input artifact IDs
timestamps
schema versions
checksums
```

## 8. Model output

Model output carries:

- provider/model,
- prompt and tool version,
- model confidence,
- grounding references,
- deterministic schema validation,
- safety state.

Model confidence does not replace evidence trust.

## 9. Human confirmation

Human confirmation improves verification only for fields the user is authorized to confirm.

It does not make a false or unlicensed source valid.

## 10. Trust expiry

Trust expires when:

- underlying evidence expires,
- source health changes materially,
- methodology is revoked,
- correction/retraction occurs,
- drift crosses threshold,
- licensing or security state changes.
