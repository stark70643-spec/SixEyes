# Research Reproducibility Package

Every important research result produces a sealed package:

```text
reproducibility_package_id
strategy_specification_id
genome_id
campaign_id
generation_id
backtest_run_ids
validation_result_id
dataset_manifest_ids
backtest_dataset_id
code_commit
container_or_environment_digest
dependency_lockfile_checksum
configuration_checksum
seed
formula_versions
feature_versions
calendar_version
roll_policy_version
cost_model_version
slippage_model_version
output_artifact_checksums
created_at
```

## Reproducibility levels

```text
FULL
DETERMINISTIC_WITH_FIXTURES
PARTIAL
NON_REPRODUCIBLE
```

Promotion requires the policy-approved minimum level.

## Model-assisted research

AI/model output requires:

- exact model route,
- provider/model version,
- prompt version,
- tool version,
- response fixture or deterministic replacement.

## Failure

A result that cannot be reproduced is preserved but cannot receive normal promotion.
