# Genome System Architecture

**Document ID:** `SIXEYES-GENOME-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Purpose

Represent one immutable Strategy implementation as an encoded parameter and dependency package.

## Genome record

```text
genome_id
strategy_id
strategy_version
parent_genome_ids
generation_id
campaign_id
parameters
feature_configuration
regime_filters
session_filters
news_configuration
options_configuration
risk_interface_configuration
mutation_metadata
crossover_metadata
creation_method
seed
code_version
schema_version
status
created_at
```

## Genome ID

Validation:

```text
^#[A-Za-z0-9]{3,}$
```

## Genome states

```text
CREATED
ELIGIBLE
INVALID
TESTING
VALIDATED
PROMOTION_CANDIDATE
SHADOW
LIMITED
ACTIVE
DEGRADED
QUARANTINED
DECAYED
RETIRED
ARCHIVED
```

## Immutability

Genome parameters never change in place.

A mutation creates a new Genome ID.

## Parentage

A Genome may have:

- zero parents for original encoding,
- one parent for mutation,
- two or more parents for crossover/ensemble derivation.

Parentage is lineage, not ownership.

## Invalid Genome

Invalid examples:

- parameter outside schema,
- impossible stop/target relationship,
- missing required feature,
- incompatible Account rule,
- unsupported instrument,
- prohibited News policy,
- unresolved dependency.

Invalid Genomes remain in research history.

## Diversity

Campaigns may enforce diversity by:

- parameter distance,
- feature distance,
- signal-correlation distance,
- outcome-correlation distance,
- regime coverage,
- Strategy-family quotas.

High score alone does not justify population dominance.
