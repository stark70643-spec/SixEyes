# Trade Journal Architecture

**Document ID:** `SIXEYES-TRADE-JOURNAL-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Journal scope

A Trade journal entry may contain:

- pre-Trade thesis,
- confidence and concerns,
- actual entry rationale,
- management decisions,
- emotional/self-observation tags,
- exit rationale,
- post-Trade review,
- lessons,
- screenshots or attachment references,
- rule adherence,
- Signal-versus-Trade comparison,
- follow-up tasks.

## Entry types

```text
PRE_TRADE
ENTRY
MANAGEMENT
PARTIAL_EXIT
FINAL_EXIT
POST_TRADE_REVIEW
CORRECTION_NOTE
SYSTEM_SUMMARY
AI_SUMMARY
```

## Authorship

```text
USER
SYSTEM
AI
```

AI content is labeled and cannot overwrite user notes.

## Immutability

Published journal entries are append-only.

Edits create revisions with prior content preserved.

## Tags

Candidate tags:

- disciplined,
- late entry,
- chased,
- moved stop,
- respected stop,
- early exit,
- oversize,
- undersize,
- news impact,
- options conflict,
- strong execution,
- data issue,
- platform issue.

User-defined tags are allowed.

## Privacy

Journal content may be sensitive.

Exports and AI summaries require explicit user scope and redaction controls.

## Search

Search by:

- date,
- Account,
- instrument,
- Strategy,
- Genome,
- result,
- tag,
- setup,
- News state,
- rule adherence,
- free text.
