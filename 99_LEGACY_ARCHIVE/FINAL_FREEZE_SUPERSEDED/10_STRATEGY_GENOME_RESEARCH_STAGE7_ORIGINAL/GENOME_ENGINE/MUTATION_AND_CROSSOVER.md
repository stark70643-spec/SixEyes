# Mutation and Crossover Architecture

**Document ID:** `SIXEYES-GENOME-EVOLUTION-001-LEGACY-E6899374`
**Version:** `1.0.0-candidate.1`  
**Status:** `ARCHIVED — SUPERSEDED BY FROZEN RC1`

## Mutation operators

Candidate operators:

```text
NUMERIC_GAUSSIAN
NUMERIC_UNIFORM
NUMERIC_STEP
CATEGORICAL_REPLACE
BOOLEAN_FLIP
LOOKBACK_SCALE
THRESHOLD_SCALE
SESSION_TOGGLE
FEATURE_ENABLE_DISABLE
STRUCTURAL_SUBSTITUTION
```

Every mutation stores:

- operator,
- parameter,
- old value,
- new value,
- random seed,
- bounds,
- policy version.

## Crossover operators

```text
UNIFORM
SINGLE_POINT
TWO_POINT
BLOCK
SEMANTIC_BLOCK
```

Semantic blocks may group:

- entry parameters,
- stop parameters,
- target parameters,
- session parameters,
- options parameters,
- news parameters,
- expiry parameters.

## Validity

Offspring must pass:

1. schema validation,
2. parameter bounds,
3. cross-parameter constraints,
4. instrument rules,
5. strategy semantic validation.

Invalid offspring are recorded, not silently replaced.

## Elitism

Elite copying is allowed only when:

- diversity floor remains satisfied,
- elite share stays within Campaign limit,
- validation evidence remains current.

## Mutation rate

Mutation rate may adapt by generation, but the policy and reason are recorded.

## Crossover restrictions

Crossover is allowed only between compatible Strategy Specifications or explicitly compatible genotype schemas.

## AI-proposed mutation

AI may propose mutation ranges or semantic blocks.

The deterministic Genome Engine executes only validated operations.

## Reproducibility

Every operation is replayable from:

- parent IDs,
- policy version,
- seed,
- schema version.
