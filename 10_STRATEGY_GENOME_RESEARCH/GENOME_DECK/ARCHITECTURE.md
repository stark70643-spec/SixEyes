# Genome Deck Galaxy Architecture

**Document ID:** `SIXEYES-GENOME-DECK-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Purpose

Visualize up to 1,000 active Strategies/Genomes as a categorized galaxy-like swarm of bubbles.

## Core model

```text
Galaxy
├── Categories
│   ├── Strategy families
│   ├── Instruments
│   ├── Sessions
│   ├── Regimes
│   ├── Production status
│   └── Survivability bands
└── Genome nodes
```

## Node identity

One visible bubble represents one selected Strategy-Genome production identity.

The node references:

- Strategy ID/version,
- Genome ID,
- production state,
- validation result,
- live health,
- decay assessment,
- Signal statistics,
- category assignments.

## Node size

Candidate size mappings:

- production confidence,
- validated capital/risk capacity,
- Signal frequency,
- survivability.

The selected mapping is visible and user-changeable.

Node size never means guaranteed profit.

## Node color

Candidate color dimensions:

- Strategy family,
- NQ/GC,
- production status,
- health,
- alpha-decay state.

Color is not the only indicator.

## Position

Galaxy position may use:

- category anchors,
- similarity embeddings,
- correlation distance,
- feature distance,
- Strategy-family grouping,
- manual pinning.

The layout is derived and non-authoritative.

## Connections

Edges may represent:

```text
PARENTAGE
HIGH_SIGNAL_CORRELATION
HIGH_OUTCOME_CORRELATION
SHARED_FEATURES
SHARED_CAMPAIGN
SHARED_FAILURE_MEMORY
DIVERSIFICATION_COMPLEMENT
```

Edges are optional and filterable.

## Scale requirements

- up to 1,000 active nodes,
- virtualized rendering,
- progressive detail,
- clustering at zoomed-out levels,
- deterministic node identity,
- stable layout option,
- search and filtering,
- keyboard access,
- reduced-motion mode.

## Interactions

```text
hover/focus → compact card
click → Genome detail drawer
double action → full Strategy/Genome page
lasso/select → compare nodes
filter → update visible population
pin → preserve position
```

## Categories

Required top-level category filters:

- NQ,
- GC,
- Strategy family,
- setup family,
- active/limited/shadow/degraded/quarantined,
- Campaign,
- Generation,
- survivability band,
- decay state,
- session,
- regime,
- News sensitivity,
- options dependency,
- Account compatibility.

## Integrity

The Genome Deck cannot:

- change Strategy parameters,
- promote a Genome,
- retire a Genome,
- activate a Signal,
- create a Trade.

All actions route to governed workflows.
