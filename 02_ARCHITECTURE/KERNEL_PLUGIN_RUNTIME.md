# Kernel and Plugin Runtime Architecture

**Document ID:** `SIXEYES-ARCH-KERNEL-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Purpose

The Kernel provides deterministic startup, dependency registration, plugin discovery, lifecycle coordination, health aggregation, and graceful shutdown.

It contains no NQ/GC strategy logic.

## Kernel responsibilities

- load typed non-secret configuration,
- initialize logging and telemetry,
- initialize Credential Vault interface,
- initialize database/cache/event transport,
- discover plugin manifests,
- validate compatibility,
- resolve dependencies,
- register capabilities,
- initialize adapters,
- publish health,
- stop cleanly.

## Plugin manifest

Required fields:

```text
plugin_id
name
version
plugin_type
markets
capabilities
required_entitlements
credential_schema_reference
required_secret_references
license_flags
dependencies
optional_dependencies
fallback_role
health_contract
configuration_schema
minimum_platform_version
maximum_platform_version
```

## Plugin lifecycle

```text
DISCOVERED
VALIDATING
DISABLED
INITIALIZING
AUTHENTICATING
ENTITLEMENT_CHECK
READY
DEGRADED
STALE
FAILED
STOPPING
STOPPED
```

## Hard rules

- Plugin failure is isolated.
- Missing credentials do not crash unrelated systems.
- Missing entitlement prevents capability activation.
- Secrets are never stored in plugin manifests.
- Domain engines request capabilities, not plugin names.
- Provider fallbacks are explicit and auditable.
- Plugin code cannot modify architecture or risk rules.
