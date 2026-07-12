# Credential Vault Architecture

**Document ID:** `SIXEYES-CREDENTIAL-VAULT-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Accept, encrypt, scope, validate, rotate, revoke, and reference plugin/model credentials.

## 2. Credential record

```text
credential_reference
owner_scope
provider_or_model
credential_type
secret_field_names
encryption_key_reference
status
created_at
rotated_at
expires_at
last_validated_at
validation_state
allowed_capabilities
allowed_environments
metadata
```

Secret values are excluded from the record returned to ordinary services.

## 3. Status

```text
PENDING
ACTIVE
VALID
INVALID
EXPIRED
ROTATION_REQUIRED
REVOKED
DELETED
UNKNOWN
```

## 4. Save workflow

```text
frontend secure form
→ authenticated Vault request
→ schema validation
→ encryption
→ secure storage
→ secret value removed from application memory
→ credential reference returned
→ optional connection test
→ audit record
```

## 5. Display

The terminal may show:

- credential type,
- masked hint,
- status,
- created/rotated/expiry dates,
- last validation,
- capability scope.

It never shows the original secret.

## 6. Access

Only approved backend adapters can resolve secrets.

Resolution is:

- short-lived,
- capability-scoped,
- environment-scoped,
- audited,
- never returned to frontend.

## 7. Rotation

Rotation creates a new secret version.

The old version remains valid only during an approved overlap window.

## 8. Revocation

Revocation:

- disables dependent plugin/model capability,
- updates health and routing,
- triggers audit,
- does not delete historical configuration.

## 9. Prompt protection

No AI prompt may contain credential plaintext, even for debugging.

## 10. Import/export

Credentials are excluded from repository ZIPs, exports, backups without dedicated secret handling, and support bundles.
