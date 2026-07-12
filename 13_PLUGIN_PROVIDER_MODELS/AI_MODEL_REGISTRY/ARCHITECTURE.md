# AI Model Registry and Control

**Document ID:** `SIXEYES-AI-MODEL-REGISTRY-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Manage approved AI providers, models, capabilities, privacy, costs, credentials, health, and routing.

## 2. Model profile

```text
model_profile_id
provider
model_family
model_name
model_version
deployment_type
capabilities
status
credential_schema_id
credential_reference
endpoint_reference
structured_output_support
tool_support
context_limit
output_limit
rate_limits
privacy_policy
retention_policy
training_use_policy
region
latency_class
cost_metadata
free_tier_metadata
pros
cons
limitations
health_checks
verification_status
source_references
```

## 3. Deployment types

```text
HOSTED_API
LOCAL_MODEL
SELF_HOSTED_MODEL
MANAGED_CLOUD
BROWSER_LOCAL
DISABLED
```

## 4. AI roles

```text
FUNDED_RULES_RESEARCH
PLUGIN_RECOMMENDATION
MODEL_RECOMMENDATION
SETTINGS_SUMMARY
NEWS_SUMMARY
SIGNAL_EXPLANATION
TRADE_JOURNAL_SUMMARY
DOCUMENT_EXTRACTION
CLASSIFICATION
EMBEDDING
RERANKING
```

The God Engine itself is not an AI role.

## 5. Status

```text
UNCONFIGURED
CREDENTIAL_MISSING
CONFIGURED
ACTIVE
DEGRADED
RATE_LIMITED
PAUSED
BLOCKED
DISABLED
REVOKED
UNKNOWN
```

## 6. Privacy

Every model route declares whether prompts may contain:

- public data,
- market data,
- Account metadata,
- Trade metadata,
- journal text,
- private documents,
- personally identifying information.

Credentials are never allowed.

## 7. Free-tier model

A free-tier model may serve recommendation and settings-summary roles when:

- terms permit intended use,
- rate limits are acceptable,
- privacy is acceptable,
- structured output is validated,
- health is current.

Free-tier exhaustion cannot block deterministic Settings operation.

## 8. Model change

Changing provider/model in production requires:

- compatibility validation,
- schema tests,
- privacy review,
- cost review,
- approval,
- rollout and rollback plan.

## 9. No silent fallback

Fallback model use is visible and versioned.

A lower-quality fallback cannot be used for a critical role unless policy explicitly allows it.
