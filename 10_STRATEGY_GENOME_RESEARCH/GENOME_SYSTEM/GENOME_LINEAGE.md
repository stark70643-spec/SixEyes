# Genome Lineage

Lineage edge types:

```text
ENCODED_FROM_STRATEGY
MUTATED_FROM
CROSSED_FROM
ENSEMBLED_FROM
PROMOTED_FROM
SUPERSEDES
RETIRED_AFTER
QUARANTINED_BY
```

A lineage query must answer:

- which Strategy version created this Genome,
- which parents contributed,
- which Campaign and Generation produced it,
- which dataset and run validated it,
- why it was promoted,
- why it decayed or retired.

Lineage is immutable and cycle-safe.
