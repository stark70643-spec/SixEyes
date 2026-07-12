"""Architecture-stage MIP contract tests."""

from datetime import UTC, datetime, timedelta

import pytest
from pydantic import ValidationError

from app.schemas.mip_contracts import (
    CertificationState,
    DirectionalBias,
    InstitutionalAssessment,
    MarketContext,
)


def test_certified_context_requires_negative_evidence() -> None:
    now = datetime.now(UTC)
    with pytest.raises(ValidationError):
        MarketContext(
            market_context_id="CTX-001",
            market_state_id="STATE-001",
            instrument="NQ",
            contract_id="NQU6",
            event_time=now,
            context_version="v1",
            certification_state=CertificationState.CERTIFIED,
            overall_confidence=0.8,
            timeframe_alignment={},
            session_context={},
            structure_context={},
            options_context={},
            news_context={},
            historical_context={},
            supporting_evidence=["EV-1"],
            negative_evidence=[],
            conflicts=[],
            warnings=[],
            fresh_until=now + timedelta(minutes=1),
        )


def test_certified_institutional_assessment_rejects_unresolved_conflict() -> None:
    now = datetime.now(UTC)
    with pytest.raises(ValidationError):
        InstitutionalAssessment(
            institutional_assessment_id="II-001",
            instrument="GC",
            contract_id="GCZ6",
            event_time=now,
            assessment_version="v1",
            certification_state=CertificationState.CERTIFIED,
            overall_confidence=0.8,
            directional_bias=DirectionalBias.BULLISH,
            bias_strength=0.7,
            structural_assessment={},
            liquidity_assessment={},
            order_flow_assessment={},
            volatility_assessment={},
            options_assessment={},
            news_assessment={},
            historical_assessment={},
            failure_risk_assessment={},
            data_trust_assessment={},
            supporting_evidence=["EV-1"],
            negative_evidence=["Resistance overhead"],
            conflicts=["Options oppose price structure"],
            unresolved_conflicts=["Critical methodology conflict"],
            missing_capabilities=[],
            warnings=[],
            fresh_until=now + timedelta(minutes=1),
            source_artifact_ids=["STATE-1", "CTX-1"],
        )
