"""Architecture-stage historical manifest tests."""

from app.services.historical_manifest import (
    PartitionDigest,
    dataset_checksum,
    verify_manifest,
)


def test_checksum_is_order_independent_for_partition_list() -> None:
    metadata = {"dataset_id": "D-1", "schema": "v1"}
    a = dataset_checksum(
        partition_digests=[
            PartitionDigest("P-2", "b"),
            PartitionDigest("P-1", "a"),
        ],
        semantic_metadata=metadata,
    )
    b = dataset_checksum(
        partition_digests=[
            PartitionDigest("P-1", "a"),
            PartitionDigest("P-2", "b"),
        ],
        semantic_metadata=metadata,
    )
    assert a == b


def test_manifest_verification() -> None:
    metadata = {"dataset_id": "D-1"}
    checksum = dataset_checksum(
        partition_digests=[PartitionDigest("P-1", "a")],
        semantic_metadata=metadata,
    )
    assert verify_manifest(
        partition_ids=["P-1"],
        partition_checksums={"P-1": "a"},
        expected_dataset_checksum=checksum,
        semantic_metadata=metadata,
    )


def test_manifest_rejects_mismatched_partition_map() -> None:
    assert not verify_manifest(
        partition_ids=["P-1"],
        partition_checksums={"P-2": "a"},
        expected_dataset_checksum="x",
        semantic_metadata={},
    )
