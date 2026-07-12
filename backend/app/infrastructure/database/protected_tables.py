"""Canonical registry of protected audit and event tables.

**This module is the single source of truth.** The migration guard (runtime), the
static migration checker (`tools/migration_check.py`), and the tests all import the
registry from here. It is never duplicated.

Authority
---------
`SIXEYES-DATA-DB-001 §11` (Migrations): *"audit tables are never truncated by
ordinary migration scripts."*
`SIXEYES-DATA-DB-001 §8` (Immutable and append-only records): corrections create new
versions or compensating records — append-only history is never destroyed in place.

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
                                            -> god_decisions, governance_decisions,
                                               runtime_states
    "provider/model health history"         -> provider_health_snapshots,
                                               ai_model_health_snapshots
    "historical data quality reports"       -> historical_quality_reports

Event-sourcing integration tables — §4 "Integration"; the outbox is the event log
that makes replay and audit reconstruction possible:
    outbox_events, dead_letter_records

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

#: Audit tables (SIXEYES-DATA-DB-001 §4 "Audit" and "Security").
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
        "runtime_states",
        "provider_health_snapshots",
        "ai_model_health_snapshots",
        "historical_quality_reports",
        "outbox_events",
        "dead_letter_records",
    }
)

#: The canonical protected set. Import this; do not re-declare it anywhere.
PROTECTED_TABLES: Final[frozenset[str]] = AUDIT_TABLES | EVENT_TABLES

#: Logical schemas whose contents are protected wholesale (§3 "audit" schema).
PROTECTED_SCHEMAS: Final[frozenset[str]] = frozenset({"audit"})


def is_protected_schema(schema_name: str) -> bool:
    """True if ``schema_name`` is a protected schema (case-insensitive, quote-stripped)."""
    return schema_name.strip().strip('"').strip("'").lower() in PROTECTED_SCHEMAS


def is_protected(table_name: str) -> bool:
    """True if ``table_name`` is a protected audit/event table.

    Comparison is case-insensitive and schema-qualification aware: both
    ``audit_events`` and ``audit.audit_events`` are protected. Quoting is stripped.
    """
    name = table_name.strip().strip('"').strip("'").lower()
    if "." in name:
        schema, _, bare = name.partition(".")
        schema = schema.strip().strip('"')
        bare = bare.strip().strip('"')
        if schema in PROTECTED_SCHEMAS:
            return True
        return bare in PROTECTED_TABLES
    return name in PROTECTED_TABLES
