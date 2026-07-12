# Account Credential Boundary Test Requirements

Required future executable tests:

- Account GET responses never include secret payloads,
- Account logs never include credentials,
- Funded Rules AI prompts contain no credentials,
- Broker error messages are redacted,
- credential references require backend authorization,
- revoked credentials disable the related capability,
- Account export contains only masked identity,
- support bundles contain no private token or full external Account number.
