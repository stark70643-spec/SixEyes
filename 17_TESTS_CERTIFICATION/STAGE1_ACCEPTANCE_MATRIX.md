# Canonical Document Construction — Stage 1 Acceptance Matrix

**Document ID:** `SIXEYES-TEST-STAGE1-001`  
**Status:** `FROZEN — RC1`
## Constitution

- [ ] No automatic execution is permitted.
- [ ] Human user is final Trade authority.
- [ ] ACTIVE-only tradability is explicit.
- [ ] Expiry transition is explicit.
- [ ] Theme authority is explicit.
- [ ] NQ/GC-only scope is explicit.
- [ ] God Engine hard-block limits are explicit.

## Repository

- [ ] Domain engines cannot import provider SDKs.
- [ ] Frontend cannot access databases or credentials.
- [ ] Event and synchronous communication boundaries are defined.
- [ ] Legacy ZIP is read-only.
- [ ] Duplicate legacy package content is excluded from active domains.

## Credential Vault

- [ ] No plaintext credential GET endpoint exists.
- [ ] Encryption-at-rest design is authenticated and versioned.
- [ ] Backend-only decryption is required.
- [ ] Browser storage is prohibited.
- [ ] Logs/events/prompts prohibit secrets.
- [ ] Rotation, rollback, revocation, and audit are defined.
- [ ] Failure behavior is fail closed.

## Typed contracts

- [ ] Signal lifecycle, tradability, and user action are separate.
- [ ] EXPIRED implies NOT_TRADABLE.
- [ ] Already-taken implies CONSUMED.
- [ ] FiredSignal requires ACTIVE + TRADABLE.
- [ ] Blocked AccountContext cannot produce FiredSignal.
- [ ] BLOCK_ENTRY NewsRisk cannot produce FiredSignal.
- [ ] Trade is separate from FiredSignal.
- [ ] Extra unknown core fields are rejected.

## Event contracts

- [ ] SignalActivated and SignalExpired exist.
- [ ] TradeConfirmed and FillRecorded exist.
- [ ] Account-rule events exist.
- [ ] News-risk events exist.
- [ ] Historical-data events exist.
- [ ] Credential/provider events exist.
- [ ] Events contain no secrets.
- [ ] Idempotency and replay are specified.

## Stage result

Stage 1 is complete only when all required documents, schemas, and contract tests pass.
