# Settings Plugin and AI Model Control Center

**Document ID:** `SIXEYES-SETTINGS-CONTROL-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Primary sections

```text
OVERVIEW
PLUGINS
AI MODELS
CREDENTIALS
CAPABILITIES
ROUTING
LICENSING
COSTS
HEALTH
RECOMMENDATIONS
AUDIT
```

## 2. Overview

Show:

- configured plugins,
- active providers,
- configured AI models,
- missing required capabilities,
- degraded capabilities,
- entitlement problems,
- licensing warnings,
- expiring credentials,
- estimated recurring cost,
- recommendation AI status.

## 3. Plugin page

For every plugin/provider option show:

- name,
- category,
- capabilities,
- integration mode,
- active/inactive status,
- configuration status,
- health,
- entitlement state,
- licensing state,
- credential state,
- cost state,
- pros,
- cons,
- limitations,
- data rights,
- last verified,
- route usage,
- alternatives.

## 4. AI Model page

For every model show:

- provider,
- model family,
- model name/version,
- capabilities,
- free/paid class,
- active/inactive,
- credential state,
- health,
- rate limits,
- context limits,
- structured-output support,
- privacy settings,
- retention settings,
- cost metadata,
- pros and cons,
- route usage.

## 5. Credential setup

Supported credential-field types:

```text
API_KEY
API_SECRET
USERNAME
PASSWORD
TOKEN
REFRESH_TOKEN
CLIENT_ID
CLIENT_SECRET
CERTIFICATE
PRIVATE_KEY
ACCOUNT_REFERENCE
ENDPOINT
CUSTOM_SECRET
```

The schema defines fields; values are stored only in Credential Vault.

## 6. Validation actions

```text
SAVE_CREDENTIAL
TEST_AUTHENTICATION
TEST_CAPABILITY
VERIFY_ENTITLEMENT
VERIFY_LICENSE
RUN_HEALTH_CHECK
ACTIVATE
PAUSE
DISABLE
ROTATE_CREDENTIAL
REVOKE_CREDENTIAL
```

Activation is blocked when required validation fails.

## 7. Future suggestions

Recommendations show:

- missing capability,
- current route,
- suggested plugin/model,
- expected benefit,
- drawbacks,
- cost class,
- license uncertainty,
- migration impact,
- evidence,
- confidence,
- review status.

## 8. Free-tier AI status

A configured free-tier or low-cost recommendation model displays:

```text
ACTIVE
INACTIVE
DEGRADED
RATE_LIMITED
UNAVAILABLE
CREDENTIAL_MISSING
```

The absence of Recommendation AI does not disable deterministic Settings functions.

## 9. No destructive action

Disabling an integration preserves profile, history, and audit.

Credential deletion uses revocation and secure deletion policy.
