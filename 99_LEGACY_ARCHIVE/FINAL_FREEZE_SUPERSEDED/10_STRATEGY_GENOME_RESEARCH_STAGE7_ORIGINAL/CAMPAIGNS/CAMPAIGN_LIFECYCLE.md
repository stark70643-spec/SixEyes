# Campaign Lifecycle Architecture

**Document ID:** `SIXEYES-CAMPAIGN-001-LEGACY-4C9F4059`
**Version:** `1.0.0-candidate.1`  
**Status:** `ARCHIVED — SUPERSEDED BY FROZEN RC1`

## Purpose

A Campaign is an isolated research program that generates and evaluates strategy Genomes under a fixed research charter.

## Campaign identity

Canonical format:

```text
#CAMP-01
#CAMP-02
#CAMP-03
...
```

The numeric suffix grows without a fixed upper limit.

IDs are immutable and never reused.

## Campaign states

```text
DRAFT
CONFIGURED
QUEUED
RUNNING
PAUSED
COMPLETED
COMPLETED_WITH_WARNINGS
FAILED
CANCELLED
QUARANTINED
ARCHIVED
```

## Campaign charter

```text
campaign_id
name
research_question
hypothesis
instrument_scope
strategy_families
dataset_ids
replay_bundle_ids
date_ranges
session_scope
regime_scope
news_policy
options_policy
population_size
generation_limit
compute_budget
random_seed
mutation_policy
crossover_policy
selection_policy
fitness_specification
validation_plan
stop_conditions
owner
created_at
```

## Reproducibility

A Campaign stores:

- exact dataset checksums,
- compiler versions,
- formula versions,
- strategy schema versions,
- random seed,
- code version,
- environment manifest,
- provider-derived artifact versions,
- AI fixtures where used.

## Campaign stop conditions

Examples:

- generation limit reached,
- no material fitness improvement,
- survivability target reached,
- budget exhausted,
- critical validation failure,
- data-quality failure,
- user cancellation,
- governance quarantine.

## Campaign isolation

A Campaign cannot:

- modify production strategies,
- change Account rules,
- change Signal activation policy,
- access live Trade controls,
- promote its own winner.

## Completion

Completion produces:

- Campaign report,
- generation lineage,
- survivor set,
- rejected set,
- failure analysis,
- unresolved issues,
- promotion candidates,
- reproducibility manifest.
