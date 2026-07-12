"""Deterministic AI model-route eligibility and ranking."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class ModelCandidate:
    model_profile_id: str
    role_supported: bool
    privacy_compatible: bool
    retention_compatible: bool
    credential_valid: bool
    healthy: bool
    structured_output_compatible: bool
    context_sufficient: bool
    approved: bool
    quality_score: Decimal
    latency_score: Decimal
    cost_score: Decimal
    free_tier_score: Decimal
    rate_limit_headroom: Decimal


@dataclass(frozen=True)
class ModelRouteDecision:
    selected_model_profile_id: str | None
    eligible_model_profile_ids: tuple[str, ...]
    rejected: tuple[tuple[str, tuple[str, ...]], ...]


def choose_model(candidates: list[ModelCandidate]) -> ModelRouteDecision:
    eligible: list[ModelCandidate] = []
    rejected: list[tuple[str, tuple[str, ...]]] = []

    for candidate in candidates:
        checks = {
            "ROLE_UNSUPPORTED": candidate.role_supported,
            "PRIVACY_INCOMPATIBLE": candidate.privacy_compatible,
            "RETENTION_INCOMPATIBLE": candidate.retention_compatible,
            "CREDENTIAL_INVALID": candidate.credential_valid,
            "MODEL_UNHEALTHY": candidate.healthy,
            "STRUCTURED_OUTPUT_INCOMPATIBLE": candidate.structured_output_compatible,
            "CONTEXT_INSUFFICIENT": candidate.context_sufficient,
            "MODEL_NOT_APPROVED": candidate.approved,
        }
        reasons = tuple(sorted(
            reason for reason, passed in checks.items() if not passed
        ))
        scores = (
            candidate.quality_score,
            candidate.latency_score,
            candidate.cost_score,
            candidate.free_tier_score,
            candidate.rate_limit_headroom,
        )
        if any(score < 0 or score > 1 for score in scores):
            raise ValueError("model ranking scores must be in [0, 1]")
        if reasons:
            rejected.append((candidate.model_profile_id, reasons))
        else:
            eligible.append(candidate)

    if not eligible:
        return ModelRouteDecision(None, (), tuple(sorted(rejected)))

    def score(candidate: ModelCandidate) -> Decimal:
        return (
            Decimal("0.35") * candidate.quality_score
            + Decimal("0.15") * candidate.latency_score
            + Decimal("0.20") * candidate.cost_score
            + Decimal("0.15") * candidate.free_tier_score
            + Decimal("0.15") * candidate.rate_limit_headroom
        )

    ranked = sorted(
        eligible,
        key=lambda item: (score(item), item.model_profile_id),
        reverse=True,
    )
    return ModelRouteDecision(
        selected_model_profile_id=ranked[0].model_profile_id,
        eligible_model_profile_ids=tuple(
            item.model_profile_id for item in ranked
        ),
        rejected=tuple(sorted(rejected)),
    )
