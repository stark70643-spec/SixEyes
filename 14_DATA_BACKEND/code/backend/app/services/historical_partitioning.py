"""Deterministic historical partition-key generation."""

from __future__ import annotations

from datetime import datetime


def partition_keys(
    *,
    dataset_family: str,
    layer: str,
    source_id: str,
    instrument: str,
    contract: str,
    data_type: str,
    event_time: datetime,
    hourly: bool,
) -> dict[str, str]:
    if instrument not in {"NQ", "GC"}:
        raise ValueError("instrument must be NQ or GC")
    if not contract:
        raise ValueError("actual contract is required")
    result = {
        "dataset_family": dataset_family,
        "layer": layer,
        "source_id": source_id,
        "instrument": instrument,
        "contract": contract,
        "data_type": data_type,
        "date": event_time.date().isoformat(),
    }
    if hourly:
        result["hour"] = f"{event_time.hour:02d}"
    return result


def stable_partition_path(keys: dict[str, str]) -> str:
    required = (
        "dataset_family",
        "layer",
        "source_id",
        "instrument",
        "contract",
        "data_type",
        "date",
    )
    missing = [key for key in required if key not in keys]
    if missing:
        raise ValueError(f"missing partition keys: {missing}")
    ordered = list(required)
    if "hour" in keys:
        ordered.append("hour")
    return "/".join(f"{key}={keys[key]}" for key in ordered)
