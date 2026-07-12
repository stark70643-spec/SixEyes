# Plugin, Provider, AI Model, and Credential Contracts

## Integration chain

```text
Plugin Registry
→ Provider / AI Provider Registry
→ Capability Registry
→ Credential Vault
→ Adapter
→ Health Monitor
→ Data Router / AI Model Router
→ Engine consumer
```

## Credential Vault

- Terminal-managed entry
- TLS in transit
- Authenticated encryption at rest
- Backend-only decryption
- Secret references in databases
- Masked responses
- Versioning and rotation
- Test-before-save where supported
- Immutable credential audit
- No secrets in browser storage, logs, exports, ZIPs, AI prompts, or recommendation services

## Provider management

Track:

- Capabilities
- API rights
- Exchange entitlements
- Pricing status
- Subscription and renewal
- Storage/export/research/retention rights
- Latency and health
- Primary/fallback role
- Procurement and recommendation status

## AI models

Route by capability:

- Reasoning
- Fast
- Coding
- Research
- Embedding
- Vision
- Local

The Free-Tier Recommendation AI and Funded Account Rules AI are separate limited roles.

AI cannot purchase services, silently switch providers/models, alter risk rules, or access secrets.
