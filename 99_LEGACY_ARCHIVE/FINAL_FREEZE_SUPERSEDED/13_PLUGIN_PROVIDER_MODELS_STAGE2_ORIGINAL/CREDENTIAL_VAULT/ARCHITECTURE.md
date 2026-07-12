# Credential Vault Architecture

**Document ID:** `SIXEYES-SEC-VAULT-001-LEGACY-CE6D14C9`
**Version:** `1.0.0-candidate.1`  
**Status:** `ARCHIVED — SUPERSEDED BY FROZEN RC1`
**Owner:** `Security and Platform`

---

## 1. Purpose

The Credential Vault stores and serves provider, AI, broker, news, storage, and infrastructure credentials without exposing plaintext beyond the restricted backend execution boundary.

---

## 2. Supported credential classes

- Market-data providers
- Historical-data providers
- Options/dealer providers
- News providers
- AI providers
- Broker connections
- Object storage
- Database administration
- Monitoring integrations
- Email/notification services

---

## 3. Storage model

Database records store:

```text
credential_id
credential_type
provider_id
account_id
display_name
encrypted_payload
encryption_version
key_reference
created_at
updated_at
rotated_at
revoked_at
status
last_tested_at
last_test_result
metadata_without_secrets
```

Plaintext secret values are never stored in ordinary provider/account tables.

---

## 4. Encryption model

Required:

- authenticated encryption,
- unique nonce per encryption operation,
- key separation,
- versioned encryption format,
- master key outside the database,
- rotation support,
- integrity failure detection.

The initial implementation may use AES-256-GCM or an equivalent authenticated-encryption primitive through a reviewed library.

The document does not authorize custom cryptography.

---

## 5. Secret lifecycle

```text
USER INPUT
→ VALIDATE SHAPE
→ OPTIONAL CONNECTION TEST
→ ENCRYPT
→ STORE VERSION
→ RETURN MASKED METADATA
```

Retrieval:

```text
AUTHORIZED SERVICE REQUEST
→ POLICY CHECK
→ DECRYPT IN MEMORY
→ USE IN RESTRICTED ADAPTER
→ ZERO/RELEASE TEMPORARY VALUE
→ AUDIT ACCESS WITHOUT SECRET
```

---

## 6. API behavior

Allowed:

```text
POST   /credentials
POST   /credentials/{id}/test
POST   /credentials/{id}/rotate
DELETE /credentials/{id}
GET    /credentials
GET    /credentials/{id}/metadata
```

Forbidden:

```text
GET /credentials/{id}/plaintext
```

Responses include only masked and non-secret metadata.

---

## 7. Browser boundary

The frontend must never receive:

- API keys,
- passwords,
- private certificates,
- bearer tokens,
- refresh tokens,
- raw secret JSON,
- decrypted connection strings.

The browser may receive:

- provider name,
- credential status,
- last-tested time,
- masked identifier,
- error category,
- capability result.

---

## 8. Logging and AI boundary

Secrets must be redacted before:

- logs,
- traces,
- metrics labels,
- event payloads,
- exceptions,
- support exports,
- ZIP archives,
- AI prompts,
- recommendation models,
- screenshots.

AI systems receive only capability and health metadata.

---

## 9. Authorization

Sensitive actions require explicit permissions:

- create credential,
- test credential,
- rotate credential,
- revoke credential,
- delete credential,
- assign credential to provider/account,
- reveal masked identifier,
- export non-secret metadata.

Even in personal-use mode, permissions remain explicit to preserve future safety.

---

## 10. Failure behavior

- Decryption failure: fail closed.
- Integrity failure: quarantine credential and alert.
- Connection test failure: keep old working version active unless user confirms replacement.
- Rotation failure: rollback to previous version.
- Missing credential: capability is unavailable, not silently degraded into false readiness.
- Provider authentication failure: adapter status becomes authentication failed.

---

## 11. Backup and recovery

Backups must preserve encrypted payloads and metadata.

Master keys are backed up separately under a secure operational procedure.

Recovery tests must prove that:

- encrypted records can be restored,
- revoked credentials remain revoked,
- version history is preserved,
- logs contain no secret material.

---

## 12. Audit events

```text
CredentialCreated
CredentialTestRequested
CredentialTestCompleted
CredentialRotated
CredentialRevoked
CredentialDeleted
CredentialAccessedByAdapter
CredentialIntegrityFailure
```

Audit payloads never contain secret values.
