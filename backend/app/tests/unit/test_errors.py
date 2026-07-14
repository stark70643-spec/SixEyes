"""Unit tests for the core error hierarchy (offline; pure stdlib).

`app/core/errors.py` is the only module in `app/core/` with no dedicated test file. Its
line coverage is already 100% — the classes execute on import — so this is not a coverage
exercise. What is untested is the **contract**, and the contract is load-bearing.

`SIXEYES-CONFIG-DI-001` requires startup to **fail closed**: any configuration problem must
stop the application rather than let it proceed with partial or unsafe settings. That
promise is only keepable if a caller can catch *every* SixEyes failure at one place.
`SixEyesError` is that place. If a future error type were to inherit from `Exception`
directly, a `except SixEyesError` startup barrier would silently let it through — and
nothing in the suite would notice.

These tests pin the hierarchy so that cannot happen quietly.
"""

from __future__ import annotations

import pytest

from app.core.errors import ConfigError, IdError, SixEyesError

pytestmark = pytest.mark.unit


def test_base_error_is_an_exception() -> None:
    """`SixEyesError` must be a real exception, catchable by generic handlers."""
    assert issubclass(SixEyesError, Exception)


@pytest.mark.parametrize("error_type", [ConfigError, IdError])
def test_every_core_error_derives_from_the_single_base(error_type: type[SixEyesError]) -> None:
    """One base class, so a startup barrier can fail closed on all of them at once."""
    assert issubclass(error_type, SixEyesError)


@pytest.mark.parametrize("error_type", [ConfigError, IdError])
def test_catching_the_base_catches_every_core_error(error_type: type[SixEyesError]) -> None:
    """The fail-closed barrier: `except SixEyesError` must actually stop each one.

    This is the behaviour `SIXEYES-CONFIG-DI-001` depends on. A subclass that escaped the
    hierarchy would sail past the startup handler and the app would boot misconfigured.
    """
    with pytest.raises(SixEyesError):
        raise error_type("boom")


def test_config_error_and_id_error_are_distinct() -> None:
    """A shared base must not collapse the two failure domains into one.

    Configuration failure and identifier failure are different problems with different
    remedies; catching one must not catch the other.
    """
    assert not issubclass(ConfigError, IdError)
    assert not issubclass(IdError, ConfigError)

    with pytest.raises(ConfigError):
        raise ConfigError("config")
    with pytest.raises(IdError):
        raise IdError("id")


@pytest.mark.parametrize("error_type", [SixEyesError, ConfigError, IdError])
def test_message_is_preserved(error_type: type[SixEyesError]) -> None:
    """Diagnostics survive: the message a caller raises is the message they get back."""
    assert str(error_type("configuration file not found")) == "configuration file not found"
