# Dataset Identity and Time Semantics

## Futures identity

Primary:

```text
exchange + product + actual contract
```

Derived continuous series:

```text
root + roll_policy_version
```

Continuous symbols never replace actual contracts.

## Time fields

Potential fields:

```text
exchange_time
provider_time
source_publication_time
first_seen_time
ingestion_time
capture_time
normalization_time
decision_time
effective_time
recorded_time
```

Each field has explicit semantics.

## Time precision

Store:

- value,
- timezone,
- precision,
- uncertainty,
- source.

## Trading date

Trading date is derived using versioned exchange calendar and session policy.

## Ordering

Preferred ordering:

1. exchange sequence,
2. exchange time,
3. provider sequence,
4. provider time,
5. ingestion order.

The selected policy is stored in the dataset manifest.
