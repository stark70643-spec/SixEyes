"""Core error types.

Governed by SIXEYES-CONFIG-DI-001 (startup fails closed) and
SIXEYES-ARCH-REPO-001. Core depends on nothing above it.
"""

from __future__ import annotations


class SixEyesError(Exception):
    """Base class for all SixEyes core errors."""


class ConfigError(SixEyesError):
    """Raised when configuration is missing, malformed, or prohibited.

    Startup fails closed: any ConfigError must prevent the application from
    starting rather than proceeding with partial or unsafe configuration.
    """


class IdError(SixEyesError):
    """Raised when an identifier cannot be produced or is invalid."""
