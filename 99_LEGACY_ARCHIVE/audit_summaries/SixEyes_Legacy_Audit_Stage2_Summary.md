# SixEyes Legacy Audit — Stage 2 Summary

## Scope completed

- 16 legacy Architecture volumes audited.
- 5 Software Architecture Bible documents audited.
- Each document received a canonical disposition, target location, strengths, conflicts, required changes, and evidence sections.

## Disposition totals

- `ADOPT_BASELINE_WITH_EXTENSION` — **10 documents**
- `ARCHIVE_SUPERSEDED` — **1 documents**
- `MERGE_INTO_CANONICAL` — **5 documents**
- `REWRITE_REQUIRED` — **1 documents**
- `SUPERSEDE_BUT_RETAIN_COMPONENTS` — **1 documents**
- `SUPERSEDE_BY_SAB3_AND_MERGE` — **1 documents**
- `SUPERSEDE_BY_SAB4_AND_MERGE` — **1 documents**
- `SUPERSEDE_VISUAL_RETAIN_UX` — **1 documents**

## Main conclusion

The legacy high-level architecture is valuable and should not be discarded. Its strongest permanent foundations are:

- Human-first, no automated execution.
- NQ and GC research focus.
- Explainability and auditability.
- Event-driven modular engines.
- Feature Store as a single source of truth.
- Immutable/versioned research and historical records.
- Multi-stage strategy validation.
- Genome lineage and evolution.
- Options/dealer intelligence.
- AIDE and institutional engines.
- Clean repository/backend/API/data boundaries.

However, the high-level legacy documents cannot be used unchanged because they predate the current frozen systems:

- Signal ≠ Trade and manual TAKE TRADE confirmation.
- Funded Accounts and Broker Accounts.
- Free-tier Funded Account Rules AI.
- Account-aware signal sizing and restrictions.
- News Risk on every signal.
- World Monitor and News Intelligence.
- Historical Data Manager and Historical Data Creator.
- Credential Vault, Plugin Registry, AI Model Router, provider cost/capability/license management.
- Dark-purple/lime-green terminal and Genome Deck.

## Highest-value legacy baselines

The five SAB documents are the strongest implementation-oriented legacy baseline. SAB Parts 1–5 should be adopted with extensions rather than replaced.

## Documents requiring the strongest supersession

- Volume 8: signal lifecycle must be rebuilt around separate Signal and Trade objects.
- Volume 9: visual identity is superseded, though its UX principles remain useful.
- Volumes 10 and 11: superseded in detail by SAB Parts 3 and 4.
- Volume 13: needs an actual formula-level rewrite.
- Volume 16: legacy starter prompt should be archived.

## Next audit stage

Stage 3 will audit **TDS-001** chapter-by-chapter: platform constitution, repository, kernel/plugin framework, event bus, configuration, observability, security, performance, testing, release management, coding standards, and readiness.
