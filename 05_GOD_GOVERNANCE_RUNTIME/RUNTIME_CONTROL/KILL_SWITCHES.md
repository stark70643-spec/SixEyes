# Scoped Kill Switches

**Document ID:** `SIXEYES-RUNTIME-KILL-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Rapidly stop unsafe new activity while preserving state, evidence, and audit history.

## 2. Kill-switch scopes

- global new Signal activation,
- NQ or GC Signal activation,
- provider or plugin capability,
- AI model use,
- Strategy family,
- specific Strategy version,
- Account-aware Trade confirmation,
- News ingestion,
- options analytics,
- historical creator,
- research Campaign execution.

## 3. Activation sources

```text
HUMAN
AUTOMATED_HEALTH_POLICY
SECURITY_SYSTEM
LICENSING_SYSTEM
ACCOUNT_RULE_ENGINE
RISK_ENGINE
GOVERNANCE
```

## 4. Directive

```text
directive_id
scope_type
scope_id
target_state
reason_code
description
source
severity
created_by
created_at
effective_at
expires_at
release_requirements
approval_ids
audit_reference
```

## 5. Behavior

A kill switch may:

- prevent new Signal activation,
- prevent new Trade confirmation,
- stop a provider/model/plugin,
- force fallback or degraded mode,
- stop a research job,
- quarantine suspect data.

It cannot:

- delete records,
- falsify health,
- close a Trade,
- change actual broker positions.

## 6. Release

Release requires:

- cause resolved,
- recovery checks passed,
- required approvals,
- health observations sufficient,
- no conflicting directive,
- audit record.

## 7. Test requirement

Kill switches must be testable without affecting production Accounts or Trades.
