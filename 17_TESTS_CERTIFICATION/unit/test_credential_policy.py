"""Architecture-stage credential policy tests."""

from datetime import UTC, datetime, timedelta

from app.services.credential_policy import (
    CredentialMetadata,
    credential_usable,
    safe_display,
)


def _metadata() -> CredentialMetadata:
    return CredentialMetadata(
        credential_reference="CRED-1",
        status="VALID",
        allowed_capabilities=("CAP-A",),
        allowed_environments=("PROD",),
        expires_at=datetime.now(UTC) + timedelta(days=1),
    )


def test_credential_scope() -> None:
    now = datetime.now(UTC)
    assert credential_usable(
        metadata=_metadata(),
        capability="CAP-A",
        environment="PROD",
        now=now,
    )
    assert not credential_usable(
        metadata=_metadata(),
        capability="CAP-B",
        environment="PROD",
        now=now,
    )


def test_expired_credential_unusable() -> None:
    metadata = CredentialMetadata(
        credential_reference="CRED-1",
        status="VALID",
        allowed_capabilities=("CAP-A",),
        allowed_environments=("PROD",),
        expires_at=datetime.now(UTC) - timedelta(seconds=1),
    )
    assert not credential_usable(
        metadata=metadata,
        capability="CAP-A",
        environment="PROD",
        now=datetime.now(UTC),
    )


def test_safe_display_has_no_secret() -> None:
    payload = safe_display(_metadata())
    assert "secret" not in payload
    assert payload["credential_reference"] == "CRED-1"
