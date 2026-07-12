# SixEyes Integrations, AI Models, and Settings Architecture

**Document ID:** `SIXEYES-INTEGRATIONS-MODELS-SETTINGS-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
**Owner:** `Integrations, Models, and Settings`

---

## 1. Purpose

This domain provides a governed Settings Control Center for:

- plugin and provider discovery,
- capability registration,
- credentials and connection setup,
- provider/model health,
- licensing and entitlement status,
- cost metadata,
- pros, cons, and operational constraints,
- capability-based routing,
- AI model setup and routing,
- free-tier recommendation AI,
- future provider/model recommendations,
- direct credential entry through the Credential Vault.

It does not expose credential plaintext to other domains.

---

## 2. Canonical structure

```text
INTEGRATIONS, MODELS, AND SETTINGS
├── Settings Control Center
├── Capability Registry
├── Plugin Registry
├── Provider Profiles
├── AI Model Registry
├── Credential Vault
├── Capability Router
├── Model Router
└── Recommendation AI
```

---

## 3. Permanent distinctions

```text
Plugin ≠ capability
Provider ≠ plugin instance
Credential ≠ connection
Connected ≠ healthy
Healthy ≠ entitled
Entitled ≠ licensed for storage
Available ≠ selected
Selected ≠ active route
AI model ≠ God Engine
Recommendation ≠ automatic change
Free tier ≠ zero operational risk
Cost estimate ≠ binding vendor price
```

---

## 4. Provider-neutral principle

Consumers request capabilities, not brands.

Examples:

```text
LIVE_FUTURES_TICKS
LIVE_FUTURES_DEPTH
HISTORICAL_TICK_DATA
OPTIONS_CHAIN
OPTIONS_OPEN_INTEREST
OPTIONS_GEX
OPTIONS_FLOW
NEWS_GLOBAL
NEWS_OFFICIAL
BROKER_ACCOUNT_READ
AI_STRUCTURED_EXTRACTION
AI_SUMMARIZATION
AI_RECOMMENDATION
```

The router chooses an approved provider/model route.

---

## 5. Settings sections

```text
Plugins
AI Models
Credentials
Routing
Capabilities
Licensing
Costs
Health
Recommendations
Audit
```

Each section exposes current state, source of truth, warnings, and last verification time.

---

## 6. Direct credential entry

The terminal may accept credentials directly in Settings.

The frontend sends them only to the Credential Vault service.

The terminal never re-displays the secret after save.

Downstream systems receive only:

```text
credential_reference
credential_scope
credential_status
```

---

## 7. Provider and model lifecycle

```text
DISCOVERED
UNVERIFIED
REVIEWING
CONFIGURED
ACTIVE
DEGRADED
PAUSED
BLOCKED
DISABLED
REVOKED
ARCHIVED
```

An integration cannot become ACTIVE until required validation and entitlement checks pass.

---

## 8. Cost and licensing

Every profile stores:

- currency,
- billing period,
- setup fees,
- recurring fees,
- variable usage,
- exchange/data entitlements,
- storage rights,
- redistribution rights,
- commercial-use restrictions,
- source and verification date,
- confidence,
- unknowns.

Unknown cost or licensing fields remain unknown.

---

## 9. Recommendation boundary

Recommendation AI may:

- compare available plugins/models,
- explain pros and cons,
- identify missing capabilities,
- suggest lower-cost routes,
- suggest future upgrades,
- detect inactive required components.

It may not:

- purchase,
- activate paid services,
- switch production routes,
- save credentials,
- change Risk, Account, News, or God policies,
- install unreviewed code.

---

## 10. Hard security boundary

Credentials, secrets, tokens, certificates, and private keys:

- remain encrypted,
- are never included in prompts,
- are never stored in provider/model profiles,
- are never logged in plaintext,
- are never included in exports,
- are access-controlled by scope.

---

## 11. Audit

Every configuration action records:

- actor,
- prior state,
- new state,
- target profile,
- credential reference,
- route impact,
- validation result,
- time,
- request and correlation IDs,
- audit reference.
