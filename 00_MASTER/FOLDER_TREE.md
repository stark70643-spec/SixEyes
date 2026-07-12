# SixEyes v3 Folder Tree — Frozen RC1

```text
SixEyes_v3/
├── .env.example
├── .gitignore
├── .pytest_cache/
│   ├── .gitignore
│   ├── CACHEDIR.TAG
│   ├── README.md
│   ├── v/
│   │   ├── cache/
│   │   │   ├── nodeids
├── 00_MASTER/
│   ├── BUILD_HANDOFF_INDEX.md
│   ├── DOCUMENT_STATUS_REGISTRY.md
│   ├── ENGINEERING_GOVERNANCE.md
│   ├── FINAL_CANONICAL_ACCEPTANCE.md
│   ├── FINAL_RELEASE/
│   │   ├── FINAL_FREEZE_CERTIFICATE.md
│   │   ├── FINAL_GLOBAL_AUDIT.md
│   │   ├── FREEZE_REVIEW.md
│   │   ├── FROZEN_DOCUMENT_MANIFEST.csv
│   │   ├── FROZEN_DOCUMENT_MANIFEST.json
│   │   ├── RELEASE_CANDIDATE_FILE_MANIFEST.csv
│   │   ├── RELEASE_CANDIDATE_FILE_MANIFEST.json
│   │   ├── RELEASE_CANDIDATE_MANIFEST.md
│   │   ├── WARNING_RESOLUTION_REPORT.md
│   ├── FOLDER_TREE.md
│   ├── FREEZE_REGISTRY.md
│   ├── MASTER_ARCHITECTURE_INDEX.md
│   ├── PLATFORM_READINESS_ACCEPTANCE.md
│   ├── PROJECT_CONSTITUTION.md
│   ├── SCAFFOLD_MANIFEST.csv
│   ├── SCAFFOLD_MANIFEST.json
│   ├── TERMINOLOGY.md
│   ├── VERSIONING_RELEASE_DOCUMENTATION.md
├── 01_PROJECT/
│   ├── NON_EXECUTION_BOUNDARY.md
│   ├── PURPOSE_SCOPE.md
│   ├── README.md
├── 02_ARCHITECTURE/
│   ├── CORE_TYPED_CONTRACTS.md
│   ├── DEPENDENCY_RULES.md
│   ├── END_TO_END_DEPENDENCY_GRAPH.md
│   ├── EVENT_TOPOLOGY.md
│   ├── INTERFACE_CONTRACTS_INDEX.md
│   ├── KERNEL_PLUGIN_RUNTIME.md
│   ├── README.md
│   ├── REPOSITORY_TOPOLOGY.md
│   ├── SERVICE_BOUNDARIES.md
│   ├── SYSTEM_CONTEXT_AND_DATA_FLOWS.md
│   ├── schemas/
│   │   ├── canonical_event_envelope.schema.json
│   │   ├── core_contracts.schema.json
│   │   ├── deployment_unit.schema.json
│   │   ├── page_contract.schema.json
│   │   ├── service_definition.schema.json
│   │   ├── system_readiness_report.schema.json
├── 03_SIGNAL_AND_TRADE/
│   ├── ACTIVATION/
│   │   ├── ACTIVATION_GATEWAY.md
│   ├── ARCHITECTURE.md
│   ├── EXECUTION_ADVISORY/
│   │   ├── README.md
│   ├── FIRED_SIGNAL_CONTRACT.md
│   ├── OUTCOMES/
│   │   ├── THEORETICAL_SIGNAL_OUTCOME.md
│   ├── README.md
│   ├── SIGNAL_CANDIDATE_PIPELINE.md
│   ├── SIGNAL_EVENTS.md
│   ├── SIGNAL_LIFECYCLE_EXPIRY.md
│   ├── SIGNAL_QA/
│   │   ├── ARCHITECTURE.md
│   ├── SIGNAL_TO_TRADE_WORKFLOW.md
│   ├── TRADE_FILL_PNL.md
│   ├── TRADE_MANAGEMENT/
│   │   ├── ARCHITECTURE.md
│   │   ├── CORRECTIONS_AND_AUDIT.md
│   │   ├── FILLS_AND_PARTIAL_EXITS.md
│   │   ├── JOURNAL/
│   │   │   ├── ARCHITECTURE.md
│   │   ├── PNL_AND_COST_ACCOUNTING.md
│   │   ├── REPORTING/
│   │   │   ├── ARCHITECTURE.md
│   │   ├── SIGNAL_TRADE_COMPARISON.md
│   │   ├── TRADE_CONFIRMATION_WORKFLOW.md
│   │   ├── TRADE_CONTRACT.md
│   │   ├── TRADE_EVENTS.md
│   │   ├── TRADE_LIFECYCLE.md
│   │   ├── schemas/
│   │   │   ├── signal_trade_comparison.schema.json
│   │   │   ├── trade.schema.json
│   │   │   ├── trade_confirmation_request.schema.json
│   │   │   ├── trade_correction.schema.json
│   │   │   ├── trade_fill.schema.json
│   │   │   ├── trade_journal_entry.schema.json
│   │   │   ├── trade_lifecycle_snapshot.schema.json
│   │   │   ├── trade_pnl_snapshot.schema.json
│   │   │   ├── trade_report.schema.json
│   ├── USER_ACTIONS_WATCH_IGNORE.md
│   ├── schemas/
│   │   ├── fired_signal.schema.json
│   │   ├── signal_activation_decision.schema.json
│   │   ├── signal_candidate.schema.json
│   │   ├── signal_lifecycle_snapshot.schema.json
│   │   ├── signal_qa_result.schema.json
│   │   ├── signal_user_action.schema.json
│   │   ├── theoretical_signal_outcome.schema.json
├── 04_RISK_AND_ACCOUNTS/
│   ├── ACCOUNTS_RISK_EVENTS.md
│   ├── ACCOUNT_AWARE_SIGNAL_VALIDATION.md
│   ├── ACCOUNT_MANAGEMENT.md
│   ├── ACCOUNT_RULE_ENGINE/
│   │   ├── ARCHITECTURE.md
│   │   ├── schemas/
│   │   │   ├── account_rule_decision.schema.json
│   ├── ARCHITECTURE.md
│   ├── BROKER_ACCOUNTS/
│   │   ├── ARCHITECTURE.md
│   │   ├── schemas/
│   │   │   ├── broker_account.schema.json
│   ├── BROKER_ACCOUNTS.md
│   ├── DAILY_GOVERNOR/
│   │   ├── ARCHITECTURE.md
│   │   ├── schemas/
│   │   │   ├── daily_account_state.schema.json
│   ├── DETERMINISTIC_RISK.md
│   ├── FUNDED_ACCOUNTS/
│   │   ├── ARCHITECTURE.md
│   │   ├── FUNDED_RULES_AI.md
│   │   ├── RULE_PROFILE.md
│   │   ├── schemas/
│   │   │   ├── funded_rule_profile.schema.json
│   │   │   ├── funded_rules_ai_result.schema.json
│   ├── FUNDED_ACCOUNTS.md
│   ├── README.md
│   ├── RISK_ENGINE/
│   │   ├── ARCHITECTURE.md
│   │   ├── POSITION_SIZING.md
│   │   ├── USER_RISK_POLICY.md
│   │   ├── schemas/
│   │   │   ├── position_proposal.schema.json
│   │   │   ├── user_risk_policy.schema.json
├── 05_GOD_GOVERNANCE_RUNTIME/
│   ├── ARCHITECTURE.md
│   ├── GOD_ENGINE/
│   │   ├── ARCHITECTURE.md
│   │   ├── AUTHORITY.md
│   │   ├── CONFLICT_ARBITRATION.md
│   │   ├── DECISION_EXPLAINABILITY.md
│   │   ├── ENGINE_HEALTH_SCORING.md
│   │   ├── EVIDENCE_TRUST_MODEL.md
│   │   ├── EVOLUTION_RECOMMENDATIONS.md
│   │   ├── FINAL_ACTIVATION_GOVERNANCE.md
│   │   ├── schemas/
│   │   │   ├── conflict_arbitration.schema.json
│   │   │   ├── engine_health_snapshot.schema.json
│   │   │   ├── evidence_trust_assessment.schema.json
│   │   │   ├── evolution_recommendation.schema.json
│   │   │   ├── god_decision.schema.json
│   ├── GOD_GOVERNANCE_EVENTS.md
│   ├── GOVERNANCE/
│   │   ├── APPROVAL_WORKFLOW.md
│   │   ├── AUTHORITY.md
│   │   ├── CHANGE_CONTROL.md
│   │   ├── HUMAN_OVERRIDE_POLICY.md
│   │   ├── POLICY_REGISTRY.md
│   │   ├── schemas/
│   │   │   ├── governance_approval.schema.json
│   │   │   ├── governance_policy.schema.json
│   ├── README.md
│   ├── RUNTIME_CONTROL/
│   │   ├── DEGRADED_MODES.md
│   │   ├── DRIFT_AND_FAILURE_MONITORING.md
│   │   ├── KILL_SWITCHES.md
│   │   ├── ROLLBACK_AND_RECOVERY.md
│   │   ├── STATES.md
│   │   ├── schemas/
│   │   │   ├── drift_alert.schema.json
│   │   │   ├── runtime_directive.schema.json
├── 06_MARKET_INTELLIGENCE_MIP/
│   ├── ARCHITECTURE.md
│   ├── EVIDENCE_QUALITY_PROPAGATION.md
│   ├── FAILURE_MEMORY/
│   │   ├── ARCHITECTURE.md
│   │   ├── schemas/
│   │   │   ├── failure_memory.schema.json
│   ├── INSTITUTIONAL_INTELLIGENCE/
│   │   ├── ARCHITECTURE.md
│   │   ├── schemas/
│   │   │   ├── institutional_assessment.schema.json
│   ├── INTEGRATION/
│   │   ├── INTEGRATION_CLOSURE.md
│   │   ├── ORCHESTRATION_CONTRACT.md
│   ├── MARKET_CONTEXT/
│   │   ├── ARCHITECTURE.md
│   │   ├── schemas/
│   │   │   ├── market_context.schema.json
│   ├── MARKET_DNA/
│   │   ├── ARCHITECTURE.md
│   │   ├── schemas/
│   │   │   ├── market_dna.schema.json
│   ├── MARKET_KNOWLEDGE_GRAPH/
│   │   ├── ARCHITECTURE.md
│   │   ├── schemas/
│   │   │   ├── knowledge_graph.schema.json
│   ├── MARKET_MEMORY/
│   │   ├── ARCHITECTURE.md
│   │   ├── schemas/
│   │   │   ├── market_memory.schema.json
│   ├── MARKET_STATE/
│   │   ├── ARCHITECTURE.md
│   │   ├── schemas/
│   │   │   ├── market_state.schema.json
│   ├── MIP_EVENTS.md
│   ├── README.md
│   ├── schemas/
│   │   ├── evidence_envelope.schema.json
├── 07_OPTIONS_DEALER/
│   ├── ARCHITECTURE.md
│   ├── CHAIN_NORMALIZATION.md
│   ├── DEALER_LEVELS.md
│   ├── DEALER_POSITION_ASSUMPTIONS.md
│   ├── FRESHNESS_QUALITY_DEGRADED.md
│   ├── GEX_DEX_VANNA_CHARM.md
│   ├── GREEKS_AND_IV.md
│   ├── OPTIONS_EVENTS.md
│   ├── OPTIONS_FLOW.md
│   ├── OPTIONS_REGIME_ENGINE.md
│   ├── OPTION_CONTRACT_REGISTRY.md
│   ├── README.md
│   ├── REPLAY_AND_HISTORICAL.md
│   ├── SOURCE_AND_METHODOLOGY_CLASSIFICATION.md
│   ├── ZERO_DTE_AND_EXPIRY_RISK.md
│   ├── schemas/
│   │   ├── dealer_assessment.schema.json
│   │   ├── option_analytics_snapshot.schema.json
│   │   ├── option_chain_snapshot.schema.json
│   │   ├── option_contract.schema.json
│   │   ├── options_methodology.schema.json
├── 08_NEWS_INTELLIGENCE/
│   ├── ARCHITECTURE.md
│   ├── INGESTION/
│   │   ├── INGESTION_PIPELINE.md
│   ├── NEWS_EVENTS.md
│   ├── NEWS_RISK.md
│   ├── NORMALIZATION/
│   │   ├── DEDUPLICATION_AND_CLUSTERING.md
│   │   ├── EVENT_NORMALIZATION.md
│   ├── README.md
│   ├── REPLAY/
│   │   ├── HISTORICAL_AND_REPLAY.md
│   ├── RISK/
│   │   ├── BREAKING_NEWS_ENGINE.md
│   │   ├── MARKET_RELEVANCE.md
│   │   ├── NEWS_RISK_ENGINE.md
│   │   ├── SCHEDULED_EVENT_WINDOWS.md
│   ├── SIGNAL_NEWS_PAYLOAD.md
│   ├── SOURCES/
│   │   ├── OFFICIAL_SOURCE_CONNECTORS.md
│   │   ├── SOURCE_REGISTRY.md
│   ├── SOURCE_CONFIDENCE_AND_CONFLICT.md
│   ├── WORLD_MONITOR_PLUGIN.md
│   ├── schemas/
│   │   ├── market_relevance.schema.json
│   │   ├── news_cluster.schema.json
│   │   ├── news_risk_assessment.schema.json
│   │   ├── news_source.schema.json
│   │   ├── normalized_news_event.schema.json
│   │   ├── raw_news_item.schema.json
│   │   ├── signal_news_payload.schema.json
│   │   ├── world_monitor_adapter.schema.json
├── 09_HISTORICAL_DATA_MANAGEMENT/
│   ├── ARCHITECTURE.md
│   ├── CANONICAL_DATASETS/
│   │   ├── CANONICAL_DATASET_CATALOG.md
│   │   ├── DATASET_IDENTITY_AND_TIME.md
│   ├── COMPACTION_RETENTION/
│   │   ├── COMPACTION.md
│   │   ├── RETENTION_AND_ARCHIVAL.md
│   ├── COMPILERS/
│   │   ├── JOB_ARCHITECTURE.md
│   │   ├── RAW_TO_COMPILED_PIPELINE.md
│   ├── DATA_LAYER_MODEL.md
│   ├── DATA_QUALITY_REPAIR/
│   │   ├── DATA_QUALITY_FRAMEWORK.md
│   │   ├── GAP_AND_REPAIR_POLICY.md
│   │   ├── schemas/
│   │   │   ├── data_quality_report.schema.json
│   ├── HISTORICAL_DATA_CREATOR/
│   │   ├── ARCHITECTURE.md
│   │   ├── CAPTURE_EVENT_CONTRACT.md
│   │   ├── README.md
│   │   ├── schemas/
│   │   │   ├── capture_event.schema.json
│   ├── HISTORICAL_DATA_MANAGER/
│   │   ├── ARCHITECTURE.md
│   │   ├── DATASET_CATALOG.md
│   │   ├── README.md
│   │   ├── schemas/
│   │   │   ├── historical_dataset.schema.json
│   ├── HISTORICAL_EVENTS.md
│   ├── LIVE_CAPTURE/
│   │   ├── LIVE_TO_HISTORICAL_PIPELINE.md
│   ├── MANIFESTS_LINEAGE/
│   │   ├── DATASET_MANIFEST.md
│   │   ├── LINEAGE.md
│   ├── PARTITION_STRATEGY.md
│   ├── RAW_EVENT_STORE/
│   │   ├── STORAGE_AND_PARTITIONING.md
│   ├── README.md
│   ├── REPLAY_BACKTEST_DATASETS/
│   │   ├── BACKTEST_DATASET_CONTRACT.md
│   │   ├── REPLAY_CONTRACT.md
│   ├── schemas/
│   │   ├── capture_checkpoint.schema.json
│   │   ├── compaction_job.schema.json
│   │   ├── data_quality_report_v2.schema.json
│   │   ├── dataset_manifest.schema.json
│   │   ├── lineage_manifest.schema.json
│   │   ├── partition_manifest.schema.json
│   │   ├── replay_bundle.schema.json
│   │   ├── retention_decision.schema.json
├── 10_STRATEGY_GENOME_RESEARCH/
│   ├── ARCHITECTURE.md
│   ├── BACKTEST_VALIDATION/
│   │   ├── ARCHITECTURE.md
│   │   ├── FITNESS_AND_SELECTION.md
│   │   ├── SURVIVABILITY_FRAMEWORK.md
│   │   ├── VALIDATION_GATEWAY.md
│   │   ├── VALIDATION_SCORECARD.md
│   │   ├── schemas/
│   │   │   ├── backtest_run.schema.json
│   │   │   ├── reproducibility_package.schema.json
│   │   │   ├── validation_result.schema.json
│   ├── CAMPAIGN_ORCHESTRATION/
│   │   ├── ARCHITECTURE.md
│   │   ├── GENERATION_LIFECYCLE_DETAILED.md
│   │   ├── schemas/
│   │   │   ├── campaign.schema.json
│   │   │   ├── generation.schema.json
│   ├── FAILURE_MEMORY/
│   │   ├── ARCHITECTURE.md
│   │   ├── schemas/
│   │   │   ├── failure_memory_record.schema.json
│   ├── GENOME_DECK/
│   │   ├── ARCHITECTURE.md
│   │   ├── GALAXY_LAYOUT_MODEL.md
│   │   ├── schemas/
│   │   │   ├── genome_deck_node.schema.json
│   │   │   ├── genome_deck_snapshot.schema.json
│   ├── GENOME_SYSTEM/
│   │   ├── ARCHITECTURE.md
│   │   ├── GENOME_IDENTITY_DETAILED.md
│   │   ├── GENOME_LINEAGE.md
│   │   ├── MUTATION_AND_CROSSOVER.md
│   │   ├── schemas/
│   │   │   ├── genome.schema.json
│   ├── PROMOTION_DECAY_RETIREMENT/
│   │   ├── ALPHA_DECAY_AND_SURVIVABILITY.md
│   │   ├── PROMOTION_GOVERNANCE.md
│   │   ├── RETIREMENT.md
│   │   ├── schemas/
│   │   │   ├── decay_assessment.schema.json
│   │   │   ├── promotion_decision.schema.json
│   ├── README.md
│   ├── REPRODUCIBILITY.md
│   ├── RESEARCH_EVENTS.md
│   ├── STRATEGY_REGISTRY/
│   │   ├── ARCHITECTURE.md
│   │   ├── STRATEGY_SPECIFICATION_DETAILED.md
│   │   ├── schemas/
│   │   │   ├── strategy_specification.schema.json
│   ├── STRATEGY_VAULT/
│   │   ├── ARCHITECTURE.md
│   │   ├── schemas/
│   │   │   ├── vault_entry.schema.json
├── 11_ALPHA_EDGE_LEARNING/
│   ├── README.md
├── 12_AI_KNOWLEDGE/
│   ├── README.md
├── 13_PLUGIN_PROVIDER_MODELS/
│   ├── AI_MODEL_REGISTRY/
│   │   ├── ARCHITECTURE.md
│   │   ├── schemas/
│   │   │   ├── ai_model_profile.schema.json
│   ├── ARCHITECTURE.md
│   ├── CAPABILITY_REGISTRY/
│   │   ├── ARCHITECTURE.md
│   │   ├── schemas/
│   │   │   ├── capability.schema.json
│   ├── COST_LICENSE_PROCUREMENT/
│   │   ├── README.md
│   ├── COST_LICENSING_HEALTH.md
│   ├── CREDENTIAL_VAULT/
│   │   ├── ARCHITECTURE.md
│   │   ├── CREDENTIAL_FIELD_SCHEMAS.md
│   │   ├── SECURITY_THREAT_MODEL.md
│   │   ├── schemas/
│   │   │   ├── credential_metadata.schema.json
│   ├── HEALTH/
│   │   ├── HEALTH_CONTRACTS.md
│   ├── INTEGRATION_EVENTS.md
│   ├── PLUGIN_REGISTRY/
│   │   ├── ARCHITECTURE.md
│   │   ├── schemas/
│   │   │   ├── plugin_definition.schema.json
│   │   │   ├── plugin_instance.schema.json
│   ├── PROVIDER_PROFILES/
│   │   ├── BROKER_PROFILE_TEMPLATE.md
│   │   ├── DXFEED_PROFILE.md
│   │   ├── MENTHORQ_PROFILE.md
│   │   ├── PROFILE_POLICY.md
│   │   ├── RITHMIC_PROFILE.md
│   │   ├── WORLD_MONITOR_PROFILE.md
│   ├── README.md
│   ├── RECOMMENDATION_AI/
│   │   ├── ARCHITECTURE.md
│   │   ├── DETERMINISTIC_COMPARATOR.md
│   │   ├── schemas/
│   │   │   ├── integration_recommendation.schema.json
│   ├── ROUTING/
│   │   ├── AI_MODEL_ROUTER.md
│   │   ├── CAPABILITY_ROUTER.md
│   │   ├── schemas/
│   │   │   ├── capability_route.schema.json
│   │   │   ├── model_route.schema.json
│   ├── SETTINGS_CONTROL_CENTER/
│   │   ├── ARCHITECTURE.md
│   │   ├── schemas/
│   │   │   ├── settings_overview.schema.json
├── 14_DATA_BACKEND/
│   ├── DATABASE/
│   │   ├── AUDIT_SCHEMA.md
│   │   ├── DATABASE_ARCHITECTURE.md
│   │   ├── RELATIONAL_SCHEMA_BLUEPRINT.md
│   │   ├── schemas/
│   │   │   ├── audit_event.schema.json
│   ├── DATA_ENGINE/
│   │   ├── ARCHITECTURE.md
│   │   ├── CANONICAL_MARKET_EVENT.md
│   │   ├── INSTRUMENT_REGISTRY.md
│   │   ├── LIVE_REPLAY_EQUIVALENCE.md
│   │   ├── NORMALIZATION_RULES.md
│   │   ├── SESSION_CALENDAR.md
│   │   ├── instruments/
│   │   │   ├── GC.json
│   │   │   ├── NQ.json
│   │   ├── schemas/
│   │   │   ├── canonical_market_event.schema.json
│   │   │   ├── instrument.schema.json
│   │   │   ├── session_calendar.schema.json
│   ├── EVENT_BUS/
│   │   ├── AUDIT_EVENT_POLICY.md
│   │   ├── DOMAIN_EVENT_CONTRACT.md
│   │   ├── TRANSACTIONAL_OUTBOX_AND_IDEMPOTENCY.md
│   ├── FEATURE_STORE/
│   │   ├── FEATURE_REGISTRY.md
│   │   ├── schemas/
│   │   │   ├── feature_definition.schema.json
│   ├── FORMULAS_FEATURES/
│   │   ├── CORE_FORMULA_REFERENCE.md
│   │   ├── FORMULA_GOVERNANCE.md
│   ├── README.md
│   ├── SERVICES/
│   │   ├── CONFIGURATION_AND_DEPENDENCY_INJECTION.md
│   ├── code/
│   │   ├── backend/
│   │   │   ├── README.md
│   │   │   ├── app/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── __pycache__/
│   │   │   │   │   ├── __init__.cpython-313.pyc
│   │   │   │   ├── api/
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── __pycache__/
│   │   │   │   │   │   ├── __init__.cpython-313.pyc
│   │   │   │   ├── core/
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── __pycache__/
│   │   │   │   │   │   ├── __init__.cpython-313.pyc
│   │   │   │   │   │   ├── config_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── container_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── outbox_contracts.cpython-313.pyc
│   │   │   │   │   ├── config_contracts.py
│   │   │   │   │   ├── container_contracts.py
│   │   │   │   │   ├── outbox_contracts.py
│   │   │   │   ├── domain/
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── __pycache__/
│   │   │   │   │   │   ├── __init__.cpython-313.pyc
│   │   │   │   ├── models/
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── __pycache__/
│   │   │   │   │   │   ├── __init__.cpython-313.pyc
│   │   │   │   ├── repositories/
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── __pycache__/
│   │   │   │   │   │   ├── __init__.cpython-313.pyc
│   │   │   │   ├── schemas/
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── __pycache__/
│   │   │   │   │   │   ├── __init__.cpython-313.pyc
│   │   │   │   │   │   ├── account_risk_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── core_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── god_governance_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── historical_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── historical_data_management_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── integration_closure_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── integration_settings_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── market_data_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── mip_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── news_intelligence_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── options_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── provider_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── research_strategy_genome_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── signal_pipeline_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── strategy_genome_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── trade_management_contracts.cpython-313.pyc
│   │   │   │   │   ├── account_risk_contracts.py
│   │   │   │   │   ├── core_contracts.py
│   │   │   │   │   ├── god_governance_contracts.py
│   │   │   │   │   ├── historical_contracts.py
│   │   │   │   │   ├── historical_data_management_contracts.py
│   │   │   │   │   ├── integration_closure_contracts.py
│   │   │   │   │   ├── integration_settings_contracts.py
│   │   │   │   │   ├── market_data_contracts.py
│   │   │   │   │   ├── mip_contracts.py
│   │   │   │   │   ├── news_intelligence_contracts.py
│   │   │   │   │   ├── options_contracts.py
│   │   │   │   │   ├── provider_contracts.py
│   │   │   │   │   ├── research_strategy_genome_contracts.py
│   │   │   │   │   ├── signal_pipeline_contracts.py
│   │   │   │   │   ├── strategy_genome_contracts.py
│   │   │   │   │   ├── trade_management_contracts.py
│   │   │   │   ├── services/
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── __pycache__/
│   │   │   │   │   │   ├── __init__.cpython-313.pyc
│   │   │   │   │   │   ├── account_risk_math.cpython-313.pyc
│   │   │   │   │   │   ├── account_risk_service_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── account_rule_engine.cpython-313.pyc
│   │   │   │   │   │   ├── alpha_decay.cpython-313.pyc
│   │   │   │   │   │   ├── bar_builder.cpython-313.pyc
│   │   │   │   │   │   ├── black76.cpython-313.pyc
│   │   │   │   │   │   ├── capability_routing.cpython-313.pyc
│   │   │   │   │   │   ├── conflict_arbitration.cpython-313.pyc
│   │   │   │   │   │   ├── core_formulas.cpython-313.pyc
│   │   │   │   │   │   ├── credential_policy.cpython-313.pyc
│   │   │   │   │   │   ├── dependency_validation.cpython-313.pyc
│   │   │   │   │   │   ├── drawdown_engine.cpython-313.pyc
│   │   │   │   │   │   ├── drift_monitoring.cpython-313.pyc
│   │   │   │   │   │   ├── engine_health.cpython-313.pyc
│   │   │   │   │   │   ├── event_topology_validation.cpython-313.pyc
│   │   │   │   │   │   ├── evidence_trust.cpython-313.pyc
│   │   │   │   │   │   ├── final_release_audit.cpython-313.pyc
│   │   │   │   │   │   ├── fitness_engine.cpython-313.pyc
│   │   │   │   │   │   ├── genome_deck_layout.cpython-313.pyc
│   │   │   │   │   │   ├── genome_evolution.cpython-313.pyc
│   │   │   │   │   │   ├── genome_identity.cpython-313.pyc
│   │   │   │   │   │   ├── genome_selection.cpython-313.pyc
│   │   │   │   │   │   ├── god_activation_governance.cpython-313.pyc
│   │   │   │   │   │   ├── god_governance_service_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── historical_compaction.cpython-313.pyc
│   │   │   │   │   │   ├── historical_data_management_service_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── historical_manifest.cpython-313.pyc
│   │   │   │   │   │   ├── historical_partitioning.cpython-313.pyc
│   │   │   │   │   │   ├── historical_quality.cpython-313.pyc
│   │   │   │   │   │   ├── historical_replay.cpython-313.pyc
│   │   │   │   │   │   ├── historical_service_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── instrument_math.cpython-313.pyc
│   │   │   │   │   │   ├── integration_closure_service_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── integration_recommendation.cpython-313.pyc
│   │   │   │   │   │   ├── integration_settings_service_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── mip_evidence.cpython-313.pyc
│   │   │   │   │   │   ├── mip_service_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── model_routing.cpython-313.pyc
│   │   │   │   │   │   ├── news_confidence.cpython-313.pyc
│   │   │   │   │   │   ├── news_deduplication.cpython-313.pyc
│   │   │   │   │   │   ├── news_relevance.cpython-313.pyc
│   │   │   │   │   │   ├── news_risk_engine.cpython-313.pyc
│   │   │   │   │   │   ├── news_service_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── options_exposure.cpython-313.pyc
│   │   │   │   │   │   ├── options_service_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── research_strategy_genome_service_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── runtime_control.cpython-313.pyc
│   │   │   │   │   │   ├── signal_activation.cpython-313.pyc
│   │   │   │   │   │   ├── signal_lifecycle.cpython-313.pyc
│   │   │   │   │   │   ├── signal_qa.cpython-313.pyc
│   │   │   │   │   │   ├── signal_service_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── signal_trade_comparison.cpython-313.pyc
│   │   │   │   │   │   ├── strategy_genome_service_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── system_readiness.cpython-313.pyc
│   │   │   │   │   │   ├── terminal_navigation.cpython-313.pyc
│   │   │   │   │   │   ├── theoretical_signal_outcome.cpython-313.pyc
│   │   │   │   │   │   ├── trade_lifecycle.cpython-313.pyc
│   │   │   │   │   │   ├── trade_math.cpython-313.pyc
│   │   │   │   │   │   ├── trade_service_contracts.cpython-313.pyc
│   │   │   │   │   │   ├── validation_scoring.cpython-313.pyc
│   │   │   │   │   ├── account_risk_math.py
│   │   │   │   │   ├── account_risk_service_contracts.py
│   │   │   │   │   ├── account_rule_engine.py
│   │   │   │   │   ├── alpha_decay.py
│   │   │   │   │   ├── bar_builder.py
│   │   │   │   │   ├── black76.py
│   │   │   │   │   ├── capability_routing.py
│   │   │   │   │   ├── conflict_arbitration.py
│   │   │   │   │   ├── core_formulas.py
│   │   │   │   │   ├── credential_policy.py
│   │   │   │   │   ├── dependency_validation.py
│   │   │   │   │   ├── drawdown_engine.py
│   │   │   │   │   ├── drift_monitoring.py
│   │   │   │   │   ├── engine_health.py
│   │   │   │   │   ├── event_topology_validation.py
│   │   │   │   │   ├── evidence_trust.py
│   │   │   │   │   ├── final_release_audit.py
│   │   │   │   │   ├── fitness_engine.py
│   │   │   │   │   ├── genome_deck_layout.py
│   │   │   │   │   ├── genome_evolution.py
│   │   │   │   │   ├── genome_identity.py
│   │   │   │   │   ├── genome_selection.py
│   │   │   │   │   ├── god_activation_governance.py
│   │   │   │   │   ├── god_governance_service_contracts.py
│   │   │   │   │   ├── historical_compaction.py
│   │   │   │   │   ├── historical_data_management_service_contracts.py
│   │   │   │   │   ├── historical_manifest.py
│   │   │   │   │   ├── historical_partitioning.py
│   │   │   │   │   ├── historical_quality.py
│   │   │   │   │   ├── historical_replay.py
│   │   │   │   │   ├── historical_service_contracts.py
│   │   │   │   │   ├── instrument_math.py
│   │   │   │   │   ├── integration_closure_service_contracts.py
│   │   │   │   │   ├── integration_recommendation.py
│   │   │   │   │   ├── integration_settings_service_contracts.py
│   │   │   │   │   ├── mip_evidence.py
│   │   │   │   │   ├── mip_service_contracts.py
│   │   │   │   │   ├── model_routing.py
│   │   │   │   │   ├── news_confidence.py
│   │   │   │   │   ├── news_deduplication.py
│   │   │   │   │   ├── news_relevance.py
│   │   │   │   │   ├── news_risk_engine.py
│   │   │   │   │   ├── news_service_contracts.py
│   │   │   │   │   ├── options_exposure.py
│   │   │   │   │   ├── options_service_contracts.py
│   │   │   │   │   ├── research_strategy_genome_service_contracts.py
│   │   │   │   │   ├── runtime_control.py
│   │   │   │   │   ├── signal_activation.py
│   │   │   │   │   ├── signal_lifecycle.py
│   │   │   │   │   ├── signal_qa.py
│   │   │   │   │   ├── signal_service_contracts.py
│   │   │   │   │   ├── signal_trade_comparison.py
│   │   │   │   │   ├── strategy_genome_service_contracts.py
│   │   │   │   │   ├── system_readiness.py
│   │   │   │   │   ├── terminal_navigation.py
│   │   │   │   │   ├── theoretical_signal_outcome.py
│   │   │   │   │   ├── trade_lifecycle.py
│   │   │   │   │   ├── trade_math.py
│   │   │   │   │   ├── trade_service_contracts.py
│   │   │   │   │   ├── validation_scoring.py
│   │   │   │   ├── workers/
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── __pycache__/
│   │   │   │   │   │   ├── __init__.cpython-313.pyc
├── 15_FRONTEND_TERMINAL/
│   ├── DESIGN_SYSTEM/
│   │   ├── THEME_AUTHORITY.md
│   ├── GENOME_DECK/
│   │   ├── FRONTEND_BEHAVIOR.md
│   ├── GOD_CONTROL_CENTER/
│   │   ├── FRONTEND_BEHAVIOR.md
│   ├── HISTORICAL_DATA_MANAGEMENT/
│   │   ├── FRONTEND_BEHAVIOR.md
│   ├── NEWS_INTELLIGENCE/
│   │   ├── FRONTEND_BEHAVIOR.md
│   ├── README.md
│   ├── RESEARCH_LAB/
│   │   ├── FRONTEND_BEHAVIOR.md
│   ├── SETTINGS_CONTROL_CENTER/
│   │   ├── FRONTEND_BEHAVIOR.md
│   ├── TERMINAL_SHELL/
│   │   ├── NAVIGATION_AND_PAGE_CONTRACTS.md
│   │   ├── PAGE_INVENTORY.md
│   ├── TRADE_MANAGEMENT/
│   │   ├── FRONTEND_BEHAVIOR.md
│   ├── code/
│   │   ├── frontend/
│   │   │   ├── README.md
│   │   │   ├── package.json
├── 16_WORKFLOWS/
│   ├── MASTER_WORKFLOW_INDEX.md
├── 17_TESTS_CERTIFICATION/
│   ├── FINAL_FREEZE_AUDIT_RESULTS.json
│   ├── FINAL_FREEZE_CERTIFICATION.md
│   ├── MASTER_ACCEPTANCE_MATRIX.md
│   ├── STAGE10_ACCEPTANCE_MATRIX.md
│   ├── STAGE10_EXECUTABLE_TEST_RESULTS.json
│   ├── STAGE10_SYNTAX_VALIDATION.json
│   ├── STAGE11_ACCEPTANCE_MATRIX.md
│   ├── STAGE11_EXECUTABLE_TEST_RESULTS.json
│   ├── STAGE11_SYNTAX_VALIDATION.json
│   ├── STAGE12_ACCEPTANCE_MATRIX.md
│   ├── STAGE12_EXECUTABLE_TEST_RESULTS.json
│   ├── STAGE12_SYNTAX_VALIDATION.json
│   ├── STAGE13_ACCEPTANCE_MATRIX.md
│   ├── STAGE13_EXECUTABLE_TEST_RESULTS.json
│   ├── STAGE13_SYNTAX_VALIDATION.json
│   ├── STAGE14_ACCEPTANCE_MATRIX.md
│   ├── STAGE14_EXECUTABLE_TEST_RESULTS.json
│   ├── STAGE14_SYNTAX_VALIDATION.json
│   ├── STAGE15_ACCEPTANCE_MATRIX.md
│   ├── STAGE15_EXECUTABLE_TEST_RESULTS.json
│   ├── STAGE15_SYNTAX_VALIDATION.json
│   ├── STAGE16_ACCEPTANCE_MATRIX.md
│   ├── STAGE16_EXECUTABLE_TEST_RESULTS.json
│   ├── STAGE16_SYNTAX_VALIDATION.json
│   ├── STAGE17/
│   │   ├── EXECUTABLE_TEST_RESULTS.json
│   │   ├── FINAL_CERTIFICATION.md
│   │   ├── REPOSITORY_AUDIT_RESULTS.json
│   ├── STAGE1_ACCEPTANCE_MATRIX.md
│   ├── STAGE2_ACCEPTANCE_MATRIX.md
│   ├── STAGE3_ACCEPTANCE_MATRIX.md
│   ├── STAGE4_ACCEPTANCE_MATRIX.md
│   ├── STAGE5_ACCEPTANCE_MATRIX.md
│   ├── STAGE6_ACCEPTANCE_MATRIX.md
│   ├── STAGE7_ACCEPTANCE_MATRIX.md
│   ├── STAGE8_ACCEPTANCE_MATRIX.md
│   ├── STAGE8_SYNTAX_VALIDATION.json
│   ├── STAGE9_ACCEPTANCE_MATRIX.md
│   ├── STAGE9_EXECUTABLE_TEST_RESULTS.json
│   ├── STAGE9_SYNTAX_VALIDATION.json
│   ├── chaos/
│   │   ├── FINAL_SYSTEM_CHAOS_TEST_REQUIREMENTS.md
│   │   ├── GOD_RUNTIME_CHAOS_TEST_REQUIREMENTS.md
│   │   ├── HISTORICAL_DATA_CHAOS_TEST_REQUIREMENTS.md
│   │   ├── INTEGRATION_SETTINGS_CHAOS_TEST_REQUIREMENTS.md
│   │   ├── RESEARCH_CHAOS_TEST_REQUIREMENTS.md
│   ├── integration/
│   │   ├── ACCOUNT_RISK_PIPELINE_TEST_REQUIREMENTS.md
│   │   ├── END_TO_END_SYSTEM_TEST_REQUIREMENTS.md
│   │   ├── GOD_GOVERNANCE_PIPELINE_TEST_REQUIREMENTS.md
│   │   ├── HISTORICAL_PIPELINE_TEST_REQUIREMENTS.md
│   │   ├── HISTORICAL_PIPELINE_V2_TEST_REQUIREMENTS.md
│   │   ├── INTEGRATION_SETTINGS_PIPELINE_TEST_REQUIREMENTS.md
│   │   ├── LIVE_REPLAY_EQUIVALENCE_TEST_REQUIREMENTS.md
│   │   ├── MIP_PIPELINE_TEST_REQUIREMENTS.md
│   │   ├── NEWS_PIPELINE_TEST_REQUIREMENTS.md
│   │   ├── OPTIONS_PIPELINE_TEST_REQUIREMENTS.md
│   │   ├── OUTBOX_IDEMPOTENCY_TEST_REQUIREMENTS.md
│   │   ├── RESEARCH_PIPELINE_TEST_REQUIREMENTS.md
│   │   ├── SIGNAL_PIPELINE_TEST_REQUIREMENTS.md
│   │   ├── STRATEGY_CAMPAIGN_PIPELINE_TEST_REQUIREMENTS.md
│   │   ├── TRADE_MANAGEMENT_PIPELINE_TEST_REQUIREMENTS.md
│   ├── performance/
│   │   ├── END_TO_END_PERFORMANCE_REQUIREMENTS.md
│   │   ├── GENOME_DECK_PERFORMANCE_REQUIREMENTS.md
│   │   ├── GOD_CONTROL_PERFORMANCE_REQUIREMENTS.md
│   │   ├── HISTORICAL_DATA_PERFORMANCE_REQUIREMENTS.md
│   │   ├── INTEGRATION_ROUTING_PERFORMANCE_REQUIREMENTS.md
│   │   ├── NEWS_LATENCY_PERFORMANCE_REQUIREMENTS.md
│   │   ├── RESEARCH_ORCHESTRATION_PERFORMANCE_REQUIREMENTS.md
│   │   ├── SIGNAL_EXPIRY_PERFORMANCE_REQUIREMENTS.md
│   │   ├── TRADE_REPORT_PERFORMANCE_REQUIREMENTS.md
│   ├── replay/
│   │   ├── ACCOUNT_RISK_REPLAY_CERTIFICATION.md
│   │   ├── END_TO_END_REPLAY_CERTIFICATION.md
│   │   ├── GOD_GOVERNANCE_REPLAY_CERTIFICATION.md
│   │   ├── HISTORICAL_REPLAY_CERTIFICATION.md
│   │   ├── HISTORICAL_REPLAY_V2_CERTIFICATION.md
│   │   ├── INTEGRATION_SETTINGS_REPLAY_CERTIFICATION.md
│   │   ├── MIP_REPLAY_CERTIFICATION.md
│   │   ├── NEWS_REPLAY_CERTIFICATION.md
│   │   ├── OPTIONS_REPLAY_CERTIFICATION.md
│   │   ├── RESEARCH_REPLAY_CERTIFICATION.md
│   │   ├── SIGNAL_REPLAY_CERTIFICATION.md
│   │   ├── STRATEGY_REPLAY_CERTIFICATION.md
│   │   ├── TRADE_REPLAY_CERTIFICATION.md
│   ├── security/
│   │   ├── ACCOUNT_CREDENTIAL_BOUNDARY_TEST_REQUIREMENTS.md
│   │   ├── CREDENTIAL_VAULT_SECURITY_TEST_REQUIREMENTS.md
│   │   ├── CREDENTIAL_VAULT_TEST_REQUIREMENTS.md
│   │   ├── FINAL_SECURITY_BOUNDARY_TEST_REQUIREMENTS.md
│   │   ├── GOD_RUNTIME_SECURITY_TEST_REQUIREMENTS.md
│   │   ├── HISTORICAL_DATA_SECURITY_TEST_REQUIREMENTS.md
│   │   ├── NEWS_CONTENT_SECURITY_TEST_REQUIREMENTS.md
│   │   ├── RESEARCH_SECURITY_TEST_REQUIREMENTS.md
│   │   ├── TRADE_DATA_BOUNDARY_TEST_REQUIREMENTS.md
│   ├── unit/
│   │   ├── __pycache__/
│   │   │   ├── test_account_risk_contracts.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_account_risk_contracts.cpython-313.pyc
│   │   │   ├── test_account_risk_math.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_account_risk_math.cpython-313.pyc
│   │   │   ├── test_account_rule_engine.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_account_rule_engine.cpython-313.pyc
│   │   │   ├── test_alpha_decay.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_alpha_decay.cpython-313.pyc
│   │   │   ├── test_black76.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_black76.cpython-313.pyc
│   │   │   ├── test_capability_routing.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_capability_routing.cpython-313.pyc
│   │   │   ├── test_conflict_arbitration.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_conflict_arbitration.cpython-313.pyc
│   │   │   ├── test_core_contracts.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_core_contracts.cpython-313.pyc
│   │   │   ├── test_core_formulas.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_core_formulas.cpython-313.pyc
│   │   │   ├── test_credential_policy.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_credential_policy.cpython-313.pyc
│   │   │   ├── test_dependency_validation.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_dependency_validation.cpython-313.pyc
│   │   │   ├── test_drawdown_engine.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_drawdown_engine.cpython-313.pyc
│   │   │   ├── test_drift_monitoring.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_drift_monitoring.cpython-313.pyc
│   │   │   ├── test_engine_health.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_engine_health.cpython-313.pyc
│   │   │   ├── test_event_topology_validation.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_event_topology_validation.cpython-313.pyc
│   │   │   ├── test_evidence_trust.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_evidence_trust.cpython-313.pyc
│   │   │   ├── test_final_release_audit.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_final_release_audit.cpython-313.pyc
│   │   │   ├── test_fitness_engine.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_fitness_engine.cpython-313.pyc
│   │   │   ├── test_genome_deck_layout.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_genome_deck_layout.cpython-313.pyc
│   │   │   ├── test_genome_evolution.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_genome_evolution.cpython-313.pyc
│   │   │   ├── test_genome_identity.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_genome_identity.cpython-313.pyc
│   │   │   ├── test_genome_selection.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_genome_selection.cpython-313.pyc
│   │   │   ├── test_god_activation_governance.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_god_activation_governance.cpython-313.pyc
│   │   │   ├── test_god_governance_contracts.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_god_governance_contracts.cpython-313.pyc
│   │   │   ├── test_historical_compaction.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_historical_compaction.cpython-313.pyc
│   │   │   ├── test_historical_contracts.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_historical_contracts.cpython-313.pyc
│   │   │   ├── test_historical_data_management_contracts.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_historical_data_management_contracts.cpython-313.pyc
│   │   │   ├── test_historical_manifest.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_historical_manifest.cpython-313.pyc
│   │   │   ├── test_historical_partitioning.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_historical_partitioning.cpython-313.pyc
│   │   │   ├── test_historical_quality_v2.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_historical_quality_v2.cpython-313.pyc
│   │   │   ├── test_historical_replay_v2.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_historical_replay_v2.cpython-313.pyc
│   │   │   ├── test_instrument_math.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_instrument_math.cpython-313.pyc
│   │   │   ├── test_integration_closure_contracts.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_integration_closure_contracts.cpython-313.pyc
│   │   │   ├── test_integration_recommendation.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_integration_recommendation.cpython-313.pyc
│   │   │   ├── test_integration_settings_contracts.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_integration_settings_contracts.cpython-313.pyc
│   │   │   ├── test_mip_contracts.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_mip_contracts.cpython-313.pyc
│   │   │   ├── test_mip_evidence.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_mip_evidence.cpython-313.pyc
│   │   │   ├── test_model_routing.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_model_routing.cpython-313.pyc
│   │   │   ├── test_news_confidence.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_news_confidence.cpython-313.pyc
│   │   │   ├── test_news_deduplication.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_news_deduplication.cpython-313.pyc
│   │   │   ├── test_news_intelligence_contracts.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_news_intelligence_contracts.cpython-313.pyc
│   │   │   ├── test_news_relevance.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_news_relevance.cpython-313.pyc
│   │   │   ├── test_news_risk_engine.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_news_risk_engine.cpython-313.pyc
│   │   │   ├── test_options_contracts.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_options_contracts.cpython-313.pyc
│   │   │   ├── test_options_exposure.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_options_exposure.cpython-313.pyc
│   │   │   ├── test_provider_contracts.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_provider_contracts.cpython-313.pyc
│   │   │   ├── test_research_strategy_genome_contracts.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_research_strategy_genome_contracts.cpython-313.pyc
│   │   │   ├── test_runtime_control.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_runtime_control.cpython-313.pyc
│   │   │   ├── test_signal_activation.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_signal_activation.cpython-313.pyc
│   │   │   ├── test_signal_lifecycle.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_signal_lifecycle.cpython-313.pyc
│   │   │   ├── test_signal_pipeline_contracts.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_signal_pipeline_contracts.cpython-313.pyc
│   │   │   ├── test_signal_qa.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_signal_qa.cpython-313.pyc
│   │   │   ├── test_signal_trade_comparison.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_signal_trade_comparison.cpython-313.pyc
│   │   │   ├── test_strategy_genome_contracts.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_strategy_genome_contracts.cpython-313.pyc
│   │   │   ├── test_system_readiness.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_system_readiness.cpython-313.pyc
│   │   │   ├── test_terminal_navigation.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_terminal_navigation.cpython-313.pyc
│   │   │   ├── test_theoretical_signal_outcome.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_theoretical_signal_outcome.cpython-313.pyc
│   │   │   ├── test_trade_lifecycle.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_trade_lifecycle.cpython-313.pyc
│   │   │   ├── test_trade_management_contracts.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_trade_management_contracts.cpython-313.pyc
│   │   │   ├── test_trade_math.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_trade_math.cpython-313.pyc
│   │   │   ├── test_validation_scoring.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_validation_scoring.cpython-313.pyc
│   │   ├── test_account_risk_contracts.py
│   │   ├── test_account_risk_math.py
│   │   ├── test_account_rule_engine.py
│   │   ├── test_alpha_decay.py
│   │   ├── test_black76.py
│   │   ├── test_capability_routing.py
│   │   ├── test_conflict_arbitration.py
│   │   ├── test_core_contracts.py
│   │   ├── test_core_formulas.py
│   │   ├── test_credential_policy.py
│   │   ├── test_dependency_validation.py
│   │   ├── test_drawdown_engine.py
│   │   ├── test_drift_monitoring.py
│   │   ├── test_engine_health.py
│   │   ├── test_event_topology_validation.py
│   │   ├── test_evidence_trust.py
│   │   ├── test_final_release_audit.py
│   │   ├── test_fitness_engine.py
│   │   ├── test_genome_deck_layout.py
│   │   ├── test_genome_evolution.py
│   │   ├── test_genome_identity.py
│   │   ├── test_genome_selection.py
│   │   ├── test_god_activation_governance.py
│   │   ├── test_god_governance_contracts.py
│   │   ├── test_historical_compaction.py
│   │   ├── test_historical_contracts.py
│   │   ├── test_historical_data_management_contracts.py
│   │   ├── test_historical_manifest.py
│   │   ├── test_historical_partitioning.py
│   │   ├── test_historical_quality_v2.py
│   │   ├── test_historical_replay_v2.py
│   │   ├── test_instrument_math.py
│   │   ├── test_integration_closure_contracts.py
│   │   ├── test_integration_recommendation.py
│   │   ├── test_integration_settings_contracts.py
│   │   ├── test_mip_contracts.py
│   │   ├── test_mip_evidence.py
│   │   ├── test_model_routing.py
│   │   ├── test_news_confidence.py
│   │   ├── test_news_deduplication.py
│   │   ├── test_news_intelligence_contracts.py
│   │   ├── test_news_relevance.py
│   │   ├── test_news_risk_engine.py
│   │   ├── test_options_contracts.py
│   │   ├── test_options_exposure.py
│   │   ├── test_provider_contracts.py
│   │   ├── test_research_strategy_genome_contracts.py
│   │   ├── test_runtime_control.py
│   │   ├── test_signal_activation.py
│   │   ├── test_signal_lifecycle.py
│   │   ├── test_signal_pipeline_contracts.py
│   │   ├── test_signal_qa.py
│   │   ├── test_signal_trade_comparison.py
│   │   ├── test_strategy_genome_contracts.py
│   │   ├── test_system_readiness.py
│   │   ├── test_terminal_navigation.py
│   │   ├── test_theoretical_signal_outcome.py
│   │   ├── test_trade_lifecycle.py
│   │   ├── test_trade_management_contracts.py
│   │   ├── test_trade_math.py
│   │   ├── test_validation_scoring.py
├── 18_IMPLEMENTATION/
│   ├── DOCUMENT_TEMPLATE.md
│   ├── IMPLEMENTATION_STAGE_INDEX.md
│   ├── stages/
│   │   ├── CANONICAL_DOCUMENT_STAGE_01.md
│   │   ├── CANONICAL_DOCUMENT_STAGE_02.md
│   │   ├── CANONICAL_DOCUMENT_STAGE_03.md
│   │   ├── CANONICAL_DOCUMENT_STAGE_04.md
│   │   ├── CANONICAL_DOCUMENT_STAGE_05.md
│   │   ├── CANONICAL_DOCUMENT_STAGE_06.md
│   │   ├── CANONICAL_DOCUMENT_STAGE_07.md
│   │   ├── CANONICAL_DOCUMENT_STAGE_08.md
│   │   ├── CANONICAL_DOCUMENT_STAGE_09.md
│   │   ├── CANONICAL_DOCUMENT_STAGE_10.md
│   │   ├── CANONICAL_DOCUMENT_STAGE_11.md
│   │   ├── CANONICAL_DOCUMENT_STAGE_12.md
│   │   ├── CANONICAL_DOCUMENT_STAGE_13.md
│   │   ├── CANONICAL_DOCUMENT_STAGE_14.md
│   │   ├── CANONICAL_DOCUMENT_STAGE_15.md
│   │   ├── CANONICAL_DOCUMENT_STAGE_16.md
│   │   ├── CANONICAL_DOCUMENT_STAGE_17.md
│   │   ├── CANONICAL_DOCUMENT_STAGE_18_FINAL_FREEZE.md
│   │   ├── STAGE_01_repository_foundation.md
│   │   ├── STAGE_02_security_and_credential_vault.md
│   │   ├── STAGE_03_database_events_audit_observability.md
│   │   ├── STAGE_04_plugin_provider_model_registries.md
│   │   ├── STAGE_05_historical_data_manager.md
│   │   ├── STAGE_06_historical_data_creator.md
│   │   ├── STAGE_07_data_engine_and_feature_store.md
│   │   ├── STAGE_08_accounts_and_deterministic_risk.md
│   │   ├── STAGE_09_signal_lifecycle_and_fired_signal_contract.md
│   │   ├── STAGE_10_manual_trade_and_pnl.md
│   │   ├── STAGE_11_news_intelligence.md
│   │   ├── STAGE_12_options_and_dealer_intelligence.md
│   │   ├── STAGE_13_strategy_validation_replay_genome.md
│   │   ├── STAGE_14_god_engine_governance_runtime.md
│   │   ├── STAGE_15_ai_knowledge_and_recommendations.md
│   │   ├── STAGE_16_alpha_and_advanced_learning.md
│   │   ├── STAGE_17_hardening_and_certification.md
├── 19_PROMPTS/
│   ├── BUILD_HANDOFF/
│   │   ├── CLAUDE_IMPLEMENTATION_RULES.md
│   │   ├── CLAUDE_PROJECT_BRIEF.md
│   ├── CLAUDE_CODE_STAGE_TEMPLATE.md
├── 20_DEPLOYMENT_OPERATIONS/
│   ├── ARCHITECTURE/
│   │   ├── DEPLOYMENT_ARCHITECTURE.md
│   ├── OBSERVABILITY/
│   │   ├── OBSERVABILITY_AND_OPERATIONS.md
│   │   ├── SLO_AND_INCIDENT_MODEL.md
│   ├── README.md
│   ├── RECOVERY/
│   │   ├── DISASTER_RECOVERY.md
│   ├── RELEASES/
│   │   ├── ENVIRONMENT_RELEASES.md
├── 21_AUDIT_MIGRATION/
│   ├── README.md
│   ├── STAGE10_CHANGELOG.md
│   ├── STAGE11_CHANGELOG.md
│   ├── STAGE12_CHANGELOG.md
│   ├── STAGE13_CHANGELOG.md
│   ├── STAGE14_CHANGELOG.md
│   ├── STAGE15_CHANGELOG.md
│   ├── STAGE16_CHANGELOG.md
│   ├── STAGE17/
│   │   ├── AUDIT_FINDINGS_REGISTER.json
│   │   ├── AUDIT_FINDINGS_REGISTER.md
│   │   ├── FINAL_CONTRADICTION_SCAN.md
│   │   ├── IMPLEMENTATION_GAP_REGISTER.csv
│   │   ├── IMPLEMENTATION_GAP_REGISTER.md
│   ├── STAGE17_CHANGELOG.md
│   ├── STAGE1_CHANGELOG.md
│   ├── STAGE2_CHANGELOG.md
│   ├── STAGE3_CHANGELOG.md
│   ├── STAGE4_CHANGELOG.md
│   ├── STAGE5_CHANGELOG.md
│   ├── STAGE6_CHANGELOG.md
│   ├── STAGE7_CHANGELOG.md
│   ├── STAGE8_CHANGELOG.md
│   ├── STAGE9_CHANGELOG.md
│   ├── reconciliation/
│   │   ├── SixEyes_Final_Reconciliation/
│   │   │   ├── 00_EXECUTIVE_SUMMARY.md
│   │   │   ├── 01_SOURCE_OF_TRUTH_HIERARCHY.md
│   │   │   ├── 02_FINAL_CANONICAL_SUBSYSTEMS.md
│   │   │   ├── 03_FINAL_COMPONENT_REGISTRY.md
│   │   │   ├── 04_RENAME_DUPLICATE_AND_AUTHORITY_MAP.md
│   │   │   ├── 05_SIGNAL_TRADE_ACCOUNT_NEWS_CONTRACTS.md
│   │   │   ├── 06_GOD_GOVERNANCE_RUNTIME_AUTHORITY.md
│   │   │   ├── 07_PLUGIN_PROVIDER_AI_CREDENTIAL_CONTRACTS.md
│   │   │   ├── 08_HISTORICAL_DATA_CONTRACTS.md
│   │   │   ├── 09_FINAL_CANONICAL_FOLDER_STRUCTURE.md
│   │   │   ├── 10_LEGACY_FILE_DISPOSITION_MANIFEST.md
│   │   │   ├── 11_CURRENT_PACKAGE_MIGRATION_ASSESSMENT.md
│   │   │   ├── 12_FORMULA_REWRITE_QUEUE.md
│   │   │   ├── 13_FREEZE_RECONCILIATION.md
│   │   │   ├── 14_IMPLEMENTATION_DEPENDENCY_GRAPH.md
│   │   │   ├── 15_CLAUDE_CODE_BUILD_SEQUENCE.md
│   │   │   ├── 16_CANONICAL_MERGE_RULES.md
│   │   │   ├── 17_V3_REPOSITORY_GENERATION_PLAN.md
│   │   │   ├── 18_AUDIT_COMPLETION_STATUS.md
│   │   │   ├── README.md
│   │   │   ├── data/
│   │   │   │   ├── current_package_file_assessment.json
│   │   │   │   ├── final_component_registry.json
│   │   │   │   ├── legacy_file_disposition_manifest.csv
│   │   │   │   ├── legacy_file_disposition_manifest.json
│   │   │   │   ├── reconciliation_summary.json
├── 22_CLAUDE_HANDOFF/
│   ├── CLAUDE_BUILD_HANDOFF.md
│   ├── CLAUDE_CONTEXT_INDEX.md
│   ├── CLAUDE_DEFINITION_OF_DONE.md
│   ├── CLAUDE_DO_NOT_INVENT.md
│   ├── CLAUDE_START_HERE_FROZEN_RC1.md
│   ├── IMPLEMENTATION_ORDER.md
├── 99_LEGACY_ARCHIVE/
│   ├── FINAL_FREEZE_SUPERSEDED/
│   │   ├── 10_STRATEGY_GENOME_RESEARCH_STAGE7_ORIGINAL/
│   │   │   ├── ARCHITECTURE.md
│   │   │   ├── CAMPAIGNS/
│   │   │   │   ├── CAMPAIGN_LIFECYCLE.md
│   │   │   │   ├── schemas/
│   │   │   │   │   ├── campaign.schema.json
│   │   │   ├── GENOME_DECK/
│   │   │   │   ├── ARCHITECTURE.md
│   │   │   │   ├── GALAXY_LAYOUT_MODEL.md
│   │   │   │   ├── schemas/
│   │   │   │   │   ├── genome_deck_node.schema.json
│   │   │   ├── GENOME_ENGINE/
│   │   │   │   ├── GENERATION_LIFECYCLE.md
│   │   │   │   ├── GENOME_ARCHITECTURE.md
│   │   │   │   ├── GENOME_IDENTITY.md
│   │   │   │   ├── MUTATION_AND_CROSSOVER.md
│   │   │   │   ├── schemas/
│   │   │   │   │   ├── genome.schema.json
│   │   │   ├── README.md
│   │   │   ├── STRATEGY_ENGINE/
│   │   │   │   ├── ARCHITECTURE.md
│   │   │   │   ├── STRATEGY_SPECIFICATION.md
│   │   │   │   ├── schemas/
│   │   │   │   │   ├── strategy_specification.schema.json
│   │   │   ├── STRATEGY_EVENTS.md
│   │   │   ├── STRATEGY_VAULT/
│   │   │   │   ├── ARCHITECTURE.md
│   │   │   │   ├── schemas/
│   │   │   │   │   ├── vault_entry.schema.json
│   │   │   ├── VALIDATION/
│   │   │   │   ├── FITNESS_AND_SELECTION.md
│   │   │   │   ├── SURVIVABILITY_FRAMEWORK.md
│   │   │   │   ├── VALIDATION_GATEWAY.md
│   │   ├── 13_PLUGIN_PROVIDER_MODELS_STAGE2_ORIGINAL/
│   │   │   ├── AI_MODEL_ROUTER/
│   │   │   │   ├── ROUTING_AND_FALLBACK.md
│   │   │   ├── AI_PROVIDER_MODEL_REGISTRY/
│   │   │   │   ├── ARCHITECTURE.md
│   │   │   ├── CAPABILITY_REGISTRY/
│   │   │   │   ├── CAPABILITY_CONTRACTS.md
│   │   │   │   ├── schemas/
│   │   │   │   │   ├── capability.schema.json
│   │   │   ├── COST_LICENSE_PROCUREMENT/
│   │   │   │   ├── README.md
│   │   │   ├── CREDENTIAL_VAULT/
│   │   │   │   ├── ARCHITECTURE.md
│   │   │   │   ├── README.md
│   │   │   │   ├── SECURITY_THREAT_MODEL.md
│   │   │   ├── DATA_ROUTER/
│   │   │   │   ├── ROUTING_AND_FALLBACK.md
│   │   │   ├── HEALTH_RECOMMENDATIONS/
│   │   │   │   ├── HEALTH_CONTRACTS.md
│   │   │   ├── PROVIDER_REGISTRY/
│   │   │   │   ├── ARCHITECTURE.md
│   │   │   ├── README.md
│   ├── README.md
│   ├── audit_summaries/
│   │   ├── SixEyes_Final_Reconciliation_Summary.md
│   │   ├── SixEyes_Legacy_Audit_Stage1_Summary.md
│   │   ├── SixEyes_Legacy_Audit_Stage2_Summary.md
│   │   ├── SixEyes_Legacy_Audit_Stage3_Summary.md
│   │   ├── SixEyes_TDS002_Chapter1_Audit_Summary.md
│   │   ├── SixEyes_TDS002_Chapter2_Audit_Summary.md
│   │   ├── SixEyes_TDS002_Chapter3_Audit_Summary.md
│   ├── source_archives/
│   │   ├── SixEyes_v1.zip
├── CONTRIBUTING.md
├── README.md
```
