# Funded Account Rule Profile

**Document ID:** `SIXEYES-FUNDED-RULES-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Profile identity

```text
rule_profile_id
account_id
provider
program
variant
stage
version
status
effective_from
effective_to
verified_at
reviewed_by
source_record_ids
overall_confidence
conflicts
unknown_critical_rules
warnings
supersedes_profile_id
```

## 2. Rule families

### Loss and drawdown

- daily loss amount or formula,
- maximum loss amount or formula,
- drawdown type,
- drawdown basis,
- intraday versus end-of-day update,
- realized/unrealized inclusion,
- high-water mark behavior,
- threshold floor or lock,
- breach timing,
- reset boundary.

### Position and exposure

- maximum contracts by product,
- mini/micro equivalence,
- total open contracts,
- pending-order treatment,
- scaling restrictions,
- simultaneous-position restrictions,
- correlated-account restrictions.

### Trading permissions

- allowed and prohibited instruments,
- allowed sessions,
- News restrictions,
- overnight holding,
- weekend holding,
- minimum/maximum trading days,
- inactivity,
- stop requirements,
- prohibited practices.

### Performance and payout

- profit target,
- consistency rule,
- best-day rule,
- payout-cycle requirements,
- payout buffer,
- minimum profitable days,
- stage-specific changes.

### Operational and behavioral rules

- platform restrictions,
- automation restrictions,
- device/IP rules where relevant,
- copy-trading restrictions,
- reset or activation terms,
- account-combination rules.

## 3. Drawdown types

```text
STATIC
TRAILING_INTRADAY_EQUITY
TRAILING_END_OF_DAY_EQUITY
TRAILING_REALIZED_BALANCE
TRAILING_BALANCE
HYBRID
PROVIDER_DEFINED
UNKNOWN
```

The exact algorithm is stored as typed configuration. The label alone is insufficient.

## 4. Rule field record

```text
rule_field_id
profile_id
rule_key
typed_value
unit
critical
source_record_ids
source_text_reference
source_date
confidence
verification_state
user_override
override_reason
effective_from
effective_to
```

## 5. Verification states

```text
AI_EXTRACTED
SOURCE_SUPPORTED
CONFLICTED
USER_EDITED
USER_VERIFIED
PROVIDER_CONFIRMED
OUTDATED
UNKNOWN
```

Critical rules must be `USER_VERIFIED` or `PROVIDER_CONFIRMED` before Account activation.

## 6. Unknown-rule policy

Unknown critical rule:

```text
decision = BLOCK or REVIEW_REQUIRED
```

Unknown values never default to permissive behavior.

## 7. Rule conflict

A conflict stores:

- competing values,
- source ranking,
- source dates,
- affected decisions,
- criticality,
- required reviewer action.

Critical unresolved conflict blocks activation.
