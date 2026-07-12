"""Deterministic capability-route eligibility and ranking."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class RouteCandidate:
    route_id: str
    capability_confirmed: bool
    plugin_active: bool
    credential_valid: bool
    entitlement_valid: bool
    licensing_valid: bool
    security_approved: bool
    schema_compatible: bool
    market_covered: bool
    health_score: Decimal
    quality_score: Decimal
    latency_score: Decimal
    replay_score: Decimal
    cost_score: Decimal


@dataclass(frozen=True)
class RouteDecision:
    selected_route_id: str | None
    eligible_route_ids: tuple[str, ...]
    rejected: tuple[tuple[str, tuple[str, ...]], ...]


def _unit(value: Decimal, name: str) -> None:
    if value < 0 or value > 1:
        raise ValueError(f"{name} must be in [0, 1]")


def choose_route(candidates: list[RouteCandidate]) -> RouteDecision:
    eligible: list[RouteCandidate] = []
    rejected: list[tuple[str, tuple[str, ...]]] = []

    for candidate in candidates:
        reasons: list[str] = []
        checks = {
            "CAPABILITY_UNCONFIRMED": candidate.capability_confirmed,
            "PLUGIN_INACTIVE": candidate.plugin_active,
            "CREDENTIAL_INVALID": candidate.credential_valid,
            "ENTITLEMENT_INVALID": candidate.entitlement_valid,
            "LICENSING_INVALID": candidate.licensing_valid,
            "SECURITY_NOT_APPROVED": candidate.security_approved,
            "SCHEMA_INCOMPATIBLE": candidate.schema_compatible,
            "MARKET_NOT_COVERED": candidate.market_covered,
        }
        for reason, passed in checks.items():
            if not passed:
                reasons.append(reason)
        for name in (
            "health_score", "quality_score", "latency_score",
            "replay_score", "cost_score",
        ):
            _unit(getattr(candidate, name), name)

        if reasons:
            rejected.append((candidate.route_id, tuple(sorted(reasons))))
        else:
            eligible.append(candidate)

    if not eligible:
        return RouteDecision(
            selected_route_id=None,
            eligible_route_ids=(),
            rejected=tuple(sorted(rejected)),
        )

    def score(candidate: RouteCandidate) -> Decimal:
        return (
            Decimal("0.30") * candidate.health_score
            + Decimal("0.30") * candidate.quality_score
            + Decimal("0.15") * candidate.latency_score
            + Decimal("0.15") * candidate.replay_score
            + Decimal("0.10") * candidate.cost_score
        )

    ranked = sorted(
        eligible,
        key=lambda candidate: (score(candidate), candidate.route_id),
        reverse=True,
    )
    return RouteDecision(
        selected_route_id=ranked[0].route_id,
        eligible_route_ids=tuple(item.route_id for item in ranked),
        rejected=tuple(sorted(rejected)),
    )
