# Genome Deck Galaxy Architecture

**Document ID:** `SIXEYES-GENOME-DECK-001-LEGACY-7E1340A3`
**Version:** `1.0.0-candidate.1`  
**Status:** `ARCHIVED — SUPERSEDED BY FROZEN RC1`

## Purpose

The Genome Deck visualizes 1,000 or more active, vaulted, validating, degraded, retired, and research strategies as an interactive galaxy of bubbles.

The visualization must remain readable, performant, and original to SixEyes.

## Visual authority

```text
Dark-purple foundation
Lime-green primary highlights
Large, bold typography
High contrast
Original SixEyes identity
```

## Bubble identity

One bubble represents one strategy version or one selected Genome representation.

The active Deck mode determines which.

## Categories

Strategies may be grouped by:

- strategy family,
- instrument,
- regime,
- lifecycle,
- Campaign,
- Generation,
- Vault status,
- health,
- confidence,
- performance,
- survivability,
- edge decay,
- session,
- options dependency,
- News dependency,
- Account compatibility.

## Bubble encoding

Candidate visual channels:

```text
position   = cluster/category
radius     = selected metric such as confidence or risk-adjusted return
fill       = lifecycle/status
border     = health
glow       = active/selected
pulse      = live state change
opacity    = confidence/data quality
orbit      = Campaign or Generation
trail      = recent promotion/decay history
badge      = NQ / GC / both
```

Color is never the only status indicator.

## Performance target

The Deck must support:

- 1,000+ bubbles,
- smooth pan and zoom,
- category switching,
- search,
- hover summaries,
- selected-node detail,
- live updates,
- level-of-detail rendering,
- cluster labels,
- keyboard access.

WebGL or canvas rendering is preferred over one DOM element per bubble.

## Data behavior

The Deck consumes a precomputed layout model.

It does not calculate strategy fitness in the browser.

## Filtering

Filters include:

```text
NQ
GC
strategy family
status
Campaign
Generation
survivability
health
edge decay
confidence range
return range
drawdown range
active only
vaulted only
degraded only
```

## Selection

Selecting a bubble opens:

- identity,
- strategy family,
- Genome lineage,
- Campaign and Generation,
- current status,
- confidence,
- validation,
- survivability,
- performance,
- health,
- edge decay,
- active warnings,
- source artifacts.

## Safety

The Genome Deck does not include an order-entry action.

It may link to Strategy details or Signal history only.
