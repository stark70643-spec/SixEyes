# Genome Engine Architecture

**Document ID:** `SIXEYES-GENOME-ENGINE-001-LEGACY-26ABCC47`
**Version:** `1.0.0-candidate.1`  
**Status:** `ARCHIVED — SUPERSEDED BY FROZEN RC1`

## Purpose

The Genome Engine creates and evolves parameterized strategy candidates inside isolated Campaigns.

## Genome record

```text
genome_id
campaign_id
generation_id
strategy_id
strategy_version
instrument_scope
genotype_schema_version
genotype
parent_genome_ids
origin_type
mutation_operations
crossover_operation
creation_seed
created_at
status
```

## Genome status

```text
CREATED
QUEUED
EVALUATING
EVALUATED
INVALID
SURVIVOR
ELITE
VAULT_CANDIDATE
REJECTED
RETIRED
QUARANTINED
ARCHIVED
```

## Genotype

The genotype contains only parameters allowed by the Strategy Specification.

Unknown parameters are rejected.

Parameter values must satisfy:

- type,
- lower/upper bounds,
- discrete allowed values,
- cross-parameter constraints,
- instrument constraints,
- session constraints.

## Determinism

Given the same:

- parent Genomes,
- random seed,
- mutation policy,
- crossover policy,
- parameter schema,

the Genome Engine must produce identical offspring.

## Population rules

A generation may contain:

- founders,
- mutated offspring,
- crossed offspring,
- elite copies,
- resurrected candidates.

Population size and category allocation are defined in the Campaign.

## Diversity

Diversity controls may use:

- genotype distance,
- phenotype distance,
- strategy family,
- market regime,
- feature dependency,
- correlation of returns,
- Signal overlap.

Diversity is not measured only by parameter difference.

## Overfit boundary

The Genome Engine cannot select on in-sample return alone.

Selection requires the Campaign fitness specification and validation gates.
