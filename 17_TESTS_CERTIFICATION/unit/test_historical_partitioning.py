"""Architecture-stage partition strategy tests."""

from datetime import UTC, datetime

from app.services.historical_partitioning import (
    partition_keys,
    stable_partition_path,
)


def test_actual_contract_required() -> None:
    try:
        partition_keys(
            dataset_family="MARKET_DATA",
            layer="RAW",
            source_id="SRC",
            instrument="NQ",
            contract="",
            data_type="TRADES",
            event_time=datetime.now(UTC),
            hourly=True,
        )
        assert False
    except ValueError:
        assert True


def test_hourly_path_is_stable() -> None:
    keys = partition_keys(
        dataset_family="MARKET_DATA",
        layer="RAW",
        source_id="SRC",
        instrument="GC",
        contract="GCZ6",
        data_type="TRADES",
        event_time=datetime(2026, 1, 2, 3, 4, tzinfo=UTC),
        hourly=True,
    )
    path = stable_partition_path(keys)
    assert path.endswith("date=2026-01-02/hour=03")
