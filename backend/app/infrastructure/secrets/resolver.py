"""Resolution of secret **references** into secret values, at the point of use.

Authority: `SIXEYES-CONFIG-DI-001` — configuration stores secret *references*, never
secret values; startup fails closed when a reference cannot be resolved.

The grammar itself lives in :mod:`app.core.references` and is not duplicated here.
This module only performs the lookup:

``env:NAME``    -> value of environment variable ``NAME``
``file:/path``  -> contents of the file at ``/path`` (trailing newline stripped)
``vault:PATH``  -> **not resolvable yet**. Vault integration is a later milestone
                   (`SIXEYES-CONFIG-DI-001`: credentials never leave Vault in
                   plaintext). Rather than fake a resolution or fall back to a
                   default, this fails closed with an explicit, actionable error.

Nothing here logs, echoes, or embeds a resolved value in an error message: an error
names the *reference*, never the secret.
"""

from __future__ import annotations

import os
from collections.abc import Mapping
from pathlib import Path

from app.core.errors import ConfigError
from app.core.references import validate_reference


class SecretResolutionError(ConfigError):
    """Raised when a valid reference cannot be resolved to a value (fail closed)."""


def resolve_reference(reference: str, env: Mapping[str, str] | None = None) -> str:
    """Resolve a secret reference to its value, or fail closed.

    The reference is validated against the canonical grammar first, so a malformed or
    credential-bearing value is rejected before any lookup is attempted.
    """
    validate_reference(reference)  # raises ValueError on malformed / inline credential
    environ = os.environ if env is None else env

    if reference.startswith("env:"):
        name = reference[len("env:") :]
        value = environ.get(name)
        if value is None or value == "":
            raise SecretResolutionError(
                f"secret reference {reference!r} is unresolved: environment variable "
                f"{name!r} is not set or is empty"
            )
        return value

    if reference.startswith("file:"):
        path = Path(reference[len("file:") :])
        try:
            content = path.read_text(encoding="utf-8")
        except OSError as exc:
            raise SecretResolutionError(
                f"secret reference {reference!r} is unresolved: cannot read the file "
                f"({exc.__class__.__name__})"
            ) from exc
        value = content.rstrip("\n")
        if value == "":
            raise SecretResolutionError(
                f"secret reference {reference!r} is unresolved: the file is empty"
            )
        return value

    if reference.startswith("vault:"):
        raise SecretResolutionError(
            f"secret reference {reference!r} cannot be resolved: the Vault client is "
            "not part of Milestone 0. Vault-backed resolution arrives with the Vault "
            "integration milestone. For local development and migrations, use an "
            "'env:' or 'file:' reference. No default or fallback is provided by design."
        )

    # Unreachable: validate_reference() permits only the three schemes above. Kept as a
    # fail-closed backstop so a future scheme cannot silently resolve to nothing.
    raise SecretResolutionError(f"secret reference {reference!r} uses an unsupported scheme")
