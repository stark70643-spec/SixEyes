# Historical Data Management v2 Integration Test Requirements

Future executable tests must prove:

- live events enter RAW before normalized/derived layers,
- duplicate replay from provider does not create duplicate canonical events,
- capture checkpoint resumes correctly,
- incomplete partition is quarantined,
- data loss creates an explicit loss record,
- manifest checksum detects partition change,
- critical quality failure prevents readiness,
- repaired data preserves original lineage,
- continuous contract compilation references actual contracts and roll policy,
- options raw chain remains separate from derived GEX/Vanna/Charm,
- News replay respects publication and first-seen time,
- Signal/Trade replay preserves lifecycle order,
- compaction under NONE policy preserves all records,
- retention action respects rights and legal hold,
- replay bundle rejects insufficient coverage,
- user-scoped Trade/Account datasets remain isolated,
- credentials never enter historical storage.
