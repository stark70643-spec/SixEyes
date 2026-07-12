# Dependency Rules

- Frontend contains no trading or risk logic.
- API routers remain thin.
- Domain engines do not depend on provider SDKs.
- Credentials are accessed only through restricted Vault interfaces.
- Events are primary for asynchronous integration; stable synchronous interfaces are allowed for transactional validation and queries.
- Hard risk/account/security/license decisions are deterministic.
