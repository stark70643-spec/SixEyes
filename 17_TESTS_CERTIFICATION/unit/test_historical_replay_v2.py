"""Architecture-stage replay validation tests."""

from datetime import UTC, datetime, timedelta

from app.services.historical_replay import (
    DatasetInput,
    historical_event_visible,
    validate_replay_inputs,
)


def test_ready_dataset_with_coverage_is_valid() -> None:
    now = datetime.now(UTC)
    result = validate_replay_inputs(
        datasets=[
            DatasetInput(
                manifest_id="M-1",
                readiness="READY",
                critical_quality_failure=False,
                replay_rights_valid=True,
                start_time=now - timedelta(days=1),
                end_time=now + timedelta(days=1),
            )
        ],
        requested_start=now,
        requested_end=now + timedelta(hours=1),
    )
    assert result.valid


def test_invalid_rights_block_replay() -> None:
    now = datetime.now(UTC)
    result = validate_replay_inputs(
        datasets=[
            DatasetInput(
                manifest_id="M-1",
                readiness="READY",
                critical_quality_failure=False,
                replay_rights_valid=False,
                start_time=now - timedelta(days=1),
                end_time=now + timedelta(days=1),
            )
        ],
        requested_start=now,
        requested_end=now + timedelta(hours=1),
    )
    assert not result.valid
    assert "REPLAY_RIGHTS_INVALID:M-1" in result.reason_codes


def test_future_event_is_not_visible() -> None:
    now = datetime.now(UTC)
    assert not historical_event_visible(
        event_first_seen_time=now + timedelta(minutes=1),
        replay_clock_time=now,
    )
