"""Architecture-stage AI model routing tests."""

from decimal import Decimal

from app.services.model_routing import ModelCandidate, choose_model


def _model(model_id: str, quality: str = "0.8") -> ModelCandidate:
    return ModelCandidate(
        model_profile_id=model_id,
        role_supported=True,
        privacy_compatible=True,
        retention_compatible=True,
        credential_valid=True,
        healthy=True,
        structured_output_compatible=True,
        context_sufficient=True,
        approved=True,
        quality_score=Decimal(quality),
        latency_score=Decimal("0.8"),
        cost_score=Decimal("0.8"),
        free_tier_score=Decimal("0.8"),
        rate_limit_headroom=Decimal("0.8"),
    )


def test_model_selection() -> None:
    result = choose_model([
        _model("A", "0.8"),
        _model("B", "0.9"),
    ])
    assert result.selected_model_profile_id == "B"


def test_privacy_incompatible_model_rejected() -> None:
    bad = _model("BAD", "1")
    bad = ModelCandidate(
        **{**bad.__dict__, "privacy_compatible": False}
    )
    result = choose_model([bad])
    assert result.selected_model_profile_id is None
    assert "PRIVACY_INCOMPATIBLE" in result.rejected[0][1]


def test_free_tier_does_not_override_role_support() -> None:
    bad = _model("FREE")
    bad = ModelCandidate(
        **{
            **bad.__dict__,
            "role_supported": False,
            "free_tier_score": Decimal("1"),
        }
    )
    good = _model("PAID", "0.7")
    result = choose_model([bad, good])
    assert result.selected_model_profile_id == "PAID"
