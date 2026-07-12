# Trade Corrections and Audit

**Document ID:** `SIXEYES-TRADE-CORRECTION-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Principle

Trade, fill, cost, and journal history is never silently overwritten.

## 2. Correctable errors

- wrong fill price,
- wrong fill quantity,
- wrong fill time,
- wrong fee,
- duplicate imported fill,
- wrong Account,
- wrong contract,
- wrong direction,
- accidental Trade confirmation,
- incorrect journal content.

## 3. Minor correction

A minor correction may supersede one record while preserving the original.

Example:

```text
original fill
→ correction record
→ superseding fill
→ new PnL snapshot
```

## 4. Material correction

Wrong Account, contract, or direction may require:

```text
original Trade → VOIDED_BY_CORRECTION
replacement Trade → new Trade ID
```

The relationship is explicit.

## 5. Correction record

```text
correction_id
target_type
target_id
correction_type
reason
requested_by
approved_by
prior_value_reference
new_value_reference
created_at
applied_at
audit_reference
```

## 6. Account impact

A correction that changes PnL, quantity, or Trade count triggers a deterministic Account-state recomputation.

The prior Account state remains historical.

## 7. Approval

Material corrections require explicit user confirmation and may require an additional approval policy.

## 8. Import reconciliation

Broker read-only imports may reconcile manual fills.

Conflicts are shown and not silently merged.

## 9. Audit scope

Audit includes:

- confirmation,
- fill creation,
- fill correction,
- lifecycle changes,
- Account-state updates,
- PnL snapshots,
- report generation,
- journal revisions.
