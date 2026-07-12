# Backup, Disaster Recovery, and Business Continuity

**Document ID:** `SIXEYES-DR-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Protected assets

- transactional databases,
- event logs and audit,
- historical manifests and partitions,
- Strategy/Genome research artifacts,
- policies and approvals,
- configuration metadata,
- encrypted credentials under dedicated vault backup policy.

## Recovery tiers

```text
TIER_0  Security, Account/Risk, Signal/Trade integrity, audit
TIER_1  Live ingestion, MIP, News, Options, runtime controls
TIER_2  Historical capture and terminal read models
TIER_3  Research, compaction, reporting
```

## Recovery principles

- restore integrity before availability,
- verify checksums,
- replay events idempotently,
- validate Account/Risk and runtime state before new Signals,
- keep production blocked until health is proven,
- record recovery gaps,
- never infer missing Trade fills or PnL events.

## Testing

Perform scheduled restore tests and document measured recovery objectives before freezing numeric targets.
