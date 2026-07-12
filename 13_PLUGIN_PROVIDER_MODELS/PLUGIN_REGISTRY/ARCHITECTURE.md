# Plugin and Provider Registry

**Document ID:** `SIXEYES-PLUGIN-REGISTRY-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Distinctions

```text
Provider Profile
→ describes company/service option

Plugin Definition
→ describes adapter software

Plugin Instance
→ configured installation/connection

Capability Route
→ selected use of one Plugin Instance
```

## 2. Plugin definition

```text
plugin_definition_id
name
vendor_or_project
category
adapter_version
integration_modes
capability_claims
supported_markets
supported_environments
credential_schema_id
configuration_schema_id
health_checks
entitlement_checks
license_metadata
cost_metadata
pros
cons
limitations
security_review_status
verification_status
source_references
```

## 3. Plugin instance

```text
plugin_instance_id
plugin_definition_id
display_name
environment
status
credential_reference
configuration_reference
capability_statuses
health_state
entitlement_state
licensing_state
cost_state
activated_at
last_verified_at
warnings
```

## 4. Integration modes

```text
LOCAL_SDK
REMOTE_API
WEBSOCKET
FIX
NATIVE_GATEWAY
SELF_HOSTED
FILE_IMPORT
WEBHOOK
RSS
BROKER_READ_ONLY
CUSTOM_ADAPTER
UNKNOWN
```

## 5. Activation gate

Required:

- adapter verified,
- configuration valid,
- credentials valid,
- entitlement valid,
- license acceptable,
- security review passed,
- capability tests passed,
- health current,
- no blocking runtime directive.

## 6. Pros and cons

Pros and cons are structured, sourced, dated, and scoped.

They may cover:

- latency,
- coverage,
- historical depth,
- options quality,
- integration complexity,
- licensing,
- cost,
- support,
- reliability,
- self-hosting,
- replay suitability.

## 7. Vendor lock-in

Every plugin definition records:

- export options,
- canonical storage compatibility,
- migration difficulty,
- proprietary dependencies,
- fallback alternatives.
