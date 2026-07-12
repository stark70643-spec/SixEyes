# Canonical Document Construction — Stage 13 Acceptance Matrix

**Document ID:** `SIXEYES-TEST-STAGE13-001`  
**Status:** `FROZEN — RC1`
## Separation

- [ ] Plugin, provider, instance, capability, and route remain separate.
- [ ] Connected does not imply healthy or entitled.
- [ ] AI model remains separate from God Engine.
- [ ] Recommendation does not imply automatic activation.
- [ ] Cost estimate is not displayed as verified price.

## Settings Control Center

- [ ] Plugins and AI Models have separate sections.
- [ ] Active/inactive and health are visible.
- [ ] Required capabilities and missing capabilities are visible.
- [ ] Pros, cons, costs, licensing, and unknowns are visible.
- [ ] Recommendation AI status is visible.
- [ ] Audit history is available.

## Capability Registry

- [ ] Consumers request capabilities rather than brands.
- [ ] Criticality and degraded policy are explicit.
- [ ] Input/output contracts are versioned.
- [ ] Unknown provider claim cannot become confirmed capability.
- [ ] NQ/GC coverage is verified.

## Plugin Registry

- [ ] Activation requires credential, entitlement, license, security, health, and capability tests.
- [ ] Pros and cons are sourced and dated.
- [ ] Vendor lock-in and migration are visible.
- [ ] Disable preserves configuration and history.
- [ ] Provider-specific profiles remain unverified until official review.

## AI Model Registry

- [ ] Model roles are explicit.
- [ ] Privacy and retention policy are explicit.
- [ ] Free-tier status and rate limits are visible.
- [ ] Fallback use is visible.
- [ ] Model route cannot change deterministic calculations.
- [ ] Critical roles do not silently fall back.

## Credential Vault

- [ ] Credential plaintext never reaches ordinary settings APIs.
- [ ] Secret is not redisplayed after save.
- [ ] Secret is absent from logs, prompts, exports, and ZIPs.
- [ ] Credential access is capability and environment scoped.
- [ ] Rotation and revocation update dependent routes.
- [ ] Validation errors do not echo secrets.

## Routing

- [ ] Hard requirements filter before scoring.
- [ ] Licensing and entitlement are hard filters.
- [ ] No eligible route produces UNAVAILABLE.
- [ ] Production switch is visible and audited.
- [ ] Fallback requires declared degraded mode.
- [ ] Shadow route cannot affect production.

## Recommendation AI

- [ ] Deterministic comparator works without AI.
- [ ] AI summary is labeled.
- [ ] AI cannot purchase, activate, switch, revoke, or save credentials.
- [ ] Unknown cost/licensing reduces confidence.
- [ ] Recommendation requires user review.
- [ ] Accepted recommendation does not auto-implement.

## Provider profiles

- [ ] Rithmic rights and entitlements remain unverified until official confirmation.
- [ ] dxFeed datasets and storage rights remain package-specific.
- [ ] MenthorQ API/integration rights are not assumed.
- [ ] World Monitor remains optional and replaceable.
- [ ] Broker integrations remain read-only in SixEyes v3.
