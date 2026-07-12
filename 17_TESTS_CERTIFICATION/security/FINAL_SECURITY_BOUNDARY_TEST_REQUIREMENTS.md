# Final Security Boundary Test Requirements

- credential plaintext never leaves Vault resolution boundary,
- external content cannot execute tools or directives,
- authorization is enforced at gateway and domain service,
- user-scoped Account/Trade data is isolated,
- audit cannot be disabled silently,
- restricted provider data cannot be exported,
- production/research environments are isolated,
- no order-routing endpoint, permission, topic or UI action exists,
- service identities use least privilege,
- backups and support bundles preserve secrecy and rights.
