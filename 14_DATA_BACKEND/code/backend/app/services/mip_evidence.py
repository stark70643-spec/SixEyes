"""Conservative MIP evidence propagation helpers.

Architecture-stage implementation.
"""

from dataclasses import dataclass
from typing import Iterable

from app.schemas.mip_contracts import (
    CertificationState,
    EvidenceEnvelope,
    FreshnessState,
    ProviderHealthState,
    QualityState,
)


@dataclass(frozen=True)
class EvidenceDecision:
    certification_state: CertificationState
    confidence_ceiling: float
    warnings: tuple[str, ...]
    reasons: tuple[str, ...]


def evaluate_evidence(
    evidence: Iterable[EvidenceEnvelope],
    *,
    required_evidence_ids: set[str],
) -> EvidenceDecision:
    items = list(evidence)
    by_id = {item.evidence_id: item for item in items}
    missing = sorted(required_evidence_ids - set(by_id))
    if missing:
        return EvidenceDecision(
            certification_state=CertificationState.REJECTED,
            confidence_ceiling=0.0,
            warnings=(),
            reasons=(f"Missing required evidence: {', '.join(missing)}",),
        )

    required = [by_id[evidence_id] for evidence_id in required_evidence_ids]
    if any(item.quality_state == QualityState.FAIL for item in required):
        return EvidenceDecision(
            certification_state=CertificationState.REJECTED,
            confidence_ceiling=0.0,
            warnings=(),
            reasons=("Required evidence failed quality validation.",),
        )

    if any(
        item.freshness_state in {FreshnessState.STALE, FreshnessState.EXPIRED}
        for item in required
    ):
        return EvidenceDecision(
            certification_state=CertificationState.STALE,
            confidence_ceiling=min(item.confidence for item in required),
            warnings=(),
            reasons=("Required evidence is stale or expired.",),
        )

    if any(
        item.provider_health_state in {
            ProviderHealthState.CRITICAL,
            ProviderHealthState.FAILED,
            ProviderHealthState.DISABLED,
        }
        for item in required
    ):
        return EvidenceDecision(
            certification_state=CertificationState.DEGRADED,
            confidence_ceiling=min(item.confidence for item in required),
            warnings=("Required provider capability is unavailable.",),
            reasons=("Provider health prevents full certification.",),
        )

    warnings = tuple(
        warning
        for item in required
        for warning in item.warnings
    )
    confidence_ceiling = min(item.confidence for item in required)
    state = (
        CertificationState.CERTIFIED_WITH_WARNINGS
        if warnings
        else CertificationState.CERTIFIED
    )
    return EvidenceDecision(
        certification_state=state,
        confidence_ceiling=confidence_ceiling,
        warnings=warnings,
        reasons=("Evidence requirements satisfied.",),
    )
