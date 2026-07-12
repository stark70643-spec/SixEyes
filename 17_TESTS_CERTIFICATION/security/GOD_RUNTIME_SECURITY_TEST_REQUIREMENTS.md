# God Engine and Runtime Security Test Requirements

Required future tests:

- God Engine cannot read Credential Vault plaintext,
- source/model content cannot issue runtime directives,
- kill-switch activation requires authorization,
- release requires stronger or equal authorization,
- audit records are append-only,
- approval identity is authenticated,
- policy packages are integrity checked,
- rollback artifacts are signed or checksummed,
- scope escalation is prohibited,
- UI confirmation prevents accidental global halt,
- model output cannot set hard runtime state directly.
