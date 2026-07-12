"""Canonical registry of protected audit and event tables — two frozen-faithful tiers.

**This module is the single source of truth.** The migration guard (runtime), the
static migration checker (`tools/migration_check.py`), and the tests all import the
registry from here. It is never duplicated.

Authority
---------
`SIXEYES-DATA-DB-001 §11` (Migrations): *"audit tables are never truncated by
ordinary migration scripts."*
`SIXEYES-DATA-DB-001 §8` (Immutable and append-only records): corrections create new
versions or compensating records — append-only history is never destroyed in place.

Two protection tiers (§8 and §11 are *different* rules)
-------------------------------------------------------
§11 forbids *destruction* (DROP / TRUNCATE / rename-away / destructive ALTER / schema
relocation). §8 additionally forbids *in-place mutation* (UPDATE / DELETE / MERGE /
ON CONFLICT DO UPDATE) of append-only history. Collapsing the two into one flat set is
wrong, because three §4 tables are **state machines that mutate by design** and are
*not* in the §8 append-only list:

    outbox_events       -- SIXEYES-EVENT-OUTBOX-001: a row transitions PENDING ->
                           CLAIMED -> PUBLISHED, updated in place by the outbox worker.
    runtime_states      -- §4 "Governance and Runtime" *state* table, distinct from the
                           *decision history* (god_decisions, governance_decisions) that
                           §8 actually names.
    dead_letter_records -- review status mutates.

So the registry exposes two tiers:

    DESTRUCTION_PROTECTED_TABLES  (16)  reject DROP / TRUNCATE / rename / destructive
                                        ALTER / schema relocation / indirect destruction
    APPEND_ONLY_TABLES            (13)  the above AND reject in-place UPDATE / DELETE /
                                        MERGE mutation / ON CONFLICT DO UPDATE

The three mutable-state tables are in the destruction tier only. This split was made
under explicit change control (Phase 0.3 Rev4). It invents no table name and no
semantics: it partitions the existing §4 names by the tier the frozen text assigns them.

Every name below is taken **verbatim** from `SIXEYES-DATA-DB-001 §4` (Core relational
entities). No table name is invented here.

Derivation (auditable mapping)
------------------------------
Audit tables — §4 "Audit" group, verbatim:
    audit_events, audit_event_hashes, audit_exports, retention_actions
Plus §4 "Security", which is an audit trail by name and purpose:
    credential_access_audit

Append-only / event history — §8 categories mapped to their §4 table names:
    "Signal status history"                 -> signal_status_history
    "Trade fills"                           -> trade_fills
    "Trade modification history"            -> trade_modifications
    "audit events"                          -> audit_events (already listed)
    "God/Governance/Runtime decision history"
                                            -> god_decisions, governance_decisions
    "provider/model health history"         -> provider_health_snapshots,
                                               ai_model_health_snapshots
    "historical data quality reports"       -> historical_quality_reports

Event-sourcing integration tables — §4 "Integration"/"Runtime"; protected from
destruction (§11) but **mutable by design**, so NOT append-only:
    outbox_events, dead_letter_records, runtime_states

Deliberately NOT included (would require inventing a name — see DO_NOT_INVENT)
-----------------------------------------------------------------------------
- §8 "raw market event references": per §2 these live in object storage, not in a
  relational table. There is no §4 table to protect.
- §8 "funded-rule version history": §4 defines `funded_rule_profiles` and
  `funded_rule_fields`, neither of which is unambiguously the *version history*
  table. Rather than guess a name, this is left out and raised for decision when the
  Accounts schema is authored (Milestone 2+). Add it here then, under change control.

These two gaps are recorded intentionally. When the owning schema is authored, extend
this registry rather than working around it.

Emergency changes
-----------------
There is **no bypass** in ordinary migrations, by design. A genuinely necessary
destructive change to a protected table requires the separate governed mechanism
described in `docs/MIGRATION_POLICY.md` (approved ACR + explicitly authored,
separately reviewed maintenance operation with a backup and restore plan, per
`SIXEYES-DATA-DB-001 §11`: *"destructive changes require backup and explicit
approval"*). Ordinary migration scripts must never be able to opt out.
"""

from __future__ import annotations

from typing import Final

#: Audit tables (SIXEYES-DATA-DB-001 §4 "Audit" and "Security"). Append-only (§8).
AUDIT_TABLES: Final[frozenset[str]] = frozenset(
    {
        "audit_events",
        "audit_event_hashes",
        "audit_exports",
        "retention_actions",
        "credential_access_audit",
    }
)

#: Append-only / event-history tables (SIXEYES-DATA-DB-001 §8, named per §4).
EVENT_TABLES: Final[frozenset[str]] = frozenset(
    {
        "signal_status_history",
        "trade_fills",
        "trade_modifications",
        "god_decisions",
        "governance_decisions",
        "provider_health_snapshots",
        "ai_model_health_snapshots",
        "historical_quality_reports",
    }
)

#: Integration/runtime tables protected from DESTRUCTION (§11) but **mutable by design**
#: — state machines the frozen architecture updates in place, so NOT append-only (§8).
#: `outbox_events` (PENDING->CLAIMED->PUBLISHED per SIXEYES-EVENT-OUTBOX-001),
#: `runtime_states` (Governance/Runtime state table, not decision *history*),
#: `dead_letter_records` (review status mutates).
MUTABLE_STATE_TABLES: Final[frozenset[str]] = frozenset(
    {
        "outbox_events",
        "runtime_states",
        "dead_letter_records",
    }
)

#: Tier A — DESTRUCTION_PROTECTED: all 16 canonical protected tables. Reject DROP,
#: TRUNCATE, rename-away, destructive ALTER, schema relocation, and indirect destruction.
DESTRUCTION_PROTECTED_TABLES: Final[frozenset[str]] = (
    AUDIT_TABLES | EVENT_TABLES | MUTABLE_STATE_TABLES
)

#: Tier B — APPEND_ONLY: the 13 tables the frozen authority governs as append-only (§8).
#: Reject in-place UPDATE, DELETE, MERGE mutation, ON CONFLICT DO UPDATE, and other
#: in-place replacement; permit plain INSERT and ON CONFLICT DO NOTHING. Strict subset of
#: DESTRUCTION_PROTECTED_TABLES; the three mutable-state tables are excluded.
APPEND_ONLY_TABLES: Final[frozenset[str]] = AUDIT_TABLES | EVENT_TABLES

#: Backwards-compatible alias. Historically "protected" meant the destruction tier, and
#: `is_protected()` still answers that tier. Retained so existing importers keep working.
PROTECTED_TABLES: Final[frozenset[str]] = DESTRUCTION_PROTECTED_TABLES

#: Logical schemas whose contents are protected wholesale (§3 "audit" schema). Everything
#: in the audit schema is an audit table, hence both destruction-protected and append-only.
PROTECTED_SCHEMAS: Final[frozenset[str]] = frozenset({"audit"})


# --- Executable invariants (fail import if the two tiers ever drift) ---------
#: These asserts run at import time, so any edit that breaks the 16/13 split or the exact
#: set difference cannot even be imported, let alone ship. Mirrored by unit tests.
assert len(DESTRUCTION_PROTECTED_TABLES) == 16, "destruction tier must hold all 16 names"
assert len(APPEND_ONLY_TABLES) == 13, "append-only tier must hold exactly 13 names"
assert APPEND_ONLY_TABLES < DESTRUCTION_PROTECTED_TABLES, "append-only must be a strict subset"
assert DESTRUCTION_PROTECTED_TABLES - APPEND_ONLY_TABLES == MUTABLE_STATE_TABLES, (
    "the only difference between the tiers is the three mutable-state tables"
)
assert sorted(MUTABLE_STATE_TABLES) == ["dead_letter_records", "outbox_events", "runtime_states"]


def _normalize(table_name: str) -> tuple[str | None, str]:
    """Return ``(schema_or_None, bare_name)`` lowercased and quote-stripped."""
    name = table_name.strip().strip('"').strip("'").lower()
    if "." in name:
        schema, _, bare = name.partition(".")
        return schema.strip().strip('"'), bare.strip().strip('"')
    return None, name


def is_protected_schema(schema_name: str) -> bool:
    """True if ``schema_name`` is a protected schema (case-insensitive, quote-stripped)."""
    return schema_name.strip().strip('"').strip("'").lower() in PROTECTED_SCHEMAS


def is_protected(table_name: str) -> bool:
    """True if ``table_name`` is DESTRUCTION-protected (Tier A, all 16 + audit schema).

    Comparison is case-insensitive and schema-qualification aware: both
    ``audit_events`` and ``audit.audit_events`` are protected. Quoting is stripped.
    """
    schema, bare = _normalize(table_name)
    if schema is not None and schema in PROTECTED_SCHEMAS:
        return True
    return bare in DESTRUCTION_PROTECTED_TABLES


def is_append_only(table_name: str) -> bool:
    """True if ``table_name`` is APPEND-ONLY (Tier B, the 13 + audit schema).

    Append-only tables additionally reject in-place mutation (UPDATE/DELETE/MERGE/
    ON CONFLICT DO UPDATE). The three mutable-state tables (`outbox_events`,
    `runtime_states`, `dead_letter_records`) are destruction-protected but return False
    here — the frozen architecture updates them in place by design.
    """
    schema, bare = _normalize(table_name)
    if schema is not None and schema in PROTECTED_SCHEMAS:
        return True
    return bare in APPEND_ONLY_TABLES
