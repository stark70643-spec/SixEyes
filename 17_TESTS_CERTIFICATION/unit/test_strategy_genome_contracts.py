"""Architecture-stage Strategy and Genome contract tests."""

from datetime import UTC, datetime

import pytest
from pydantic import ValidationError

from app.schemas.strategy_genome_contracts import (
    GenomeStatus,
    ResearchCampaign,
    StrategyGenome,
)


def test_campaign_id_format() -> None:
    campaign = ResearchCampaign(
        campaign_id="#CAMP-01",
        name="Test",
        research_question="Does it work?",
        hypothesis="It may.",
        instrument_scope=["NQ"],
        strategy_families=["TREND"],
        dataset_ids=["DS-1"],
        population_size=10,
        generation_limit=2,
        compute_budget={},
        random_seed=1,
        mutation_policy={},
        crossover_policy={},
        selection_policy={},
        fitness_specification={},
        validation_plan={},
        stop_conditions=[],
        owner="user",
        state="DRAFT",
        created_at=datetime.now(UTC),
    )
    assert campaign.campaign_id == "#CAMP-01"


def test_invalid_campaign_id_rejected() -> None:
    with pytest.raises(ValidationError):
        ResearchCampaign(
            campaign_id="CAMP-1",
            name="Test",
            research_question="Does it work?",
            hypothesis="It may.",
            instrument_scope=["NQ"],
            strategy_families=["TREND"],
            dataset_ids=["DS-1"],
            population_size=10,
            generation_limit=2,
            compute_budget={},
            random_seed=1,
            mutation_policy={},
            crossover_policy={},
            selection_policy={},
            fitness_specification={},
            validation_plan={},
            stop_conditions=[],
            owner="user",
            state="DRAFT",
            created_at=datetime.now(UTC),
        )


def test_founder_cannot_have_parent() -> None:
    with pytest.raises(ValidationError):
        StrategyGenome(
            genome_id="#ABC",
            campaign_id="#CAMP-01",
            generation_id="GEN-01",
            strategy_id="STRAT-1",
            strategy_version="v1",
            instrument_scope=["NQ"],
            genotype_schema_version="v1",
            genotype={"lookback": 10},
            parent_genome_ids=["#XYZ"],
            origin_type="FOUNDING",
            mutation_operations=[],
            creation_seed=1,
            created_at=datetime.now(UTC),
            status=GenomeStatus.CREATED,
        )


def test_mutation_requires_one_parent() -> None:
    genome = StrategyGenome(
        genome_id="#ABD",
        campaign_id="#CAMP-01",
        generation_id="GEN-02",
        strategy_id="STRAT-1",
        strategy_version="v1",
        instrument_scope=["NQ"],
        genotype_schema_version="v1",
        genotype={"lookback": 12},
        parent_genome_ids=["#ABC"],
        origin_type="MUTATION",
        mutation_operations=[{"parameter": "lookback"}],
        creation_seed=2,
        created_at=datetime.now(UTC),
        status=GenomeStatus.CREATED,
    )
    assert genome.parent_genome_ids == ["#ABC"]


def test_crossover_requires_two_parents() -> None:
    with pytest.raises(ValidationError):
        StrategyGenome(
            genome_id="#ABE",
            campaign_id="#CAMP-01",
            generation_id="GEN-02",
            strategy_id="STRAT-1",
            strategy_version="v1",
            instrument_scope=["NQ"],
            genotype_schema_version="v1",
            genotype={"lookback": 12},
            parent_genome_ids=["#ABC"],
            origin_type="CROSSOVER",
            mutation_operations=[],
            crossover_operation={"type": "UNIFORM"},
            creation_seed=3,
            created_at=datetime.now(UTC),
            status=GenomeStatus.CREATED,
        )
