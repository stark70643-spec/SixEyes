# Configuration and Dependency Injection

**Document ID:** `SIXEYES-CONFIG-DI-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Configuration classes

```text
BootstrapConfig
DatabaseConfig
RedisConfig
ObjectStorageConfig
EventTransportConfig
SecurityConfig
VaultConfig
ProviderConfig
AIModelConfig
HistoricalConfig
SignalConfig
RiskConfig
NewsConfig
ObservabilityConfig
```

## Secret boundary

Configuration stores secret references, not secret values.

Allowed bootstrap secrets:

- Vault master-key reference
- database bootstrap credential reference
- deployment identity reference

Provider and AI credentials are loaded from the Vault.

## Configuration precedence

```text
compiled defaults
→ environment profile
→ versioned configuration file
→ database configuration snapshot
→ approved runtime override
```

Every approved runtime override creates:

- a new immutable configuration version,
- validation result,
- audit event,
- rollback reference.

## Dependency injection

Use constructor injection for services and domain engines.

Global mutable service locators are prohibited.

Allowed shared interfaces include:

- Clock
- ID generator
- Database session factory
- Event publisher
- Audit writer
- Credential Vault
- Provider Registry
- Capability Registry
- Data Router
- AI Model Router
- Historical Data Manager
- Historical Data Creator
- Risk Engine
- Account Rule Engine

## Service scopes

```text
SINGLETON
REQUEST
JOB
TRANSACTION
SESSION
```

Scope must be explicit.

## Startup validation

Startup fails closed for:

- invalid configuration schema,
- missing database migration,
- unavailable Vault,
- incompatible plugin version,
- malformed routing policy.

Optional provider failure does not crash unrelated capabilities.
