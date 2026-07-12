"""Credential metadata and access-policy helpers.

This module never handles secret plaintext.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class CredentialMetadata:
    credential_reference: str
    status: str
    allowed_capabilities: tuple[str, ...]
    allowed_environments: tuple[str, ...]
    expires_at: datetime | None


def credential_usable(
    *,
    metadata: CredentialMetadata,
    capability: str,
    environment: str,
    now: datetime,
) -> bool:
    if metadata.status not in {"ACTIVE", "VALID"}:
        return False
    if capability not in metadata.allowed_capabilities:
        return False
    if environment not in metadata.allowed_environments:
        return False
    if metadata.expires_at is not None and metadata.expires_at <= now:
        return False
    return True


def safe_display(metadata: CredentialMetadata) -> dict[str, object]:
    return {
        "credential_reference": metadata.credential_reference,
        "status": metadata.status,
        "allowed_capabilities": list(metadata.allowed_capabilities),
        "allowed_environments": list(metadata.allowed_environments),
        "expires_at": (
            metadata.expires_at.isoformat()
            if metadata.expires_at is not None
            else None
        ),
    }
