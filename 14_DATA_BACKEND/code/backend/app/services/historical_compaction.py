"""Historical compaction verification helpers."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CompactionVerification:
    valid: bool
    reason_codes: tuple[str, ...]


def verify_compaction(
    *,
    input_partition_ids: list[str],
    input_record_count: int,
    output_record_count: int,
    input_schema_versions: set[str],
    output_schema_version: str,
    deduplication_policy: str,
    output_checksum: str,
) -> CompactionVerification:
    reasons: set[str] = set()
    if not input_partition_ids:
        reasons.add("NO_INPUT_PARTITIONS")
    if input_record_count < 0 or output_record_count < 0:
        reasons.add("INVALID_RECORD_COUNT")
    if len(input_schema_versions) != 1:
        reasons.add("INPUT_SCHEMA_MISMATCH")
    elif output_schema_version not in input_schema_versions:
        reasons.add("OUTPUT_SCHEMA_MISMATCH")
    if deduplication_policy == "NONE" and input_record_count != output_record_count:
        reasons.add("RECORD_COUNT_CHANGED")
    if not output_checksum:
        reasons.add("MISSING_OUTPUT_CHECKSUM")
    return CompactionVerification(
        valid=not reasons,
        reason_codes=tuple(sorted(reasons)),
    )
