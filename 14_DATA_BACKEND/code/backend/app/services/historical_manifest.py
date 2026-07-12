"""Deterministic Historical Dataset manifest checksums."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass


@dataclass(frozen=True)
class PartitionDigest:
    partition_id: str
    checksum: str


def canonical_json(value: object) -> str:
    return json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    )


def dataset_checksum(
    *,
    partition_digests: list[PartitionDigest],
    semantic_metadata: dict[str, object],
) -> str:
    ordered = sorted(
        (
            {
                "partition_id": item.partition_id,
                "checksum": item.checksum,
            }
            for item in partition_digests
        ),
        key=lambda item: item["partition_id"],
    )
    payload = {
        "partitions": ordered,
        "semantic_metadata": semantic_metadata,
    }
    return hashlib.sha256(
        canonical_json(payload).encode("utf-8")
    ).hexdigest()


def verify_manifest(
    *,
    partition_ids: list[str],
    partition_checksums: dict[str, str],
    expected_dataset_checksum: str,
    semantic_metadata: dict[str, object],
) -> bool:
    if set(partition_ids) != set(partition_checksums):
        return False
    actual = dataset_checksum(
        partition_digests=[
            PartitionDigest(partition_id=item, checksum=partition_checksums[item])
            for item in partition_ids
        ],
        semantic_metadata=semantic_metadata,
    )
    return actual == expected_dataset_checksum
