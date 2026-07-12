"""Deterministic system-readiness aggregation."""

from __future__ import annotations
from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class DomainResult:
    domain: str
    required: bool
    state: str
    score: Decimal
    hard_failures: tuple[str, ...] = ()
    warnings: tuple[str, ...] = ()


@dataclass(frozen=True)
class ReadinessResult:
    state: str
    score: Decimal
    hard_failures: tuple[str, ...]
    warnings: tuple[str, ...]


def assess_readiness(results: list[DomainResult], ready_threshold: Decimal = Decimal("85")) -> ReadinessResult:
    if not results:
        return ReadinessResult("UNKNOWN", Decimal("0"), ("NO_DOMAIN_RESULTS",), ())
    for r in results:
        if r.score < 0 or r.score > 100:
            raise ValueError("domain score must be in [0,100]")
    hard: set[str] = set()
    warnings: set[str] = set()
    required_scores: list[Decimal] = []
    for r in results:
        if r.required:
            required_scores.append(r.score)
            if r.hard_failures or r.state in {"BLOCKED", "FAILED", "UNKNOWN"}:
                hard.update(f"{r.domain}:{x}" for x in (r.hard_failures or (r.state,)))
        warnings.update(f"{r.domain}:{x}" for x in r.warnings)
        if not r.required and r.state not in {"READY", "HEALTHY"}:
            warnings.add(f"{r.domain}:OPTIONAL_{r.state}")
    score = min(required_scores) if required_scores else Decimal("0")
    if hard:
        state = "BLOCKED"
    elif score >= ready_threshold and not warnings:
        state = "READY"
    elif score >= Decimal("65"):
        state = "READY_WITH_WARNINGS"
    else:
        state = "NOT_READY"
    return ReadinessResult(state, score, tuple(sorted(hard)), tuple(sorted(warnings)))
