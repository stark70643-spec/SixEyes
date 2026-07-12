# Credential Vault Security Test Requirements

Required future tests:

- secrets encrypted at rest,
- secrets protected in transit,
- no plaintext in logs,
- no plaintext in exceptions,
- no plaintext in telemetry,
- no plaintext in AI prompts,
- no plaintext in exports or ZIPs,
- no secret redisplay,
- adapter resolution is scoped and short-lived,
- revocation immediately blocks dependent use,
- rotation overlap follows policy,
- support bundles contain metadata only,
- unauthorized frontend/backend service cannot resolve secrets.
