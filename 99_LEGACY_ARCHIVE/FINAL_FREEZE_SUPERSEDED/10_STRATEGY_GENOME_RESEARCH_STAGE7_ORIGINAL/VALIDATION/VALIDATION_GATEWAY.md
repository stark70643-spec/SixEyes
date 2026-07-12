# Strategy Validation Gateway

**Document ID:** `SIXEYES-VALIDATION-GATEWAY-001-LEGACY-DA10F4FA`
**Version:** `1.0.0-candidate.1`  
**Status:** `ARCHIVED — SUPERSEDED BY FROZEN RC1`

## Validation stages

```text
V0 Schema and semantic validity
V1 Data and reproducibility
V2 In-sample sanity
V3 Out-of-sample
V4 Walk-forward
V5 Cost and slippage stress
V6 Regime and session stress
V7 Parameter stability
V8 Monte Carlo survivability
V9 Independent replay
V10 Governance and user approval
```

## Result

```text
PASS
PASS_WITH_WARNINGS
FAIL
QUARANTINED
REVIEW_REQUIRED
```

## Promotion requirement

A Strategy Vault promotion requires:

- required gates passed,
- no unresolved critical issue,
- full lineage,
- reproducibility manifest,
- current Account compatibility,
- current News/options policy compatibility,
- explicit user approval.

## Independent replay

Independent replay must use:

- frozen dataset IDs,
- frozen versions,
- fresh execution process,
- no cached Campaign result,
- no future leakage.

## Validation expiry

Validation evidence has an age.

Material changes in:

- formula,
- feature,
- provider methodology,
- market structure,
- data source,
- Account rules,
- strategy parameters,

may require revalidation.
