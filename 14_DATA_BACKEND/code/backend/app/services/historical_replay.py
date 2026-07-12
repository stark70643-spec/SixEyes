"""Replay-bundle validation helpers."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class DatasetInput:
    manifest_id: str
    readiness: str
    critical_quality_failure: bool
    replay_rights_valid: bool
    start_time: datetime
    end_time: datetime


@dataclass(frozen=True)
class ReplayValidation:
    valid: bool
    reason_codes: tuple[str, ...]
    warnings: tuple[str, ...]


def validate_replay_inputs(
    *,
    datasets: list[DatasetInput],
    requested_start: datetime,
    requested_end: datetime,
) -> ReplayValidation:
    reasons: set[str] = set()
    warnings: set[str] = set()
    if requested_end <= requested_start:
        reasons.add("INVALID_REPLAY_INTERVAL")
    if not datasets:
        reasons.add("NO_DATASETS")

    for dataset in datasets:
        if dataset.readiness not in {"READY", "READY_WITH_WARNINGS"}:
            reasons.add(f"DATASET_NOT_READY:{dataset.manifest_id}")
        if dataset.critical_quality_failure:
            reasons.add(f"CRITICAL_QUALITY_FAILURE:{dataset.manifest_id}")
        if not dataset.replay_rights_valid:
            reasons.add(f"REPLAY_RIGHTS_INVALID:{dataset.manifest_id}")
        if dataset.start_time > requested_start or dataset.end_time < requested_end:
            reasons.add(f"INSUFFICIENT_COVERAGE:{dataset.manifest_id}")
        if dataset.readiness == "READY_WITH_WARNINGS":
            warnings.add(f"DATASET_WARNINGS:{dataset.manifest_id}")

    return ReplayValidation(
        valid=not reasons,
        reason_codes=tuple(sorted(reasons)),
        warnings=tuple(sorted(warnings)),
    )


def historical_event_visible(
    *,
    event_first_seen_time: datetime,
    replay_clock_time: datetime,
) -> bool:
    return event_first_seen_time <= replay_clock_time
