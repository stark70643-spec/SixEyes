# ACR-0001 — ID Namespace Reconciliation

- **Type:** Architecture Change Request (clarification / reconciliation)
- **Status:** `APPROVED` (user, 2026-07-12)
- **Raised:** Milestone 0, Phase 0.2
- **Raised by:** implementation (blocking the ID registry)
- **Blocks:** finalization of `app/core/ids.py` ID registry; Milestone 10
  (Research/Genome Deck) identity work
- **Process authority:** `PROJECT_CONSTITUTION §16` (change control)

**APPROVED.** Decisions (a)-(d) below are ratified and implemented. The frozen
JSON Schemas are unchanged; the uppercase-only Genome outlier in
`strategy_genome_contracts.py` is corrected **under this approved ACR**.

---

## 1. Problem statement

The generic `PrefixedIdGenerator` (Phase 0.2) emits time-sortable identifiers of
the form `PREFIX-<12 hex ms><16 hex rand>`, e.g. `GEN-0198f2c1a4b0d3f19e7c2a5b8f01`.
Its prefix registry includes `GEN` and `CAMP`, taken from the prefix list in
`SIXEYES-DATA-DB-001 §5`.

However, the Research domain schemas in the same frozen release define **different,
incompatible** formats for these identifiers.

## 2. Evidence from Frozen RC1 (verbatim patterns)

`10_STRATEGY_GENOME_RESEARCH/GENOME_SYSTEM/schemas/genome.schema.json`:

```text
genome_id      ^#[A-Za-z0-9]{3,}$
campaign_id    ^#CAMP-[0-9]{2,}$
generation_id  ^GEN-[0-9]{2,}$
```

Same patterns appear in `CAMPAIGN_ORCHESTRATION/schemas/campaign.schema.json`,
`CAMPAIGN_ORCHESTRATION/schemas/generation.schema.json`, and
`STRATEGY_VAULT/schemas/vault_entry.schema.json`, and are implemented in the frozen
scaffold `14_DATA_BACKEND/code/backend/app/services/genome_identity.py`
(`next_campaign_id` / `next_generation_id` produce zero-padded sequential numbers).

`SIXEYES-DATA-DB-001 §5` (Primary-key and identifier policy) lists:

```text
... RULE-  GEN-  CAMP-  DS-  EVT- ...
```

and states: *"All public domain identifiers use stable prefixed IDs"* and
*"No business logic depends on sequential numeric IDs."*

## 3. Conflicts identified

**C-1 — `GEN-` is semantically overloaded.** In `SIXEYES-DATA-DB-001 §5` the prefix
list pairs `GEN-` with the Genome concept (it sits in the family list alongside
`CAMP-`), but the Research schemas assign `GEN-` to **Generation**, while a
**Genome** is `^#[A-Za-z0-9]{3,}$` (a `#`-prefixed token with no `GEN` prefix at
all). A generic generator emitting `GEN-<timestamp>` therefore produces a value
that is neither a valid Genome ID nor a valid Generation ID.

**C-2 — `CAMP-` lacks the leading `#`.** The schema requires `#CAMP-[0-9]{2,}`;
the DB prefix list shows `CAMP-`. `CAMP-<timestamp>` fails the schema on both the
missing `#` and the non-numeric body.

**C-3 — Sequential-vs-opaque tension.** The Research schemas require *sequential
zero-padded numeric* Campaign and Generation IDs (`#CAMP-01`, `GEN-07`), which the
frozen scaffold generates by taking `max(existing)+1`. `SIXEYES-DATA-DB-001 §5`
states no business logic depends on sequential numeric IDs. These two statements
are in tension for the Research domain specifically. (Sequential allocation also
implies a uniqueness/ordering authority — a registry — which a stateless generic
generator cannot provide.)

**C-4 — Genome pattern discrepancy *inside* the frozen tree (additional finding,
not in the original report).** The Genome pattern is not consistent across frozen
files:

```text
genome.schema.json                      ^#[A-Za-z0-9]{3,}$   (mixed case)
services/genome_identity.py             ^#[A-Za-z0-9]{3,}$   (mixed case)
schemas/research_strategy_genome_contracts.py  ^#[A-Za-z0-9]{3,}$   (mixed case)
schemas/strategy_genome_contracts.py    ^#[A-Z0-9]{3,}$      (UPPERCASE ONLY)
```

`strategy_genome_contracts.py` would reject `#abc`, which the JSON Schema accepts.
This must be resolved so a single Genome ID grammar is authoritative.

## 4. Impact if unresolved

- Research-domain records could be created with IDs that fail their own frozen JSON
  Schemas (validation failure at Milestone 10, or worse, silently divergent data).
- Two competing identity grammars would exist for the same concepts.
- `ENG-049 Genome Engine`, `ENG-051 Campaign Management`, `ENG-052 Genome Deck`, and
  `STRATEGY_VAULT` all consume these IDs.

## 5. Proposed resolution (for approval — matches the user's recommendation)

1. **Dedicated Research-domain generators.** Genome, Campaign, and Generation IDs
   are produced only by Research-domain identity services that enforce the exact
   frozen formats (`^#[A-Za-z0-9]{3,}$`, `^#CAMP-[0-9]{2,}$`, `^GEN-[0-9]{2,}$`),
   built on the existing frozen helper `genome_identity.py` (sequential allocation
   against a registry, not timestamps). Implemented in the Research milestone, not
   Milestone 0.
2. **The generic `PrefixedIdGenerator` must not claim canonical Genome/Campaign/
   Generation IDs.** Remove `GEN` and `CAMP` from its prefix registry so it cannot
   emit a value that impersonates a Research ID.
3. **Internal technical identifiers use separate, clearly distinct fields and
   names** (e.g. an internal surrogate key such as `genome_record_id` /
   `campaign_record_id`, or a UUIDv7 database PK per `SIXEYES-DATA-DB-001 §5`),
   never reusing the public Research ID field.
4. **Resolve C-4** by declaring one authoritative Genome grammar. *Recommendation:*
   adopt `^#[A-Za-z0-9]{3,}$` (the JSON Schema, `genome_identity.py`, and
   `research_strategy_genome_contracts.py` — 3 of 4 sources agree), and treat
   `strategy_genome_contracts.py`'s `^#[A-Z0-9]{3,}$` as the outlier to be
   corrected under change control. **User decision required.**
5. **No frozen schema is altered** by this ACR. It records the authoritative reading
   and constrains the *implementation* to conform.

## 6. Affected contracts

`genome.schema.json`, `campaign.schema.json`, `generation.schema.json`,
`vault_entry.schema.json`, `genome_deck_node.schema.json`,
`genome_identity.py`, `strategy_genome_contracts.py`,
`research_strategy_genome_contracts.py`, `SIXEYES-DATA-DB-001 §5`,
and `app/core/ids.py` (implementation).

## 7. Migration plan

No production data exists (Milestone 0). Migration cost is zero **if resolved now**;
it becomes a data-migration problem if Research records are created first.

## 8. Test plan

- Positive/negative tests for each Research ID grammar (Genome, Campaign,
  Generation), including the sequential allocator (`#CAMP-01` → `#CAMP-02`).
- A guard test asserting the generic generator **cannot** emit `GEN`/`CAMP` IDs.
- Schema-conformance tests validating generated IDs against the frozen JSON Schemas.

## 9. Rollback plan

Revert the ID registry change; no persisted data is affected at Milestone 0.

## 10. Decision — APPROVED (2026-07-12)

Ratified:

- **(a)** Remove `GEN` and `CAMP` from the generic `PrefixedIdGenerator` registry.
- **(b)** Research IDs are produced solely by dedicated Research-domain generators
  enforcing the frozen formats (sequential, registry-backed).
- **(c)** Authoritative Genome grammar = `^#[A-Za-z0-9]{3,}$` (C-4 resolution).
- **(d)** Internal technical IDs live in separate, distinctly named fields.

**Until this ACR is approved, `app/core/ids.py` remains PROVISIONAL and is not
finalized.** The current prefix set is unchanged in code so that no competing format
is silently adopted.


---

## 11. Approved decisions (ratified 2026-07-12)

- **(a) APPROVED.** `GEN` and `CAMP` removed from the generic `PrefixedIdGenerator`
  registry. Requesting either raises `IdError` (guard-tested).
- **(b) APPROVED.** Genome, Campaign, and Generation IDs are created **only** by
  dedicated Research-domain generators backed by a **transactional registry**
  (`app/domain/research/identity.py`; `SequenceRegistry` port — allocation must be
  transactional, concurrency-safe, uniqueness-enforced).
- **(c) APPROVED.** Authoritative Genome grammar is `^#[A-Za-z0-9]{3,}$`. Genome
  identity is **case-sensitive**; submitted IDs are never uppercased, lowercased, or
  case-folded. The uppercase-only outlier `^#[A-Z0-9]{3,}$` in
  `strategy_genome_contracts.py` is **corrected under this approved ACR** (see §12).
- **(d) APPROVED.** Internal technical identifiers use separate, distinctly named
  fields — `genome_record_id`, `campaign_record_id`, `generation_record_id` — and
  never reuse public Research ID fields.

### Clarifications (binding)

- `#CAMP-01` and `GEN-01` are **public Research codes, not database primary keys**.
- Their sequence numbers **must not** be used by business logic to infer chronology,
  lifecycle state, priority, or ownership.
- Allocation is transactional, concurrency-safe, and uniqueness-enforced.
- Internal database identity remains opaque/time-sortable per `SIXEYES-DATA-DB-001 §5`.

## 12. Frozen-file amendment carried by this ACR

`14_DATA_BACKEND/code/backend/app/schemas/strategy_genome_contracts.py` declares
`GENOME_PATTERN = ^#[A-Z0-9]{3,}$` (uppercase-only). Under approved decision (c)
this is superseded by `^#[A-Za-z0-9]{3,}$`.

The frozen archive is read-only, so the correction is carried here and applied at the
point of adoption: any implementation adopting that scaffold module **must** use the
authoritative pattern. `schemas/research_identity.schema.json` and
`app/domain/research/identity.py` are the single source of truth in this repository,
and `backend/app/tests/contract/test_research_identity_schema_parity.py` enforces
parity. No other frozen schema is altered.
