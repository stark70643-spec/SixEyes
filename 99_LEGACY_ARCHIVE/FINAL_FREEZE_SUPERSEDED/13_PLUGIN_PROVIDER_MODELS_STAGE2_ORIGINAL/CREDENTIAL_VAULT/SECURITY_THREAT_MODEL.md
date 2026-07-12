# Credential Vault Threat Model

**Document ID:** `SIXEYES-SEC-VAULT-THREAT-001-LEGACY-6AD71C95`
**Status:** `ARCHIVED — SUPERSEDED BY FROZEN RC1`

## Assets

- Provider API keys
- AI keys
- Broker credentials
- Storage credentials
- Master encryption key
- Account identifiers
- Session tokens
- Audit records

## Threats

- Database theft
- Browser compromise
- Log leakage
- Prompt leakage
- Malicious plugin
- Dependency compromise
- Backup exposure
- Insider misuse
- Session hijacking
- Secret replay
- Unauthorized rotation
- Misconfigured development environment

## Required controls

- authenticated encryption,
- secure cookies,
- CSRF protection where relevant,
- CSP,
- dependency pinning,
- secret redaction,
- plugin isolation,
- authorization checks,
- immutable audit,
- key rotation,
- rate limits,
- session expiry,
- environment separation,
- SBOM and dependency scanning,
- no plaintext backups,
- no credentials in `.env` except bootstrap key references.

## Non-goals

The Vault does not make an untrusted host safe.

If the host process is fully compromised while secrets are in memory, credentials may be exposed. Operational hardening remains required.
