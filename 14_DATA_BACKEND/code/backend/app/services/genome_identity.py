"""Genome, Campaign, and Generation identity helpers."""

from __future__ import annotations

import re


GENOME_PATTERN = re.compile(r"^#[A-Za-z0-9]{3,}$")
CAMPAIGN_PATTERN = re.compile(r"^#CAMP-([0-9]{2,})$")
GENERATION_PATTERN = re.compile(r"^GEN-([0-9]{2,})$")


def valid_genome_id(value: str) -> bool:
    return bool(GENOME_PATTERN.fullmatch(value))


def next_campaign_id(existing_ids: list[str]) -> str:
    numbers = []
    for value in existing_ids:
        match = CAMPAIGN_PATTERN.fullmatch(value)
        if not match:
            raise ValueError(f"invalid Campaign ID: {value}")
        numbers.append(int(match.group(1)))
    next_number = max(numbers, default=0) + 1
    return f"#CAMP-{next_number:02d}"


def next_generation_id(existing_ids: list[str]) -> str:
    numbers = []
    for value in existing_ids:
        match = GENERATION_PATTERN.fullmatch(value)
        if not match:
            raise ValueError(f"invalid Generation ID: {value}")
        numbers.append(int(match.group(1)))
    next_number = max(numbers, default=0) + 1
    return f"GEN-{next_number:02d}"
