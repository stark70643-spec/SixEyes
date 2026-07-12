"""Architecture-stage compaction verification tests."""

from app.services.historical_compaction import verify_compaction


def test_valid_no_dedup_compaction() -> None:
    result = verify_compaction(
        input_partition_ids=["P-1", "P-2"],
        input_record_count=100,
        output_record_count=100,
        input_schema_versions={"v1"},
        output_schema_version="v1",
        deduplication_policy="NONE",
        output_checksum="abc",
    )
    assert result.valid


def test_record_loss_rejected() -> None:
    result = verify_compaction(
        input_partition_ids=["P-1"],
        input_record_count=100,
        output_record_count=99,
        input_schema_versions={"v1"},
        output_schema_version="v1",
        deduplication_policy="NONE",
        output_checksum="abc",
    )
    assert not result.valid
    assert "RECORD_COUNT_CHANGED" in result.reason_codes


def test_schema_mismatch_rejected() -> None:
    result = verify_compaction(
        input_partition_ids=["P-1", "P-2"],
        input_record_count=100,
        output_record_count=100,
        input_schema_versions={"v1", "v2"},
        output_schema_version="v2",
        deduplication_policy="NONE",
        output_checksum="abc",
    )
    assert not result.valid
