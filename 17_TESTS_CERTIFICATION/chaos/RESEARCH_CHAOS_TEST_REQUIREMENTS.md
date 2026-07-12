# Research Chaos Test Requirements

Inject:

- worker crash,
- partial Generation,
- duplicate run submission,
- corrupt dataset manifest,
- expired data rights,
- seed mismatch,
- model route failure,
- validation service timeout,
- lineage-store outage,
- Genome Deck snapshot race,
- promotion approval revocation.

Prove:

- runs remain idempotent,
- partial Generation is not marked complete,
- invalid evidence blocks promotion,
- no research result silently disappears,
- production state remains unchanged during research failure,
- audit and lineage remain complete.
