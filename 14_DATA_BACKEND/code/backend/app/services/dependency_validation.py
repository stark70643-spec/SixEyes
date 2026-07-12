"""Deterministic dependency validation."""

from __future__ import annotations
from dataclasses import dataclass


@dataclass(frozen=True)
class Dependency:
    dependency_id: str
    dependency_class: str
    available: bool
    healthy: bool
    rights_valid: bool = True


@dataclass(frozen=True)
class DependencyResult:
    eligible: bool
    hard_failures: tuple[str, ...]
    warnings: tuple[str, ...]


def validate_dependencies(dependencies: list[Dependency]) -> DependencyResult:
    hard: set[str] = set()
    warnings: set[str] = set()
    for d in dependencies:
        if not d.rights_valid and d.dependency_class in {"HARD_REQUIRED", "SOFT_REQUIRED", "FALLBACK"}:
            hard.add(f"RIGHTS_INVALID:{d.dependency_id}")
            continue
        if d.dependency_class == "HARD_REQUIRED":
            if not d.available:
                hard.add(f"HARD_UNAVAILABLE:{d.dependency_id}")
            elif not d.healthy:
                hard.add(f"HARD_UNHEALTHY:{d.dependency_id}")
        elif d.dependency_class == "SOFT_REQUIRED":
            if not d.available or not d.healthy:
                warnings.add(f"SOFT_DEGRADED:{d.dependency_id}")
        elif d.dependency_class in {"OPTIONAL", "SHADOW", "RESEARCH_ONLY"}:
            if not d.available or not d.healthy:
                warnings.add(f"OPTIONAL_UNAVAILABLE:{d.dependency_id}")
        elif d.dependency_class == "FALLBACK":
            if not d.available or not d.healthy:
                warnings.add(f"FALLBACK_UNAVAILABLE:{d.dependency_id}")
        else:
            hard.add(f"UNKNOWN_DEPENDENCY_CLASS:{d.dependency_id}")
    return DependencyResult(not hard, tuple(sorted(hard)), tuple(sorted(warnings)))
