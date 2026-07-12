"""Architecture-stage options contract tests."""

from datetime import UTC, datetime

import pytest
from pydantic import ValidationError

from app.schemas.options_contracts import OptionContractSnapshot


def test_open_interest_requires_as_of_timestamp() -> None:
    with pytest.raises(ValidationError):
        OptionContractSnapshot(
            option_contract_id="OPT-001",
            open_interest=100,
            field_timestamps={},
        )


def test_crossed_quote_is_rejected_without_explicit_state() -> None:
    with pytest.raises(ValidationError):
        OptionContractSnapshot(
            option_contract_id="OPT-001",
            bid=5.0,
            ask=4.5,
            field_timestamps={
                "bid": datetime.now(UTC),
                "ask": datetime.now(UTC),
            },
        )
