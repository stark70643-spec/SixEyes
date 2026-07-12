# Canonical Document Construction — Stage 16 Acceptance Matrix

**Document ID:** `SIXEYES-TEST-STAGE16-001`  
**Status:** `FROZEN — RC1`
## Integration closure

- [ ] MIP remains context/evidence, not Signal or Trade.
- [ ] End-to-end hard authority order is explicit.
- [ ] Required/optional/fallback dependencies are explicit.
- [ ] Critical missing evidence blocks activation.
- [ ] Every production context has provenance, health, conflicts, freshness, and expiry.
- [ ] Historical capture receives all critical domain events.

## Service boundaries

- [ ] One service owns each mutable aggregate.
- [ ] No plugin writes directly to Signal or Trade stores.
- [ ] No frontend writes directly to domain databases.
- [ ] Cross-service operations use idempotency and audit.
- [ ] Credentials resolve only inside approved adapters.
- [ ] Research cannot directly activate production.

## Event topology

- [ ] Canonical event envelope is used.
- [ ] Per-aggregate ordering is enforced.
- [ ] Consumers are idempotent.
- [ ] Breaking schema changes create new versions.
- [ ] Dead letters remain visible.
- [ ] Audit events remain append-only.

## Terminal

- [ ] Global shell shows environment, Account, health, News, runtime and timezone.
- [ ] Production and replay are visually distinct.
- [ ] Stale data and hard blocks remain visible.
- [ ] Every page has loading, empty, degraded and error states.
- [ ] Navigation honors permissions and capabilities.
- [ ] No order-routing page/action exists.

## Deployment and operations

- [ ] Production is isolated from research and test.
- [ ] Transactional, event, historical, secret and cache stores have separate roles.
- [ ] Observability covers correctness and data freshness, not only uptime.
- [ ] Critical alerts map to runtime controls.
- [ ] Releases include tests, migrations, approvals and rollback.
- [ ] Recovery verifies integrity before enabling new Signals.

## Build handoff

- [ ] Claude brief preserves all non-execution and risk boundaries.
- [ ] Build order begins with security, audit and registries.
- [ ] Provider APIs, prices and rights are never invented.
- [ ] Each milestone produces tests and acceptance evidence.
- [ ] Repository is clearly labeled architecture/starter code, not production complete.

## Final global invariants

- [ ] Signal is not Trade.
- [ ] Trade record is not broker order.
- [ ] Open Trades are not auto-closed by system intelligence or controls.
- [ ] Account/Risk hard gates cannot be bypassed.
- [ ] Historical data is never fabricated.
- [ ] AI output remains advisory and labeled.
