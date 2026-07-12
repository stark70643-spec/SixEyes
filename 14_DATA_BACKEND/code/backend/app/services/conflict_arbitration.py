"""Conservative deterministic conflict arbitration."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Claim:
    claim_id: str
    authority_rank: int
    trust_score: Decimal
    primary_or_official: bool
    current: bool
    value_fingerprint: str


@dataclass(frozen=True)
class ArbitrationResult:
    state: str
    winning_claim_id: str | None
    rejected_claim_ids: tuple[str, ...]
    confidence: Decimal
    production_impact: str
    reason_codes: tuple[str, ...]


def arbitrate(
    *,
    claims: list[Claim],
    severity: str,
    minimum_authority_gap: int = 1,
    minimum_trust_gap: Decimal = Decimal("0.10"),
) -> ArbitrationResult:
    if len(claims) < 2:
        raise ValueError("conflict arbitration requires at least two claims")
    if len({claim.value_fingerprint for claim in claims}) < 2:
        return ArbitrationResult(
            state="RESOLVED",
            winning_claim_id=claims[0].claim_id,
            rejected_claim_ids=(),
            confidence=max(claim.trust_score for claim in claims),
            production_impact="NONE",
            reason_codes=("CLAIMS_SEMANTICALLY_EQUAL",),
        )

    ranked = sorted(
        claims,
        key=lambda claim: (
            claim.authority_rank,
            claim.primary_or_official,
            claim.current,
            claim.trust_score,
        ),
        reverse=True,
    )
    winner, runner_up = ranked[0], ranked[1]
    authority_gap = winner.authority_rank - runner_up.authority_rank
    trust_gap = winner.trust_score - runner_up.trust_score

    clear_winner = (
        winner.primary_or_official
        and winner.current
        and authority_gap >= minimum_authority_gap
        and trust_gap >= minimum_trust_gap
    )
    if clear_winner:
        return ArbitrationResult(
            state="RESOLVED",
            winning_claim_id=winner.claim_id,
            rejected_claim_ids=tuple(
                claim.claim_id for claim in claims
                if claim.claim_id != winner.claim_id
            ),
            confidence=winner.trust_score,
            production_impact="USE_WINNER_WITH_TRACE",
            reason_codes=("PRIMARY_HIGHER_AUTHORITY",),
        )

    critical = severity.upper() == "CRITICAL"
    return ArbitrationResult(
        state="REVIEW_REQUIRED" if critical else "UNRESOLVED",
        winning_claim_id=None,
        rejected_claim_ids=(),
        confidence=min(claim.trust_score for claim in claims),
        production_impact="BLOCK" if critical else "CAUTION",
        reason_codes=("NO_POLICY_CLEAR_WINNER",),
    )
