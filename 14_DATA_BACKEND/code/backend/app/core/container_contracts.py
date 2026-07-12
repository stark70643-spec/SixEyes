"""Dependency injection interfaces.

Architecture-stage code only.
"""

from __future__ import annotations

from typing import Protocol, TypeVar


T = TypeVar("T")


class ServiceResolver(Protocol):
    def resolve(self, interface: type[T]) -> T:
        """Resolve an implementation for an interface."""
        ...


class StartupCheck(Protocol):
    name: str

    async def check(self) -> None:
        """Raise a typed startup exception when the check fails."""
        ...


class ShutdownHook(Protocol):
    name: str

    async def shutdown(self) -> None:
        """Release resources safely."""
        ...
