"""Fail-closed parsing of ``SIXEYES_*`` environment configuration keys.

Governed by SIXEYES-CONFIG-DI-001 (startup fails closed on invalid configuration).
Pure standard library so the logic is independently testable without Pydantic.

Canonical key grammar::

    SIXEYES_<SEGMENT>[__<SEGMENT>...]=<value>

- The prefix is exactly ``SIXEYES_`` (uppercase).
- Segments are separated by a double underscore ``__``.
- Each segment matches ``[A-Z0-9]+(_[A-Z0-9]+)*`` — uppercase, no empty segment,
  no leading/trailing single underscore.

Every malformed ``SIXEYES*`` variable is **rejected** with ``ConfigError``. Nothing
is silently normalized, skipped, or overwritten. Specifically rejected:

- ``SIXEYES_`` (no path),
- empty path segments (``SIXEYES_DATABASE____POOL_SIZE``),
- leading separators (``SIXEYES___ENVIRONMENT``),
- non-canonical casing (``sixeyes_environment``, ``SIXEYES_Database__Pool_Size``),
- two raw variables resolving to the same normalized path,
- scalar-versus-nested collisions (``SIXEYES_DATABASE`` and
  ``SIXEYES_DATABASE__POOL_SIZE``).

Error messages name the offending **key**, never the value, so a secret placed in
a configuration value is not leaked through logs.
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Mapping
from typing import Any

from app.core.errors import ConfigError

ENV_PREFIX = "SIXEYES_"
ENV_SECTION_SEP = "__"

_SEGMENT_RE = re.compile(r"^[A-Z0-9]+(_[A-Z0-9]+)*$")


def _is_sixeyes_key(raw_key: str) -> bool:
    """True if the key is intended as SixEyes configuration (any casing)."""
    return raw_key.upper().startswith("SIXEYES")


def _normalized_path(raw_key: str) -> tuple[str, ...]:
    """Validate a raw key and return its normalized path. Fails closed."""
    if raw_key != raw_key.upper():
        raise ConfigError(f"non-canonical casing in configuration key: {raw_key!r}")
    if not raw_key.startswith(ENV_PREFIX):
        raise ConfigError(f"malformed configuration key: {raw_key!r}")

    rest = raw_key[len(ENV_PREFIX) :]
    if rest == "":
        raise ConfigError(f"configuration key has no path: {raw_key!r}")

    segments = rest.split(ENV_SECTION_SEP)
    for segment in segments:
        if segment == "":
            raise ConfigError(f"empty path segment in configuration key: {raw_key!r}")
        if not _SEGMENT_RE.match(segment):
            raise ConfigError(f"invalid path segment in configuration key: {raw_key!r}")
    return tuple(segment.lower() for segment in segments)


def _check_prefix_collisions(paths: dict[tuple[str, ...], str]) -> None:
    """Reject a scalar key that is also used as a nested path prefix."""
    ordered = sorted(paths)
    for index, path in enumerate(ordered):
        for other in ordered[index + 1 :]:
            if other[: len(path)] == path:
                key_a, key_b = paths[path], paths[other]
                raise ConfigError(f"conflicting scalar and nested keys: {key_a!r} vs {key_b!r}")


def parse_environment_items(items: Iterable[tuple[str, str]]) -> dict[str, Any]:
    """Parse ``(key, value)`` pairs into a nested dict, failing closed.

    Raises ``ConfigError`` on any malformed key, duplicate normalized path, or
    scalar-versus-nested collision. Nothing is silently normalized, skipped, or
    overwritten.
    """
    paths: dict[tuple[str, ...], str] = {}
    values: dict[tuple[str, ...], str] = {}

    for raw_key, value in items:
        if not _is_sixeyes_key(raw_key):
            continue
        path = _normalized_path(raw_key)
        if path in paths:
            raise ConfigError(f"duplicate config path: {paths[path]!r} vs {raw_key!r}")
        paths[path] = raw_key
        values[path] = value

    _check_prefix_collisions(paths)

    out: dict[str, Any] = {}
    for path, value in values.items():
        node = out
        for key in path[:-1]:
            node = node.setdefault(key, {})
        node[path[-1]] = value
    return out


def parse_environment_profile(env: Mapping[str, str]) -> dict[str, Any]:
    """Parse ``SIXEYES_*`` environment variables into a nested dict, failing closed."""
    return parse_environment_items(env.items())
