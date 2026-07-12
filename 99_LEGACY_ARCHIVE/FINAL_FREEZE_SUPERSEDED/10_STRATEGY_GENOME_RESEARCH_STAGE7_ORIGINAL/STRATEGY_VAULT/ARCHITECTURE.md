# Strategy Vault Architecture

**Document ID:** `SIXEYES-VAULT-001-LEGACY-4613802F`
**Version:** `1.0.0-candidate.1`  
**Status:** `ARCHIVED — SUPERSEDED BY FROZEN RC1`

## Purpose

The Strategy Vault is the canonical repository of validated strategy versions and their evidence.

A Vault entry is not automatically active.

## Vault entry

```text
vault_entry_id
strategy_id
strategy_version
genome_id
campaign_id
generation_id
instrument_scope
validation_report_ids
survivability_report_id
fitness_report_id
replay_report_id
formula_versions
feature_versions
dataset_ids
code_version
status
production_eligibility
activation_state
monitoring_policy
rollback_reference
created_at
approved_at
approved_by
```

## Vault status

```text
CANDIDATE
VALIDATED
VAULTED
PRODUCTION_ELIGIBLE
ACTIVE
DEGRADED
PAUSED
RETIRED
QUARANTINED
SUPERSEDED
ARCHIVED
```

## Activation

Activation requires:

- Vaulted and production-eligible state,
- current validation,
- current required capabilities,
- monitoring policy,
- rollback version,
- user approval.

## Immutability

A Vaulted strategy version is immutable.

Changes create a new strategy version and, where genotype changes, a new Genome ID.

## Monitoring

Active strategies are monitored for:

- performance drift,
- data/provider drift,
- regime mismatch,
- Signal quality,
- expiry efficiency,
- cost sensitivity,
- Failure Memory matches,
- Account compatibility,
- edge decay.

## Retirement and resurrection

Retired strategies remain in the Vault.

Resurrection requires a new Campaign, new evidence, revalidation, and user approval.
