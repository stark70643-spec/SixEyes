"""Architecture-stage Research/Genome contract tests."""

from datetime import UTC, datetime, timedelta
from decimal import Decimal

import pytest
from pydantic import ValidationError

from app.schemas.research_strategy_genome_contracts import (
    Genome,
    GenomeDeckSnapshot,
    GenomeStatus,
    ValidationResult,
)


def _now():
    return datetime.now(UTC)


def test_invalid_genome_id_rejected() -> None:
    with pytest.raises(ValidationError):
        Genome(
            genome_id="BAD",
            strategy_id="S-1",
            strategy_version="v1",
            generation_id="GEN-01",
            campaign_id="#CAMP-01",
            parameters={},
            feature_configuration={},
            regime_filters={},
            session_filters={},
            news_configuration={},
            options_configuration={},
            risk_interface_configuration={},
            mutation_metadata={},
            crossover_metadata={},
            creation_method="ENCODED",
            seed=1,
            code_version="c1",
            schema_version="v1",
            status=GenomeStatus.CREATED,
            created_at=_now(),
        )


def test_self_parent_rejected() -> None:
    with pytest.raises(ValidationError):
        Genome(
            genome_id="#ABC",
            strategy_id="S-1",
            strategy_version="v1",
            parent_genome_ids=["#ABC"],
            generation_id="GEN-01",
            campaign_id="#CAMP-01",
            parameters={},
            feature_configuration={},
            regime_filters={},
            session_filters={},
            news_configuration={},
            options_configuration={},
            risk_interface_configuration={},
            mutation_metadata={},
            crossover_metadata={},
            creation_method="MUTATION",
            seed=1,
            code_version="c1",
            schema_version="v1",
            status=GenomeStatus.CREATED,
            created_at=_now(),
        )


def test_hard_failure_cannot_pass_validation() -> None:
    with pytest.raises(ValidationError):
        ValidationResult(
            validation_result_id="V-1",
            genome_id="#ABC",
            backtest_run_ids=["B-1"],
            validation_stages=["WALK_FORWARD"],
            metrics={},
            dimension_scores={},
            hard_failures=["LEAKAGE"],
            aggregate_score=Decimal("80"),
            confidence_ceiling=Decimal("80"),
            status="PASS",
            methodology_version="v1",
            created_at=_now(),
        )


def test_deck_snapshot_count_must_match() -> None:
    with pytest.raises(ValidationError):
        GenomeDeckSnapshot(
            snapshot_id="SNAP-1",
            node_ids=["N-1"],
            edge_ids=[],
            category_ids=[],
            layout_method="STABLE",
            layout_version="v1",
            filter_state={},
            node_count=2,
            active_strategy_count=1,
            created_at=_now(),
        )
