"""Terminal navigation authorization and capability filtering."""

from __future__ import annotations
from dataclasses import dataclass


@dataclass(frozen=True)
class Page:
    page_id: str
    route: str
    permissions: frozenset[str]
    capabilities: frozenset[str]


def visible_pages(*, pages: list[Page], user_permissions: set[str], available_capabilities: set[str]) -> list[str]:
    visible = []
    for page in pages:
        if not page.route.startswith("/"):
            raise ValueError(f"invalid route for {page.page_id}")
        if not page.permissions.issubset(user_permissions):
            continue
        if not page.capabilities.issubset(available_capabilities):
            continue
        visible.append(page.page_id)
    return sorted(visible)
