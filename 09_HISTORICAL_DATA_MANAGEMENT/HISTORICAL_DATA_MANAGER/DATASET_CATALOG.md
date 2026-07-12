# Historical Dataset Catalog

Every catalog entry includes:

```text
dataset_id
name
dataset_family
layer
source_class
provider_ids
instrument
actual contracts
continuous_symbol
data_type
timeframe
start_time
end_time
timezone
record_count
partition_count
manifest_id
lineage_manifest_id
quality_report_id
quality_score
quality_state
gap_count
duplicate_count
schema_version
adapter_versions
compiler_version
formula_versions
roll_policy_version
calendar_version
rights_profile_id
retention_policy_id
readiness_state
storage_locations
created_at
updated_at
supersedes_dataset_id
```

## Catalog query dimensions

- dataset family,
- layer,
- source,
- provider,
- instrument,
- contract,
- date range,
- data type,
- quality,
- readiness,
- rights,
- compiler version,
- Strategy/Campaign reference.

## Catalog rule

A storage path alone is not a dataset.

A dataset becomes discoverable only after manifest and catalog registration.
