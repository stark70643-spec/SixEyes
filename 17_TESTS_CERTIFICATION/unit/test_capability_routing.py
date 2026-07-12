"""Architecture-stage capability routing tests."""

from decimal import Decimal

from app.services.capability_routing import RouteCandidate, choose_route


def _candidate(route_id: str, quality: str = "0.8") -> RouteCandidate:
    return RouteCandidate(
        route_id=route_id,
        capability_confirmed=True,
        plugin_active=True,
        credential_valid=True,
        entitlement_valid=True,
        licensing_valid=True,
        security_approved=True,
        schema_compatible=True,
        market_covered=True,
        health_score=Decimal("0.9"),
        quality_score=Decimal(quality),
        latency_score=Decimal("0.8"),
        replay_score=Decimal("0.8"),
        cost_score=Decimal("0.5"),
    )


def test_best_eligible_route_selected() -> None:
    result = choose_route([
        _candidate("A", "0.8"),
        _candidate("B", "0.9"),
    ])
    assert result.selected_route_id == "B"


def test_invalid_license_rejected() -> None:
    bad = _candidate("BAD")
    bad = RouteCandidate(
        **{**bad.__dict__, "licensing_valid": False}
    )
    result = choose_route([bad])
    assert result.selected_route_id is None
    assert "LICENSING_INVALID" in result.rejected[0][1]


def test_hard_requirements_are_not_weighted_away() -> None:
    bad = _candidate("BAD", "1")
    bad = RouteCandidate(
        **{**bad.__dict__, "credential_valid": False}
    )
    good = _candidate("GOOD", "0.5")
    result = choose_route([bad, good])
    assert result.selected_route_id == "GOOD"
