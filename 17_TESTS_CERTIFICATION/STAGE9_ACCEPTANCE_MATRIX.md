# Canonical Document Construction — Stage 9 Acceptance Matrix

**Document ID:** `SIXEYES-TEST-STAGE9-001`  
**Status:** `FROZEN — RC1`
## Constitutional separation

- [ ] Generated, active, tradable, taken, and confirmed Trade are separate.
- [ ] Only ACTIVE may be TRADABLE.
- [ ] Fired Signal requires ACTIVE + TRADABLE.
- [ ] WATCH and IGNORE never create a Trade.
- [ ] Signal expiry never auto-closes a confirmed Trade.
- [ ] Theoretical outcome never mutates Account or Trade state.

## Candidate pipeline

- [ ] Candidate references actual contract.
- [ ] Entry, stop, TP1, TP2, expiry, and invalidation are explicit.
- [ ] Required evidence and capabilities are listed.
- [ ] Negative evidence and conflicts are preserved.
- [ ] Research candidates cannot fire.
- [ ] Stale candidates cannot activate.

## Signal QA

- [ ] Identity, schema, geometry, R:R, evidence, freshness, and explainability are checked.
- [ ] Critical QA failure cannot be overridden.
- [ ] TP1 is at least 1:1.
- [ ] Duplicate active Signal policy is deterministic.
- [ ] Missing negative evidence requires explicit marker.
- [ ] Every QA result expires.

## Activation gates

- [ ] Required gate order is explicit.
- [ ] Hard gate failure prevents activation.
- [ ] Advisory degradation produces caution, not silent PASS.
- [ ] God Engine cannot override Account/Risk/News/Security/Licensing hard blocks.
- [ ] Pre-commit state is revalidated.
- [ ] Activation is atomic with fired payload, event, and audit.

## Lifecycle

- [ ] Valid lifecycle/tradability combinations are enforced.
- [ ] Expiry and invalidation are distinct.
- [ ] Expiry records reason and time.
- [ ] Consumption is atomic with Trade creation.
- [ ] Duplicate confirmation cannot create duplicate Trades.
- [ ] Transition operations are idempotent and versioned.
- [ ] Expiry/confirmation race has one valid result.

## Fired Signal

- [ ] Full identity, entry, risk, Account, News, MIP, options, God, health, evidence, explanation, and expiry data are present.
- [ ] Missing options values remain null.
- [ ] TAKE TRADE appears only while currently tradable.
- [ ] Account and decision versions are shown.
- [ ] Provider health and freshness are shown.
- [ ] Negative evidence and remaining risk are shown.

## User actions

- [ ] WATCH preserves objective lifecycle.
- [ ] IGNORE preserves outcome tracking.
- [ ] TAKE TRADE starts revalidation rather than immediate Trade creation.
- [ ] Cancelling TAKE TRADE does not consume Signal.
- [ ] Confirmed Trade sets Signal CONSUMED + TAKEN.

## Theoretical outcome

- [ ] Signal outcome remains separate from Trade outcome.
- [ ] Entry-fill policy is versioned.
- [ ] Same-bar ambiguity is not resolved favorably by default.
- [ ] Post-expiry movement cannot rewrite official no-entry outcome.
- [ ] Tracking continues after Trade confirmation.
- [ ] Data lineage and quality are stored.
