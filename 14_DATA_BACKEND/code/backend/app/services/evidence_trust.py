"""Conservative deterministic evidence-trust scoring."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class TrustDimensions:
    source_quality: Decimal
    freshness: Decimal
    integrity: Decimal
    methodology_quality: Decimal
    provenance_completeness: Decimal
    reproducibility: Decimal
    licensing_validity: Decimal
    security_validity: Decimal


@dataclass(frozen=True)
class TrustPenalties:
    conflict_penalty: Decimal = Decimal("0")
    drift_penalty: Decimal = Decimal("0")
    health_penalty: Decimal = Decimal("0")


@dataclass(frozen=True)
class TrustResult:
    score: Decimal
    level: str
    usable: bool
    reason_codes: tuple[str, ...]


def _validate_unit(value: Decimal, name: str) -> None:
    if value < 0 or value > 1:
        raise ValueError(f"{name} must be within [0, 1]")


def assess_trust(
    *,
    dimensions: TrustDimensions,
    penalties: TrustPenalties,
    minimum_trust: Decimal,
    required: bool,
    available: bool = True,
    rejected: bool = False,
) -> TrustResult:
    _validate_unit(minimum_trust, "minimum_trust")
    values = dimensions.__dict__
    for name, value in values.items():
        _validate_unit(value, name)
    for name, value in penalties.__dict__.items():
        _validate_unit(value, name)

    if rejected:
        return TrustResult(
            score=Decimal("0"),
            level="REJECTED",
            usable=False,
            reason_codes=("EVIDENCE_REJECTED",),
        )
    if not available:
        return TrustResult(
            score=Decimal("0"),
            level="UNAVAILABLE",
            usable=False,
            reason_codes=("REQUIRED_EVIDENCE_UNAVAILABLE",) if required else ("OPTIONAL_EVIDENCE_UNAVAILABLE",),
        )

    base = min(values.values())
    total_penalty = sum(penalties.__dict__.values(), Decimal("0"))
    score = max(Decimal("0"), base - total_penalty)

    if score >= Decimal("0.90"):
        level = "VERIFIED"
    elif score >= Decimal("0.80"):
        level = "HIGH"
    elif score >= Decimal("0.65"):
        level = "MODERATE"
    elif score >= Decimal("0.40"):
        level = "LOW"
    else:
        level = "UNTRUSTED"

    usable = score >= minimum_trust
    reasons = () if usable else ("TRUST_BELOW_MINIMUM",)
    return TrustResult(
        score=score,
        level=level,
        usable=usable,
        reason_codes=reasons,
    )
