# Campaign and Generation Orchestration

**Document ID:** `SIXEYES-CAMPAIGN-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Campaign ID

```text
#CAMP-01
#CAMP-02
...
```

## Campaign purpose

A Campaign is a bounded research program with:

- hypothesis,
- target Strategies,
- population rules,
- datasets,
- search space,
- generation limits,
- compute budget,
- selection policy,
- validation policy,
- stop conditions,
- promotion policy,
- Failure Memory integration.

## Campaign states

```text
DRAFT
READY
RUNNING
PAUSED
BLOCKED
COMPLETED
FAILED
CANCELLED
ARCHIVED
```

## Generation

A Generation contains:

- parent population,
- newly created Genomes,
- invalid Genomes,
- tested Genomes,
- ranking,
- diversity state,
- survivors,
- rejected Genomes,
- promotion candidates,
- generation summary.

## Generation states

```text
PLANNED
GENERATING
VALIDATING_GENOMES
BACKTESTING
SCORING
SELECTING
COMPLETED
FAILED
ARCHIVED
```

## Campaign workflow

```text
Campaign Definition
→ readiness validation
→ GEN-01 population
→ backtest
→ validation
→ score
→ diversity filtering
→ survivor selection
→ next Generation
→ stop condition
→ final validation
→ promotion candidates
→ Governance review
```

## Stop conditions

Candidate conditions:

- maximum Generations,
- compute budget exhausted,
- no improvement,
- diversity collapse,
- excessive overfit risk,
- validation failure rate,
- data quality failure,
- rights failure,
- hypothesis rejected,
- human stop.

## Search methods

```text
GRID
RANDOM
BAYESIAN
EVOLUTIONARY
MUTATION
CROSSOVER
RULE_GUIDED
HUMAN_GUIDED
AI_ASSISTED
HYBRID
```

AI-assisted search cannot bypass schema and constraints.
