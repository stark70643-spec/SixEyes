# Rollback and Recovery

**Document ID:** `SIXEYES-RUNTIME-ROLLBACK-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Rollback targets

- application version,
- policy version,
- provider adapter,
- model version,
- Strategy version,
- formula version,
- schema-compatible configuration.

## Rollback prerequisites

- target version exists,
- target is approved,
- compatibility verified,
- data migration impact understood,
- rollback tests passed,
- recovery owner assigned,
- monitoring active.

## Emergency sequence

```text
activate scoped kill switch
→ preserve evidence
→ assess impact
→ select approved rollback
→ execute
→ verify health
→ observe recovery window
→ release control
→ post-incident review
```

## Data and history

Rollback never rewrites:

- historical Signals,
- Trades,
- fills,
- PnL snapshots,
- God decisions,
- audit records.

A new superseding artifact may be created.

## Recovery checks

- dependency health,
- schema compatibility,
- replay smoke test,
- data freshness,
- licensing and security,
- Account/Risk integration,
- Signal dry run,
- no duplicate processing,
- audit continuity.

## Failed recovery

If recovery fails, the scope remains halted or quarantined.

No automatic permissive fallback occurs.
