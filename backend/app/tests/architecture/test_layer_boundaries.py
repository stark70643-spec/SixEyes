"""Guard-completeness meta-test for the import-linter contract set.

`lint-imports` proves the contracts that *exist* are kept. It cannot tell you a package
has **no contract at all** — an unguarded layer passes silently, because there is nothing
to break. This module closes that hole: every layer package on disk must be governed by a
contract or *explicitly, knowingly deferred*, so a new package cannot slip in unguarded.

**It does not claim all nine packages have an architectural position — they do not.**
The frozen architecture pins only four:

    SIXEYES-ARCH-REPO-001 §5 Allowed:  API → Application Service
                                       Application Service → Domain Interface
    §3:                                the presentation layer cannot bypass
                                       application services

which yields the ordered layer stack `api > services > domain > core`. §4 defines package
contents for `core`, `domain`, `infrastructure` and `services` **only**. It says nothing
about where `models`, `schemas`, `repositories` and `workers` sit relative to one another,
and §5 — while it *does* allow "Domain Service → Repository Interface" — never establishes
whether the live `app.repositories` package holds interfaces or implementations. All four
are empty packages today, so ordering them would invent architecture
(`CLAUDE_DO_NOT_INVENT`).

Those four are tracked as **deferred, without a layer position**. The deferral is pinned
here in all three directions — the set is exact, each package still exists, and each is
**still empty enough to justify the exemption**. The moment a deferred package gains real
production content, its owning milestone must define and contract its architecture before
this gate can pass again. A deferral whose justification has expired is just an unguarded
package with paperwork.
"""

from __future__ import annotations

import tomllib
from pathlib import Path
from typing import Any, Final

import pytest

pytestmark = pytest.mark.architecture

ROOT_PACKAGE: Final = "app"

# The ORDERED layer stack the frozen text actually supports (§5 Allowed, §3).
AUTHORITY_BACKED_LAYERS: Final[tuple[str, ...]] = (
    "app.api",
    "app.services",
    "app.domain",
    "app.core",
)

# Contracts identified by exact name, so an unrelated duplicate cannot stand in as proof.
CANONICAL_LAYERS_CONTRACT: Final = "Canonical layer order (api > services > domain > core)"
API_INFRA_CONTRACT: Final = "API does not reach infrastructure directly (must go through services)"

# Packages with NO architectural position, deliberately deferred in Phase 0.4 C2.
DEFERRED_WITHOUT_POSITION: Final[frozenset[str]] = frozenset(
    {
        "app.models",
        "app.repositories",
        "app.schemas",
        "app.workers",
    }
)


def _contracts(backend_root: Path) -> list[dict[str, Any]]:
    """The `[tool.importlinter]` contracts declared in pyproject.toml."""
    with (backend_root / "pyproject.toml").open("rb") as handle:
        data = tomllib.load(handle)
    contracts = data["tool"]["importlinter"]["contracts"]
    assert isinstance(contracts, list)
    return contracts


def _named_contract(
    contracts: list[dict[str, Any]], name: str, contract_type: str
) -> dict[str, Any]:
    """The single contract with this exact name and type. Fails if absent or duplicated."""
    matches = [c for c in contracts if c.get("name") == name and c.get("type") == contract_type]
    assert len(matches) == 1, (
        f"expected exactly one {contract_type!r} contract named {name!r}, found "
        f"{len(matches)}. A duplicate or renamed contract must not stand in as proof."
    )
    return matches[0]


def _package_dir(backend_root: Path, dotted: str) -> Path:
    """Filesystem directory for a dotted `app.*` package name."""
    return backend_root.joinpath(*dotted.split("."))


def _layer_packages_on_disk(backend_root: Path) -> frozenset[str]:
    """Every top-level layer package under `app/`, excluding the test suite."""
    app_dir = backend_root / ROOT_PACKAGE
    return frozenset(
        f"{ROOT_PACKAGE}.{child.name}"
        for child in sorted(app_dir.iterdir())
        if child.is_dir()
        and child.name != "tests"
        and not child.name.startswith("__")
        and (child / "__init__.py").is_file()
    )


def _domain_subpackages(backend_root: Path) -> frozenset[str]:
    """Every `app.domain.*` subpackage on disk."""
    domain_dir = backend_root / ROOT_PACKAGE / "domain"
    if not domain_dir.is_dir():
        return frozenset()
    return frozenset(
        f"app.domain.{child.name}"
        for child in sorted(domain_dir.iterdir())
        if child.is_dir() and not child.name.startswith("__") and (child / "__init__.py").is_file()
    )


def _substantive_content(package_dir: Path) -> list[str]:
    """Production content inside a package beyond a bare `__init__.py`.

    Returns module filenames and nested importable packages. A package holding only an
    empty `__init__.py` marker has nothing to govern yet; anything more does.
    """
    if not package_dir.is_dir():
        return []

    found: list[str] = []
    for child in sorted(package_dir.iterdir()):
        if child.name == "__pycache__" or child.name.startswith("."):
            continue
        if child.is_file() and child.suffix == ".py" and child.name != "__init__.py":
            found.append(child.name)
        elif child.is_dir() and (child / "__init__.py").is_file():
            found.append(f"{child.name}/")
    return found


def _constrained_packages(contracts: list[dict[str, Any]]) -> frozenset[str]:
    """Every `app.*` package named by ANY contract, as a source or as a target.

    A package may be constrained without having a layer position: `app.models` is a
    forbidden *target* of the ORM contracts, yet the frozen text never says where it sits.
    """
    named: set[str] = set()
    for contract in contracts:
        for key in ("source_modules", "forbidden_modules", "layers", "modules"):
            for module in contract.get(key, []):
                if module == ROOT_PACKAGE or module.startswith(f"{ROOT_PACKAGE}."):
                    named.add(module)
    return frozenset(named)


# --------------------------------------------------------------------------- #
# Contract identification
# --------------------------------------------------------------------------- #


def test_contracts_are_actually_declared(backend_root: Path) -> None:
    """Anti-vacuity: an empty contract list would make every check below trivial."""
    contracts = _contracts(backend_root)
    assert len(contracts) >= 7, f"expected at least 7 contracts, found {len(contracts)}"


def test_the_canonical_layers_contract_exists_exactly_once(backend_root: Path) -> None:
    """Identified by exact name — an unrelated `layers` contract is not proof."""
    contract = _named_contract(_contracts(backend_root), CANONICAL_LAYERS_CONTRACT, "layers")
    assert contract.get("layers"), "the canonical layers contract declares no layers"


def test_the_api_infrastructure_contract_exists_exactly_once(backend_root: Path) -> None:
    """§3: the presentation layer cannot bypass application services."""
    contract = _named_contract(_contracts(backend_root), API_INFRA_CONTRACT, "forbidden")
    assert contract.get("source_modules") == ["app.api"]
    assert "app.infrastructure" in contract.get("forbidden_modules", [])


# --------------------------------------------------------------------------- #
# Layer ORDER (not merely membership)
# --------------------------------------------------------------------------- #


def test_layers_contract_declares_the_authority_backed_order(backend_root: Path) -> None:
    """The ORDER is the contract. Membership alone proves nothing.

    Comparing a set would accept `core > domain > services > api` — the exact inversion the
    contract exists to forbid. The ordered tuple is compared directly.
    """
    contract = _named_contract(_contracts(backend_root), CANONICAL_LAYERS_CONTRACT, "layers")
    declared = tuple(contract["layers"])

    assert declared == AUTHORITY_BACKED_LAYERS, (
        "the layers contract order has drifted from what SIXEYES-ARCH-REPO-001 §5/§3 "
        f"supports.\n  expected: {list(AUTHORITY_BACKED_LAYERS)}\n  declared: {list(declared)}"
    )


def test_layers_contract_has_no_duplicate_entries(backend_root: Path) -> None:
    """A duplicated layer makes the ordering ambiguous and the contract unsound."""
    contract = _named_contract(_contracts(backend_root), CANONICAL_LAYERS_CONTRACT, "layers")
    declared = list(contract["layers"])
    duplicates = sorted({layer for layer in declared if declared.count(layer) > 1})
    assert duplicates == [], f"duplicate layer entries: {duplicates}"


# --------------------------------------------------------------------------- #
# Completeness: nothing unguarded
# --------------------------------------------------------------------------- #


def test_every_layer_package_is_governed_or_explicitly_deferred(backend_root: Path) -> None:
    """A new package must not enter the tree unguarded.

    `lint-imports` cannot catch this: a package named by no contract has nothing to break,
    so it passes silently. Adding `app/gateways/` today would be entirely ungoverned and
    the import gate would still be green.
    """
    covered = _constrained_packages(_contracts(backend_root)) | DEFERRED_WITHOUT_POSITION
    ungoverned = sorted(_layer_packages_on_disk(backend_root) - covered)

    assert ungoverned == [], (
        f"layer package(s) with no import-linter contract and no recorded deferral: "
        f"{ungoverned}. Add an authority-backed contract (SIXEYES-ARCH-REPO-001 §5) or "
        "record an explicit deferral with its reason. A package governed by nothing passes "
        "lint-imports silently."
    )


def test_the_scan_actually_sees_the_layer_packages(backend_root: Path) -> None:
    """Anti-vacuity: a scan that finds nothing would pass every check above."""
    on_disk = _layer_packages_on_disk(backend_root)
    assert len(on_disk) >= 9, f"expected the 9 canonical layer packages, found {sorted(on_disk)}"
    assert {"app.core", "app.domain", "app.infrastructure"} <= on_disk
    assert "app.tests" not in on_disk, "the test suite is not a layer package"


# --------------------------------------------------------------------------- #
# The deferral: exact, extant, and still justified
# --------------------------------------------------------------------------- #


def test_deferred_packages_have_not_been_given_an_invented_position(backend_root: Path) -> None:
    """`models`/`schemas`/`repositories`/`workers` must stay out of the layer order."""
    contract = _named_contract(_contracts(backend_root), CANONICAL_LAYERS_CONTRACT, "layers")
    layered = frozenset(contract["layers"])
    invented = sorted(DEFERRED_WITHOUT_POSITION & layered)
    assert invented == [], (
        f"deferred package(s) were given a layer position without authority: {invented}. "
        "The frozen architecture does not place them; see the C2 tracked deferral."
    )


def test_deferred_package_set_is_exact_and_still_justified(backend_root: Path) -> None:
    """The deferral is a tracked debt, not a dumping ground. All three directions.

    1. The set is exactly the four approved packages — it cannot be widened to make a new
       package pass.
    2. Every deferred package still exists on disk — a stale exemption is removed.
    3. Every deferred package is **still empty enough to justify deferral**. This is the
       one that matters: the exemption rests entirely on "these packages are empty, so
       ordering them would be inventing architecture". Add a real module to
       `app/repositories/` and that reasoning evaporates — but without this check the
       package would stay silently exempt forever.
    """
    # Neutral form (literal on the right) — SIM300; the project settled on this in
    # Phase 0.2 round 5 for exactly this comparison shape.
    assert sorted(DEFERRED_WITHOUT_POSITION) == [
        "app.models",
        "app.repositories",
        "app.schemas",
        "app.workers",
    ], "the deferral set changed; a new exemption must be justified, never assumed"

    on_disk = _layer_packages_on_disk(backend_root)
    stale = sorted(DEFERRED_WITHOUT_POSITION - on_disk)
    assert stale == [], f"deferral names package(s) that no longer exist on disk: {stale}"

    populated: dict[str, list[str]] = {}
    for dotted in sorted(DEFERRED_WITHOUT_POSITION):
        content = _substantive_content(_package_dir(backend_root, dotted))
        if content:
            populated[dotted] = content

    assert populated == {}, (
        "deferred package(s) now contain production code, so the reason for deferring them "
        f"no longer holds: {populated}. These packages were exempt from the layer order "
        "ONLY because they were empty — ordering an empty package would have invented "
        "architecture. Now that they have content, the owning milestone must define their "
        "architectural position and contract it (SIXEYES-ARCH-REPO-001 §4/§5) before this "
        "gate can pass. Do not widen the deferral to silence this."
    )


# --------------------------------------------------------------------------- #
# Domain independence (§2: no circular domain dependencies)
# --------------------------------------------------------------------------- #


def test_domain_subpackages_require_an_independence_contract_once_there_are_two(
    backend_root: Path,
) -> None:
    """`SIXEYES-ARCH-REPO-001 §2`: "No circular domain dependencies."

    An `independence` contract listing a single module proves nothing, so C2 deferred it
    while `app.domain.research` was the only domain. This is the forward guard: the moment
    a second domain subpackage lands, the contract becomes mandatory and must cover every
    domain — so the deferral cannot outlive its justification.
    """
    subpackages = _domain_subpackages(backend_root)
    if len(subpackages) < 2:
        pytest.skip(
            f"only {len(subpackages)} domain subpackage(s) exist ({sorted(subpackages)}); "
            "a one-module independence contract proves nothing"
        )

    contracts = _contracts(backend_root)
    independence = [c for c in contracts if c.get("type") == "independence"]
    assert independence, (
        f"{len(subpackages)} domain subpackages now exist ({sorted(subpackages)}) but no "
        "`independence` contract is declared. SIXEYES-ARCH-REPO-001 §2 forbids circular "
        "domain dependencies; add the contract to backend/pyproject.toml."
    )

    covered: set[str] = set()
    for contract in independence:
        covered |= set(contract.get("modules", []))
    uncovered = sorted(subpackages - covered)
    assert uncovered == [], (
        f"domain subpackage(s) missing from the independence contract: {uncovered}"
    )
