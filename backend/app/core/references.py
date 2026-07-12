"""Secret-reference validation with scheme-specific grammar.

Governed by SIXEYES-CONFIG-DI-001 (configuration stores secret *references*, never
secret values). Pure standard library so the security-critical logic is
independently testable without Pydantic.

A reference MUST use exactly one of three schemes, each with its own grammar. An
arbitrary non-empty target is **not** sufficient.

``env:<NAME>``
    ``NAME`` matches a canonical environment-variable name: ``[A-Z_][A-Z0-9_]*``.

``vault:<path>``
    A normalized logical path (e.g. ``secret/data/master``). No URL scheme, no
    empty / ``.`` / ``..`` path components, no query, fragment, userinfo,
    whitespace, or control characters.

``file:<path>``
    An absolute filesystem path (e.g. ``/run/secrets/key``). No URL scheme, no
    ``.`` / ``..`` traversal components, no query, fragment, whitespace, or
    control characters.

Universally rejected: bare values, empty scheme targets, whitespace/control
characters, and credential-bearing URLs.

Error messages never echo the submitted value, so a secret accidentally placed in
a reference field is not leaked through logs.
"""

from __future__ import annotations

import re
from collections.abc import Callable

ALLOWED_SCHEMES: tuple[str, ...] = ("env:", "vault:", "file:")

# Any whitespace or ASCII control character (incl. DEL) is prohibited anywhere.
_CONTROL_OR_WS_RE = re.compile(r"[\s\x00-\x1f\x7f]")

# Indicators of an inline credential rather than a reference.
_INLINE_SECRET_RE = re.compile(
    r"(//[^/@\s]*:[^/@\s]*@)"  # userinfo with credentials in a URL
    r"|(password\s*=)"
    r"|(passwd\s*=)"
    r"|(secret\s*=)"
    r"|(token\s*=)"
    r"|(api[_-]?key\s*=)",
    re.IGNORECASE,
)

# Canonical POSIX-style environment variable name.
_ENV_NAME_RE = re.compile(r"^[A-Z_][A-Z0-9_]*$")

# A nested URL scheme inside a target, e.g. "vault:https://host/x".
_NESTED_SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.\-]*:")

_TRAVERSAL_COMPONENTS = frozenset({"", ".", ".."})


def _reject_query_fragment_userinfo(target: str) -> None:
    if "?" in target:
        raise ValueError("reference target must not contain a query")
    if "#" in target:
        raise ValueError("reference target must not contain a fragment")
    if "@" in target:
        raise ValueError("reference target must not contain userinfo")


def _validate_env_target(target: str) -> None:
    if not _ENV_NAME_RE.match(target):
        raise ValueError("env: target must be a canonical environment variable name")


def _validate_vault_target(target: str) -> None:
    if _NESTED_SCHEME_RE.match(target):
        raise ValueError("vault: target must not contain a URL scheme")
    _reject_query_fragment_userinfo(target)
    if target.startswith("/"):
        raise ValueError("vault: target must be a normalized logical path")
    for component in target.split("/"):
        if component in _TRAVERSAL_COMPONENTS:
            raise ValueError("vault: target must not contain empty or traversal parts")


def _validate_file_target(target: str) -> None:
    if _NESTED_SCHEME_RE.match(target):
        raise ValueError("file: target must not contain a URL scheme")
    _reject_query_fragment_userinfo(target)
    if not target.startswith("/"):
        raise ValueError("file: target must be an absolute filesystem path")
    for component in target.split("/")[1:]:
        if component in _TRAVERSAL_COMPONENTS:
            raise ValueError("file: target must not contain empty or traversal parts")


_VALIDATORS: dict[str, Callable[[str], None]] = {
    "env:": _validate_env_target,
    "vault:": _validate_vault_target,
    "file:": _validate_file_target,
}


def validate_reference(value: object) -> str:
    """Return ``value`` if it is a valid secret reference; else raise ValueError.

    The error message never includes the submitted value.
    """
    if not isinstance(value, str) or value == "":
        raise ValueError("reference must be a non-empty string")
    if _CONTROL_OR_WS_RE.search(value):
        raise ValueError("reference must not contain whitespace or control characters")
    if _INLINE_SECRET_RE.search(value):
        raise ValueError("reference must not contain an inline credential")

    for scheme in ALLOWED_SCHEMES:
        if value.startswith(scheme):
            target = value[len(scheme) :]
            if target == "":
                raise ValueError("reference target must not be empty")
            _VALIDATORS[scheme](target)
            return value

    raise ValueError("reference must use one of the env:/vault:/file: schemes")
