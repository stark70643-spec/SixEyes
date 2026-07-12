# Generation Lifecycle

**Document ID:** `SIXEYES-GENERATION-001-LEGACY-D5D824EA`
**Version:** `1.0.0-candidate.1`  
**Status:** `ARCHIVED — SUPERSEDED BY FROZEN RC1`

## Generation states

```text
PLANNED
CREATING
CREATED
EVALUATING
SCORING
SELECTING
COMPLETED
COMPLETED_WITH_WARNINGS
FAILED
QUARANTINED
ARCHIVED
```

## Lifecycle

```text
Campaign policy
→ Generation plan
→ Population creation
→ Genome validation
→ Backtest/replay evaluation
→ Fitness calculation
→ Robustness and survivability
→ Diversity analysis
→ Selection
→ Survivor and elite sets
→ Next-generation plan
```

## Generation record

```text
generation_id
campaign_id
generation_number
population_target
population_created
valid_genomes
invalid_genomes
evaluated_genomes
survivors
elites
rejected
fitness_summary
diversity_summary
quality_state
warnings
started_at
completed_at
```

## Generation completion

A generation is not complete until:

- all claimed evaluations are terminal,
- failed jobs are classified,
- fitness inputs are checksummed,
- survivor selection is reproducible,
- warnings are recorded,
- lineage is persisted.

## Partial completion

`COMPLETED_WITH_WARNINGS` may be used when optional evaluations fail but Campaign policy permits continuation.

Required evaluation failure blocks completion.
