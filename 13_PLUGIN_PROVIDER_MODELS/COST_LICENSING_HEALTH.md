# Integration Cost, Licensing, Entitlement, and Health

**Document ID:** `SIXEYES-INTEGRATION-COST-LICENSE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Cost record

```text
cost_record_id
provider_or_model
item
currency
billing_unit
one_time_cost
recurring_cost
variable_cost
exchange_fees
minimum_commitment
tax_excluded
effective_from
effective_to
source_reference
verified_at
confidence
status
notes
```

Status:

```text
VERIFIED
ESTIMATED
QUOTED
UNKNOWN
EXPIRED
```

## Licensing record

```text
license_record_id
provider_or_model
license_type
permitted_use
prohibited_use
storage_rights
derived_data_rights
redistribution_rights
commercial_use
user_classification
environment_scope
effective_from
effective_to
source_reference
review_status
```

## Entitlement record

```text
entitlement_id
plugin_instance_id
capability_id
market
exchange
status
verified_at
expires_at
reason_codes
```

## Health

Health remains capability-specific and integrates with Stage 12.

## No price fiction

The terminal must never present old, estimated, or forum-sourced prices as current verified vendor prices.

## Budget view

The Settings dashboard may show:

- verified monthly recurring,
- verified annual recurring,
- estimated variable cost,
- unknown items,
- expiring quotes,
- exchange fees,
- optional upgrades.

Unknown items remain visibly excluded from totals or shown as unknown.
