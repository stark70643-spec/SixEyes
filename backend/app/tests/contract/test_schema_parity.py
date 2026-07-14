"""Contract/JSON-Schema parity harness — Phase 0.4 task 0.4.4. **PARTIAL / BLOCKED.**

`SIXEYES-CONTRACTS-CORE-001` requires that "every contract has JSON Schema and
Python/TypeScript representations". This harness is the executable half of that for the
schemas actually adopted into the repository — and it is honest about the half it cannot
yet prove.

**What is genuinely provable today.** `schemas/research_identity.schema.json` (adopted under
approved ACR-0001) is a real canonical artifact, and three of its six fields have a real
Python binding in `app.domain.research.identity`: compiled patterns, validators and
formatters. Those bindings can be — and are — checked against the schema, and the schema in
turn is checked against its **frozen upstream** (`10_STRATEGY_GENOME_RESEARCH/**`). That
chain matters: `test_research_identity_schema_parity.py` already pins Python ↔ schema and
hardcodes the RC1 patterns as literals; this module closes the loop by comparing the schema
to the *actual frozen files*, so the two sides cannot drift together behind a stale literal.

**What is NOT provable today, and is not faked.** Four properties require a typed Python
structure enumerating all six fields:

    - property-name parity
    - required-field parity
    - unknown-field rejection parity
    - type/constraint parity for all six fields

No such structure exists. `app.domain.research.identity` has patterns, validators, a
`SequenceRegistry` Protocol and `ResearchCodeAllocator` — but no dataclass, Pydantic model
or TypedDict listing the fields. `app/schemas/` is an empty package. And the schema itself
declares **no `required` array**, so for required-field parity *both* sides are absent.

Inventing a binding here to make the tests green would be the worst available outcome: a
test-only structure would assert parity with itself and manufacture confidence in a
guarantee the production code does not provide. This is the same failure the migration
guard was rebuilt twice to eliminate. So those four properties are registered as
**fail-closed forward guards**: they do not fail today merely because no binding exists,
and they fail the moment a candidate typed binding appears without being registered and
covered.

Checklist 0.4.4 is therefore **`[~]` PARTIAL/BLOCKED**, never complete. Unblock condition:
a genuine canonical typed Python contract representing all six `research_identity` fields.
"""

from __future__ import annotations

import ast
import json
import re
from pathlib import Path
from typing import Any, Final

import pytest

from app.domain.research.identity import (
    CAMPAIGN_CODE_PATTERN,
    GENERATION_CODE_PATTERN,
    GENOME_ID_PATTERN,
    format_campaign_code,
    format_generation_code,
    validate_campaign_code,
    validate_generation_code,
    validate_genome_id,
)

pytestmark = pytest.mark.contract

# Local path constants. `repo_root` is deliberately NOT hoisted to a conftest fixture: this
# module would be its only consumer, and the Phase 0.4 C-8 rule forbids committing a fixture
# before two test modules genuinely use it.
_HERE: Final = Path(__file__).resolve()
_BACKEND_ROOT: Final = _HERE.parents[3]
_REPO_ROOT: Final = _BACKEND_ROOT.parent
_SCHEMAS_DIR: Final = _REPO_ROOT / "schemas"
_APP_DIR: Final = _BACKEND_ROOT / "app"
_TESTS_DIR: Final = _APP_DIR / "tests"

DRAFT_2020_12: Final = "https://json-schema.org/draft/2020-12/schema"


# --------------------------------------------------------------------------- #
# The reviewed registry.
#
# Auto-discovery + an explicit registry: a schema that lands in `schemas/` without a
# reviewed entry FAILS the gate. That is what makes this a harness rather than a decoration.
# --------------------------------------------------------------------------- #
REGISTERED_SCHEMAS: Final[frozenset[str]] = frozenset({"research_identity"})

RESEARCH_IDENTITY_FIELDS: Final[tuple[str, ...]] = (
    "genome_id",
    "campaign_id",
    "generation_id",
    "genome_record_id",
    "campaign_record_id",
    "generation_record_id",
)

# Fields with a GENUINE Python pattern binding today. Nothing here is invented: each value is
# a compiled pattern that already exists in production code.
BOUND_PATTERNS: Final[dict[str, re.Pattern[str]]] = {
    "genome_id": GENOME_ID_PATTERN,
    "campaign_id": CAMPAIGN_CODE_PATTERN,
    "generation_id": GENERATION_CODE_PATTERN,
}

# Fields with NO Python binding at all: opaque internal record identity (ACR-0001 (d)).
# They are pattern-less by design — a public Research code must never be reused as one.
UNBOUND_OPAQUE_FIELDS: Final[tuple[str, ...]] = (
    "genome_record_id",
    "campaign_record_id",
    "generation_record_id",
)

# The FROZEN upstream each adopted pattern mirrors (schema path -> property name).
FROZEN_UPSTREAM: Final[dict[str, tuple[str, str]]] = {
    "genome_id": (
        "10_STRATEGY_GENOME_RESEARCH/GENOME_SYSTEM/schemas/genome.schema.json",
        "genome_id",
    ),
    "campaign_id": (
        "10_STRATEGY_GENOME_RESEARCH/CAMPAIGN_ORCHESTRATION/schemas/campaign.schema.json",
        "campaign_id",
    ),
    "generation_id": (
        "10_STRATEGY_GENOME_RESEARCH/CAMPAIGN_ORCHESTRATION/schemas/generation.schema.json",
        "generation_id",
    ),
}

# ACR-0001 conflict C-4: `vault_entry.schema.json` carries an UPPERCASE-ONLY genome grammar
# that contradicts `genome.schema.json`. ACR-0001 (c) ruled the case-sensitive form
# authoritative and this one SUPERSEDED. Pinned so the resolution cannot be quietly undone.
VAULT_ENTRY_SCHEMA: Final = (
    "10_STRATEGY_GENOME_RESEARCH/STRATEGY_VAULT/schemas/vault_entry.schema.json"
)
SUPERSEDED_GENOME_PATTERN: Final = "^#[A-Z0-9]{3,}$"
AUTHORITATIVE_GENOME_PATTERN: Final = "^#[A-Za-z0-9]{3,}$"


# --------------------------------------------------------------------------- #
# BLOCKED: typed-binding parity. Forward guards, not silent gaps.
# --------------------------------------------------------------------------- #
#: schema stem -> dotted path of its canonical typed Python binding, or None if none exists.
TYPED_BINDINGS: Final[dict[str, str | None]] = {
    "research_identity": None,  # BLOCKED: no typed structure enumerates the six fields
}

#: Parity properties that CANNOT be proven until a typed binding is registered above.
BLOCKED_PARITY_PROPERTIES: Final[tuple[str, ...]] = (
    "property-name parity",
    "required-field parity",
    "unknown-field rejection parity",
    "type/constraint parity for all six fields",
)

# Shapes a contract DTO actually takes. A `Protocol` is an interface, not a data structure,
# and is deliberately not treated as a binding.
_TYPED_STRUCTURE_BASES: Final[frozenset[str]] = frozenset({"BaseModel", "TypedDict"})
_DATACLASS_DECORATORS: Final[frozenset[str]] = frozenset({"dataclass"})


def _schema_path(stem: str) -> Path:
    return _SCHEMAS_DIR / f"{stem}.schema.json"


def _load(path: Path) -> dict[str, Any]:
    with path.open(encoding="utf-8") as handle:
        data: dict[str, Any] = json.load(handle)
    return data


def _canonical() -> dict[str, Any]:
    return _load(_schema_path("research_identity"))


def _discovered_schemas() -> frozenset[str]:
    """Every `*.schema.json` stem present in `schemas/`."""
    return frozenset(
        path.name.removesuffix(".schema.json") for path in _SCHEMAS_DIR.glob("*.schema.json")
    )


def _frozen(path: str) -> Path:
    return _REPO_ROOT / path


def _frozen_pattern(rel_path: str, field: str) -> str:
    data = _load(_frozen(rel_path))
    pattern: str = data["properties"][field]["pattern"]
    return pattern


def _production_modules() -> list[Path]:
    return [
        path
        for path in sorted(_APP_DIR.rglob("*.py"))
        if _TESTS_DIR not in path.parents and "__pycache__" not in path.parts
    ]


def _candidate_typed_bindings() -> list[str]:
    """Typed structures in production that look like a binding for the canonical fields.

    A candidate is a dataclass / `BaseModel` / `TypedDict` that annotates **two or more** of
    the six canonical field names. Two is enough to be unambiguous — the names are highly
    specific — while a single incidental `genome_id: str` on an unrelated class is not
    mistaken for a contract binding.
    """
    found: list[str] = []

    for path in _production_modules():
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if not isinstance(node, ast.ClassDef):
                continue

            bases = {b.id for b in node.bases if isinstance(b, ast.Name)}
            bases |= {b.attr for b in node.bases if isinstance(b, ast.Attribute)}
            decorators = {d.id for d in node.decorator_list if isinstance(d, ast.Name)}
            decorators |= {
                d.func.id
                for d in node.decorator_list
                if isinstance(d, ast.Call) and isinstance(d.func, ast.Name)
            }

            is_typed_structure = bool(bases & _TYPED_STRUCTURE_BASES) or bool(
                decorators & _DATACLASS_DECORATORS
            )
            if not is_typed_structure:
                continue

            annotated = {
                stmt.target.id
                for stmt in node.body
                if isinstance(stmt, ast.AnnAssign) and isinstance(stmt.target, ast.Name)
            }
            if len(annotated & set(RESEARCH_IDENTITY_FIELDS)) >= 2:
                found.append(f"{path.relative_to(_BACKEND_ROOT)}::{node.name}")

    return sorted(found)


# =========================================================================== #
# ACTIVE — provable now from genuine canonical artifacts
# =========================================================================== #


def test_every_discovered_schema_is_registered() -> None:
    """Fail closed on an unreviewed schema.

    Adding a `*.schema.json` without a reviewed registry entry breaks the build. Without
    this, a new contract could land with no parity binding and nothing would notice — the
    harness would simply not look at it.
    """
    unregistered = sorted(_discovered_schemas() - REGISTERED_SCHEMAS)
    assert unregistered == [], (
        f"schema(s) present in schemas/ with no reviewed registry entry: {unregistered}. "
        "Register the schema and bind it, or the contract ships unchecked."
    )


def test_the_registry_is_not_stale() -> None:
    """A registered schema that no longer exists means the registry is lying."""
    missing = sorted(REGISTERED_SCHEMAS - _discovered_schemas())
    assert missing == [], f"registered schema(s) not found on disk: {missing}"


def test_the_harness_actually_discovers_the_canonical_schema() -> None:
    """Anti-vacuity: a harness that discovers nothing passes every check above."""
    discovered = _discovered_schemas()
    assert "research_identity" in discovered
    assert _schema_path("research_identity").is_file()


def test_canonical_schema_parses_and_declares_its_dialect() -> None:
    """It must be real, parseable JSON Schema — Draft 2020-12, with an `$id`."""
    schema = _canonical()
    assert schema["$schema"] == DRAFT_2020_12
    assert schema["$id"] == "https://sixeyes.local/schemas/research_identity.schema.json"
    assert schema["type"] == "object"


def test_schema_identifiers_are_unique() -> None:
    """`$id` is the canonical identifier; two schemas sharing one is a collision.

    Guards the future: today there is one schema, so this cannot fire — but it fires the
    moment a second schema is copy-pasted from the first and its `$id` is not updated, which
    is exactly how duplicate identifiers get introduced.
    """
    ids: dict[str, list[str]] = {}
    for path in sorted(_SCHEMAS_DIR.glob("*.schema.json")):
        schema_id = _load(path).get("$id")
        assert schema_id, f"{path.name} declares no $id"
        ids.setdefault(str(schema_id), []).append(path.name)

    collisions = {sid: files for sid, files in ids.items() if len(files) > 1}
    assert collisions == {}, f"duplicate $id across schemas: {collisions}"


def test_canonical_schema_rejects_unknown_fields() -> None:
    """`SIXEYES-TEST-STAGE1-001`: "Extra unknown core fields are rejected"."""
    assert _canonical()["additionalProperties"] is False


def test_canonical_schema_declares_exactly_the_known_fields() -> None:
    """The six fields are pinned. A field added or removed upstream must be noticed here.

    This is the anti-drift anchor for the schema's shape: without it, a seventh field could
    appear with no binding, no test, and no failure.
    """
    declared = tuple(_canonical()["properties"])
    assert sorted(declared) == sorted(RESEARCH_IDENTITY_FIELDS), (
        f"the canonical schema's fields changed.\n  expected: {sorted(RESEARCH_IDENTITY_FIELDS)}"
        f"\n  declared: {sorted(declared)}"
    )


@pytest.mark.parametrize("field", sorted(BOUND_PATTERNS))
def test_python_pattern_is_identical_to_the_schema_pattern(field: str) -> None:
    """The Python binding and the schema must carry the *same* grammar, byte for byte.

    Comparing the compiled pattern's source string, not its behaviour: two regexes that
    happen to agree on the examples we thought to try are not the same contract.
    """
    schema_pattern = _canonical()["properties"][field]["pattern"]
    assert BOUND_PATTERNS[field].pattern == schema_pattern, (
        f"{field}: Python pattern {BOUND_PATTERNS[field].pattern!r} has drifted from the "
        f"schema pattern {schema_pattern!r}"
    )


@pytest.mark.parametrize("field", sorted(FROZEN_UPSTREAM))
def test_schema_pattern_matches_its_frozen_upstream(field: str) -> None:
    """The adopted schema must still agree with the FROZEN RC1 file it mirrors.

    `test_research_identity_schema_parity.py` pins the RC1 patterns as hardcoded literals.
    That catches the schema drifting from the literal — but not the literal and the schema
    drifting *together* away from the frozen tree. This reads the actual frozen file and
    closes that loop.

    Skipped when the frozen tree is absent: `10_STRATEGY_GENOME_RESEARCH/` is an *input*, not
    a deliverable (it is not packaged), so requiring it would fail from the shipped artifact.
    """
    rel_path, upstream_field = FROZEN_UPSTREAM[field]
    if not _frozen(rel_path).is_file():
        pytest.skip(f"frozen authority not present: {rel_path}")

    schema_pattern = _canonical()["properties"][field]["pattern"]
    upstream_pattern = _frozen_pattern(rel_path, upstream_field)

    assert schema_pattern == upstream_pattern, (
        f"{field}: the adopted schema pattern {schema_pattern!r} no longer matches its frozen "
        f"upstream {rel_path}:{upstream_field} = {upstream_pattern!r}"
    )


def test_acr_0001_genome_conflict_resolution_still_holds() -> None:
    """ACR-0001 conflict C-4, pinned so the ruling cannot be quietly reversed.

    The frozen tree contradicts itself: `genome.schema.json` says `^#[A-Za-z0-9]{3,}$`
    (case-sensitive) while `vault_entry.schema.json` says `^#[A-Z0-9]{3,}$` (uppercase-only).
    ACR-0001 (c) ruled the case-sensitive form authoritative and the uppercase form
    superseded. If the outlier ever changes — or if the adopted schema silently switches to
    it — this fails.
    """
    if not _frozen(VAULT_ENTRY_SCHEMA).is_file():
        pytest.skip(f"frozen authority not present: {VAULT_ENTRY_SCHEMA}")

    outlier = _frozen_pattern(VAULT_ENTRY_SCHEMA, "genome_id")
    assert outlier == SUPERSEDED_GENOME_PATTERN, (
        "the known ACR-0001 C-4 outlier in vault_entry.schema.json has changed; the conflict "
        "resolution must be re-examined"
    )

    adopted = _canonical()["properties"]["genome_id"]["pattern"]
    assert adopted == AUTHORITATIVE_GENOME_PATTERN
    assert adopted != SUPERSEDED_GENOME_PATTERN, (
        "the adopted schema has taken the SUPERSEDED uppercase-only genome grammar; "
        "ACR-0001 (c) ruled the case-sensitive form authoritative"
    )


@pytest.mark.parametrize("field", sorted(UNBOUND_OPAQUE_FIELDS))
def test_record_id_fields_remain_opaque(field: str) -> None:
    """ACR-0001 (d): internal record identity is a *separate*, pattern-less field.

    A pattern here would mean a public Research code had been reused as a database key —
    precisely what the ACR separated. Their having no Python binding is correct, not a gap.
    """
    definition = _canonical()["properties"][field]
    assert definition["type"] == "string"
    assert "pattern" not in definition, (
        f"{field} has acquired a pattern; internal record identity must stay opaque and must "
        "never be a public Research code (ACR-0001 (d))"
    )


@pytest.mark.parametrize("sequence", [1, 9, 10, 99, 100, 1234])
def test_formatters_emit_values_the_schema_accepts(sequence: int) -> None:
    """The real formatters must produce values the canonical schema validates.

    Digit-width boundaries are chosen deliberately: the `{2,}` quantifiers are where a
    zero-padding change would silently break conformance.
    """
    properties = _canonical()["properties"]

    campaign = format_campaign_code(sequence)
    assert re.fullmatch(properties["campaign_id"]["pattern"], campaign), campaign
    assert validate_campaign_code(campaign) == campaign

    generation = format_generation_code(sequence)
    assert re.fullmatch(properties["generation_id"]["pattern"], generation), generation
    assert validate_generation_code(generation) == generation


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("genome_id", "#ABC"),
        ("genome_id", "#abc"),  # case-sensitive: both are valid, neither is folded
        ("campaign_id", "#CAMP-01"),
        ("generation_id", "GEN-07"),
    ],
)
def test_validators_agree_with_the_schema_on_valid_values(field: str, value: str) -> None:
    """A value the schema accepts must be accepted by the Python validator, and vice versa."""
    pattern = _canonical()["properties"][field]["pattern"]
    assert re.fullmatch(pattern, value), f"schema rejects {value!r}"

    validators = {
        "genome_id": validate_genome_id,
        "campaign_id": validate_campaign_code,
        "generation_id": validate_generation_code,
    }
    assert validators[field](value) == value  # returned unchanged; never case-folded


# =========================================================================== #
# BLOCKED — forward guards. These must NOT fail merely because no binding exists.
# =========================================================================== #


def test_no_unregistered_typed_binding_has_appeared() -> None:
    """THE forward guard. Fires the moment a typed binding lands without being registered.

    Today `TYPED_BINDINGS["research_identity"]` is `None` and no candidate exists, so this
    passes. When someone introduces a dataclass / Pydantic model / TypedDict that enumerates
    the canonical fields, it must be registered here and covered by the four blocked parity
    properties — otherwise a contract binding would exist with *no parity check at all*,
    which is exactly the silent gap 0.4.4 is open against.
    """
    candidates = _candidate_typed_bindings()
    registered = {value for value in TYPED_BINDINGS.values() if value is not None}

    unregistered = [c for c in candidates if c.split("::")[0] not in registered]
    assert unregistered == [], (
        "a candidate typed binding for the canonical Research identity fields now exists in "
        f"production but is not registered: {unregistered}\n\n"
        "Register it in TYPED_BINDINGS and implement the parity properties that are "
        f"currently blocked: {list(BLOCKED_PARITY_PROPERTIES)}\n"
        "Checklist 0.4.4 can then move from [~] PARTIAL/BLOCKED to [x]."
    )


def test_the_blocked_state_is_recorded_accurately() -> None:
    """0.4.4 is PARTIAL/BLOCKED, and the reason is a fact about the code — not an excuse.

    If a typed binding is ever registered, this test fails and forces the blocked-property
    list to be dealt with rather than left as stale paperwork.
    """
    binding = TYPED_BINDINGS["research_identity"]
    assert binding is None, (
        f"a typed binding {binding!r} is now registered — 0.4.4 is no longer blocked. "
        f"Implement the parity properties {list(BLOCKED_PARITY_PROPERTIES)}, then remove "
        "this test and mark checklist 0.4.4 complete."
    )
    assert len(BLOCKED_PARITY_PROPERTIES) == 4


def test_the_reason_for_blocking_is_still_true() -> None:
    """Verify the *premise*: `app/schemas/` really is empty of contract structures.

    A blocked item whose justification has silently expired is worse than an open one — it
    looks handled. This asserts the gap is real, right now, rather than trusting a comment.
    """
    assert _candidate_typed_bindings() == [], (
        "the premise for blocking 0.4.4 no longer holds: a typed structure enumerating the "
        "canonical fields now exists. The blocked parity properties must be implemented."
    )


@pytest.mark.parametrize("prop", BLOCKED_PARITY_PROPERTIES)
def test_blocked_parity_property_is_registered_not_forgotten(prop: str) -> None:
    """Each blocked property is named explicitly, so none can be quietly dropped.

    Naming them in a passing test is not proof of parity — it is proof that the *absence* of
    parity is tracked. The distinction is the entire point of marking 0.4.4 PARTIAL/BLOCKED
    rather than complete.
    """
    assert prop in BLOCKED_PARITY_PROPERTIES
    assert TYPED_BINDINGS["research_identity"] is None, (
        f"{prop!r} is listed as blocked, but a typed binding now exists — implement it"
    )
