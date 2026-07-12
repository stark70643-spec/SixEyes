# Funded Account Architecture

**Document ID:** `SIXEYES-FUNDED-ACCOUNT-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Represent funded-provider programs and variants without hard-coding any provider's current rules.

## 2. Funded Account record

```text
funded_account_id
account_id
provider_name
program_name
variant_name
stage
nominal_account_size
currency
external_account_reference_masked
status
active_rule_profile_id
active_rule_profile_version
credential_reference
connection_status
user_risk_policy_id
created_at
updated_at
```

## 3. Stage

```text
EVALUATION
VERIFICATION
FUNDED
PERFORMANCE_ACCOUNT
LIVE_FUNDED
PAYOUT_REVIEW
SUSPENDED
CLOSED
OTHER
```

Provider-native stage names remain in metadata.

## 4. Activation workflow

```text
Create Account
→ Select provider/program/variant/stage
→ Research public rules
→ Produce source-backed candidate profile
→ Display conflicts and unknowns
→ User reviews and edits
→ User confirms profile
→ Profile becomes ACTIVE
→ Account may become ACTIVE
```

## 5. Change detection

```text
Meaningful change detected
→ existing active profile remains unchanged
→ candidate superseding profile is created
→ changed fields and sources are shown
→ user review is required
→ activation creates a new effective version
```

Rules never change silently.

## 6. Daily Account state

Store:

- provider trading date,
- starting balance,
- current balance,
- realized PnL,
- unrealized PnL when rule-relevant,
- high-water mark,
- daily loss threshold,
- daily loss remaining,
- drawdown threshold,
- drawdown remaining,
- confirmed Trades taken,
- Trades remaining,
- open contracts,
- total open risk,
- consistency state,
- payout-cycle state,
- breach state,
- source timestamps,
- freshness.

## 7. Provider neutrality

The deterministic engine evaluates typed rule fields and provider extensions.

Core code must not contain branches such as:

```text
if provider == "Provider X"
```

Provider-specific behavior belongs in versioned Rule Profiles or adapters.
