# MIP Evidence, Quality, Health, and Conflict Propagation

**Document ID:** `SIXEYES-MIP-EVIDENCE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Every MIP layer must preserve the trust state of its inputs.

A downstream layer may reduce confidence or reject an artifact. It may not silently improve poor source quality.

---

## 2. Evidence envelope

```text
evidence_id
evidence_type
evidence_class
source_component
source_artifact_id
instrument
contract_id
event_time
effective_from
effective_to
created_at
fresh_until
value_reference
confidence
quality_state
provider_health_state
freshness_state
verification_state
warnings
conflicts
negative_evidence
missing_capabilities
formula_versions
model_versions
source_lineage
```

---

## 3. Evidence classes

```text
MEASURED
DERIVED
HEURISTIC
PROVIDER_DERIVED
MODEL_OUTPUT
HUMAN_CONFIRMED
COMPOSITE
```

---

## 4. Quality states

```text
PASS
PASS_WITH_WARNINGS
FAIL
UNKNOWN
```

A `FAIL` input cannot contribute to a certified artifact.

An `UNKNOWN` input may contribute only when the consuming contract explicitly permits it and marks degraded state.

---

## 5. Provider-health states

```text
HEALTHY
WARNING
DEGRADED
STALE
CRITICAL
FAILED
DISABLED
UNKNOWN
```

A component may be healthy overall but degraded for a required capability.

Capability-specific health is authoritative.

---

## 6. Freshness states

```text
LIVE
FRESH
AGING
STALE
EXPIRED
UNKNOWN
```

Each evidence type defines its own maximum age.

---

## 7. Confidence propagation

The default deterministic upper-bound rule is:

```text
output_confidence
≤ minimum(required_input_confidences)
```

A composite may apply calibrated weighting, but it cannot exceed the strongest justified bound without an explicit calibration model and evidence.

---

## 8. Quality propagation

A default conservative policy:

```text
if any critical input quality = FAIL:
    output = REJECTED

elif any required input freshness = STALE or EXPIRED:
    output = STALE or DEGRADED

elif any required provider health = CRITICAL or FAILED:
    output = DEGRADED or REJECTED

elif warnings exist:
    output = CERTIFIED_WITH_WARNINGS

else:
    output = CERTIFIED
```

---

## 9. News propagation

News Intelligence contributes:

- News Risk level,
- relevant event,
- risk window,
- source confidence,
- breaking-news state,
- freshness,
- market relevance,
- action recommendation.

News does not determine direction automatically.

---

## 10. Options propagation

Options and dealer evidence includes:

- provider/source class,
- raw versus provider-derived classification,
- methodology version,
- options freshness,
- contract/expiry coverage,
- GEX/DEX/Vanna/Charm/IV confidence,
- unavailable/degraded state.

Missing options data is not automatically fatal unless the strategy or Signal contract requires it.

---

## 11. Negative evidence

Negative evidence is mandatory in:

- Market Context,
- Institutional Intelligence,
- Signal QA,
- God Engine decision.

Negative evidence may include:

- opposing structure,
- weak volume,
- provider disagreement,
- stale options,
- conflicting news,
- session mismatch,
- resistance near target,
- poor historical similarity,
- known failure pattern,
- data-quality warning.

---

## 12. Conflict handling

Conflicts remain explicit.

Allowed conflict outcomes:

```text
RESOLVED_BY_AUTHORITY
RESOLVED_BY_FRESHNESS
RESOLVED_BY_QUALITY
RESOLVED_BY_CALIBRATION
UNRESOLVED
REQUIRES_REVIEW
```

Unresolved critical conflict blocks certification.
