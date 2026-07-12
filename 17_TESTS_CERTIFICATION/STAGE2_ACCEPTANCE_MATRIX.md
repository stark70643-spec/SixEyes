# Canonical Document Construction — Stage 2 Acceptance Matrix

**Document ID:** `SIXEYES-TEST-STAGE2-001`  
**Status:** `FROZEN — RC1`
## Database

- [ ] Relational, object, cache, and vector responsibilities are separated.
- [ ] Signals and Trades are separate tables.
- [ ] Signal status history is append-only.
- [ ] Fills and Trade modifications are append-only.
- [ ] Historical partitions use metadata/checksums.
- [ ] Credentials are referenced, not copied.
- [ ] Money uses fixed precision.
- [ ] Retention is license-aware.

## Audit

- [ ] Credential, Account, Signal, Trade, News, provider, governance, runtime, and repair actions are auditable.
- [ ] Audit records contain no secrets.
- [ ] Corrections are compensating records.
- [ ] Tamper-evident hashing is specified.

## Outbox and idempotency

- [ ] State and event commit atomically.
- [ ] Delivery is at least once.
- [ ] Consumers are idempotent.
- [ ] Duplicate TAKE TRADE requests cannot create duplicate Trades.
- [ ] Signal expiry writes state, event, and audit atomically.
- [ ] Permanent failures enter dead-letter review.
- [ ] Ordering scope is explicit.

## Registries

- [ ] Provider metadata excludes credentials.
- [ ] AI provider and model records are separate.
- [ ] Capabilities require verification.
- [ ] Pricing and rights may remain UNKNOWN.
- [ ] Health is capability-specific and time-bounded.

## Routing

- [ ] Capability, entitlement, license, credential, health, freshness, latency, and cost are checked.
- [ ] Fallback is explicit and audited.
- [ ] Methodology-changing fallback requires review.
- [ ] Provider/model routing cannot bypass hard rules.
- [ ] Routing responses never expose credential plaintext.

## Configuration and DI

- [ ] Configuration contains secret references only.
- [ ] Runtime overrides create versions and audit.
- [ ] Constructor injection is used.
- [ ] Global mutable service locators are prohibited.
- [ ] Startup validation is fail closed for critical dependencies.
