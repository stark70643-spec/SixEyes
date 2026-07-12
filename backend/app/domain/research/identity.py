"""Research-domain identity: Genome, Campaign, and Generation public codes.

Authority
---------
Frozen RC1 Research schemas (``genome.schema.json``, ``campaign.schema.json``,
``generation.schema.json``, ``vault_entry.schema.json``) and the approved
**ACR-0001 — ID Namespace Reconciliation**.

Canonical grammars (authoritative)::

    Genome ID      ^#[A-Za-z0-9]{3,}$      case-SENSITIVE
    Campaign code  ^#CAMP-[0-9]{2,}$
    Generation code ^GEN-[0-9]{2,}$

Genome identity is **case-sensitive**. Submitted IDs are never uppercased,
lowercased, or case-folded. ``#ABC`` and ``#abc`` are distinct Genome IDs.
(ACR-0001 (c) resolves the frozen uppercase-only outlier in
``strategy_genome_contracts.py`` in favour of the mixed-case grammar above.)

Hard rules (ACR-0001)
---------------------
- These codes are created ONLY here, never by the generic
  ``app.core.ids.PrefixedIdGenerator`` (which rejects the ``GEN``/``CAMP``
  prefixes outright).
- ``#CAMP-01`` and ``GEN-01`` are **public Research codes, not database primary
  keys**. Their sequence numbers MUST NOT be used by business logic to infer
  chronology, lifecycle state, priority, or ownership. They are labels.
- Internal technical identity uses separate, distinctly named fields
  (``genome_record_id``, ``campaign_record_id``, ``generation_record_id``) holding
  opaque, time-sortable database identifiers per SIXEYES-DATA-DB-001 §5. A public
  Research code is never reused as an internal record identifier, and vice versa.
- Allocation of a new code MUST be transactional, concurrency-safe, and
  uniqueness-enforced. This module defines the allocation *logic* and the
  ``SequenceRegistry`` port; the transactional guarantee is provided by the
  infrastructure adapter that implements the port (database sequence / unique
  constraint), delivered with the Research milestone. No in-memory substitute is
  offered here, because an in-memory counter would silently violate the
  transactional requirement.
"""

from __future__ import annotations

import re
from typing import Final, Protocol, runtime_checkable

GENOME_ID_PATTERN: Final = re.compile(r"^#[A-Za-z0-9]{3,}$")
CAMPAIGN_CODE_PATTERN: Final = re.compile(r"^#CAMP-[0-9]{2,}$")
GENERATION_CODE_PATTERN: Final = re.compile(r"^GEN-[0-9]{2,}$")

CAMPAIGN_NAMESPACE: Final = "research.campaign"
GENERATION_NAMESPACE: Final = "research.generation"

_MIN_SEQUENCE_WIDTH: Final = 2


class ResearchIdError(ValueError):
    """Raised when a Research identifier is invalid or cannot be allocated."""


def validate_genome_id(value: str) -> str:
    """Return the Genome ID unchanged if valid. Case-sensitive; never case-folded."""
    if not isinstance(value, str) or not GENOME_ID_PATTERN.fullmatch(value):
        raise ResearchIdError("invalid Genome ID")
    return value


def validate_campaign_code(value: str) -> str:
    """Return the Campaign code unchanged if valid."""
    if not isinstance(value, str) or not CAMPAIGN_CODE_PATTERN.fullmatch(value):
        raise ResearchIdError("invalid Campaign code")
    return value


def validate_generation_code(value: str) -> str:
    """Return the Generation code unchanged if valid."""
    if not isinstance(value, str) or not GENERATION_CODE_PATTERN.fullmatch(value):
        raise ResearchIdError("invalid Generation code")
    return value


def format_campaign_code(sequence: int) -> str:
    """Format a Campaign sequence number as a public code (``#CAMP-01``)."""
    if sequence < 1:
        raise ResearchIdError("Campaign sequence must be positive")
    return validate_campaign_code(f"#CAMP-{sequence:0{_MIN_SEQUENCE_WIDTH}d}")


def format_generation_code(sequence: int) -> str:
    """Format a Generation sequence number as a public code (``GEN-01``)."""
    if sequence < 1:
        raise ResearchIdError("Generation sequence must be positive")
    return validate_generation_code(f"GEN-{sequence:0{_MIN_SEQUENCE_WIDTH}d}")


@runtime_checkable
class SequenceRegistry(Protocol):
    """Transactional, concurrency-safe, uniqueness-enforcing sequence allocator.

    Implemented by an infrastructure adapter (database sequence plus a unique
    constraint on the issued code). ``reserve_next`` must atomically reserve and
    return the next sequence number for the namespace; two concurrent callers must
    never receive the same number.
    """

    def reserve_next(self, namespace: str) -> int: ...


class ResearchCodeAllocator:
    """Allocates Campaign and Generation codes through a transactional registry."""

    def __init__(self, registry: SequenceRegistry) -> None:
        self._registry = registry

    def new_campaign_code(self) -> str:
        return format_campaign_code(self._registry.reserve_next(CAMPAIGN_NAMESPACE))

    def new_generation_code(self) -> str:
        return format_generation_code(self._registry.reserve_next(GENERATION_NAMESPACE))
