"""Deterministic stable layout helper for Genome Deck nodes."""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import math


@dataclass(frozen=True)
class Position:
    x: float
    y: float
    z: float


def stable_position(
    *,
    node_id: str,
    category_index: int,
    category_count: int,
    radius: float = 100.0,
) -> Position:
    if category_count <= 0:
        raise ValueError("category_count must be positive")
    if category_index < 0 or category_index >= category_count:
        raise ValueError("invalid category index")
    digest = hashlib.sha256(node_id.encode("utf-8")).digest()
    fraction_a = int.from_bytes(digest[:8], "big") / (2**64 - 1)
    fraction_b = int.from_bytes(digest[8:16], "big") / (2**64 - 1)

    anchor_angle = 2 * math.pi * category_index / category_count
    local_angle = 2 * math.pi * fraction_a
    local_radius = radius * (0.15 + 0.35 * fraction_b)
    anchor_radius = radius * 0.65

    x = anchor_radius * math.cos(anchor_angle) + local_radius * math.cos(local_angle)
    y = anchor_radius * math.sin(anchor_angle) + local_radius * math.sin(local_angle)
    z = radius * (fraction_a - 0.5) * 0.2
    return Position(x=x, y=y, z=z)
