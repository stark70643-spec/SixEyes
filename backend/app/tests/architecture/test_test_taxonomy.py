"""Guard-completeness meta-test for the test-marker taxonomy.

`make test` selects `-m "contract or unit or architecture"`, and `make migration-test`
selects `-m integration`. Both selections are driven **entirely by markers**. A test module
that carries no marker is therefore **silently skipped by every gate** — it is collected by
nothing, reported by nothing, and passes review because the suite is green.

Today the marker convention holds only by habit: nothing enforces that a module in
`tests/unit/` actually carries `pytest.mark.unit`. This module makes the convention
executable, in both directions:

- every test module in a recognised category directory carries the matching marker;
- the categories on disk, the markers registered in `pyproject.toml`, and the markers
  actually applied all agree.

Caches, generated files and non-test modules are not scanned. Probe modules planted inside
a category directory *are* scanned — an unmarked probe is exactly the failure this guard
exists to catch.

Taxonomy note (A-7): the backend's four categories — `unit`, `integration`, `contract`,
`architecture` — are a local convention. The frozen `17_TESTS_CERTIFICATION/` tree uses
`unit / integration / security / performance / replay / chaos`, and physically stores its
contract tests inside `unit/`. The divergence is recorded in `docs/ARCHITECTURE_LINKS.md`
rather than silently reconciled; `CLAUDE_BUILD_HANDOFF`'s deliverable standard still
requires security and replay tests in the milestones that own those behaviours.
"""

from __future__ import annotations

import ast
import tomllib
from pathlib import Path
from typing import Final

import pytest

pytestmark = pytest.mark.architecture

# The four category directories under `app/tests/`, each matching a registered marker.
TEST_CATEGORIES: Final[frozenset[str]] = frozenset(
    {"unit", "integration", "contract", "architecture"}
)


def _tests_dir(backend_root: Path) -> Path:
    return backend_root / "app" / "tests"


def _registered_markers(backend_root: Path) -> frozenset[str]:
    """Markers registered in `[tool.pytest.ini_options]`.

    `--strict-markers` is on, so an unregistered marker is already a hard error. This reads
    the registry to prove it matches the directories on disk.
    """
    with (backend_root / "pyproject.toml").open("rb") as handle:
        data = tomllib.load(handle)
    markers = data["tool"]["pytest"]["ini_options"]["markers"]
    return frozenset(str(entry).split(":", 1)[0].strip() for entry in markers)


def _category_dirs(backend_root: Path) -> dict[str, Path]:
    """Category directories that actually exist under `app/tests/`."""
    tests = _tests_dir(backend_root)
    return {
        child.name: child
        for child in sorted(tests.iterdir())
        if child.is_dir() and not child.name.startswith("__")
    }


def _test_modules(category_dir: Path) -> list[Path]:
    """Every collected test module in a category directory.

    Only `test_*.py` is collected by pytest, so only `test_*.py` is scanned. `__init__.py`,
    `conftest.py`, other helpers and `__pycache__` are excluded — they are not test modules
    and carry no marker.
    """
    return [
        path for path in sorted(category_dir.rglob("test_*.py")) if "__pycache__" not in path.parts
    ]


def _module_markers(path: Path) -> frozenset[str]:
    """Markers applied module-wide via `pytestmark`.

    Handles both the scalar and the list form::

        pytestmark = pytest.mark.unit
        pytestmark = [pytest.mark.integration]
    """
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    markers: set[str] = set()

    def _marker_name(node: ast.expr) -> str | None:
        # pytest.mark.<name>  ->  Attribute(attr=<name>, value=Attribute(attr="mark"))
        if (
            isinstance(node, ast.Attribute)
            and isinstance(node.value, ast.Attribute)
            and node.value.attr == "mark"
        ):
            return node.attr
        return None

    for node in ast.walk(tree):
        if not isinstance(node, ast.Assign):
            continue
        if not any(isinstance(t, ast.Name) and t.id == "pytestmark" for t in node.targets):
            continue

        value = node.value
        elements = value.elts if isinstance(value, ast.List | ast.Tuple) else [value]
        for element in elements:
            name = _marker_name(element)
            if name is not None:
                markers.add(name)

    return frozenset(markers)


# --------------------------------------------------------------------------- #
# The taxonomy itself
# --------------------------------------------------------------------------- #


def test_registered_markers_match_the_category_directories(backend_root: Path) -> None:
    """The marker registry and the directory layout must not drift apart.

    A directory with no registered marker cannot be selected; a registered marker with no
    directory is a promise nothing keeps.
    """
    registered = _registered_markers(backend_root)
    directories = frozenset(_category_dirs(backend_root))

    assert registered == TEST_CATEGORIES, (
        f"markers registered in pyproject.toml {sorted(registered)} do not match the "
        f"taxonomy {sorted(TEST_CATEGORIES)}"
    )
    assert directories == TEST_CATEGORIES, (
        f"category directories on disk {sorted(directories)} do not match the taxonomy "
        f"{sorted(TEST_CATEGORIES)}"
    )


def test_every_test_module_carries_its_category_marker(backend_root: Path) -> None:
    """An unmarked module is invisible to `make test` — collected by nothing, reported green.

    This is the whole point of the guard: the failure mode is silent. A new test file with
    no `pytestmark` does not fail; it simply never runs, and the suite still passes.
    """
    unmarked: list[str] = []
    mismarked: list[str] = []

    for category, directory in sorted(_category_dirs(backend_root).items()):
        for module in _test_modules(directory):
            relative = module.relative_to(backend_root)
            markers = _module_markers(module)
            if not markers:
                unmarked.append(f"{relative} (expected pytest.mark.{category})")
            elif category not in markers:
                mismarked.append(f"{relative}: has {sorted(markers)}, expected {category!r}")

    assert unmarked == [], (
        "test module(s) with no `pytestmark`. They are selected by NO gate — `make test` "
        "filters on markers, so an unmarked module silently never runs:\n  " + "\n  ".join(unmarked)
    )
    assert mismarked == [], (
        "test module(s) whose marker does not match their category directory:\n  "
        + "\n  ".join(mismarked)
    )


def test_the_scan_actually_finds_test_modules(backend_root: Path) -> None:
    """Anti-vacuity: a scan that walks nothing would pass every check above."""
    directories = _category_dirs(backend_root)
    assert sorted(directories) == sorted(TEST_CATEGORIES)

    total = sum(len(_test_modules(path)) for path in directories.values())
    assert total >= 13, f"expected at least 13 test modules across the taxonomy, found {total}"

    # Every category must actually contain something, or its marker is decorative.
    for category, directory in sorted(directories.items()):
        assert _test_modules(directory), f"category {category!r} contains no test modules"


def test_the_scan_ignores_caches_and_non_test_modules(backend_root: Path) -> None:
    """Only `test_*.py` is collected by pytest, so only `test_*.py` is scanned."""
    for directory in _category_dirs(backend_root).values():
        for module in _test_modules(directory):
            assert module.name.startswith("test_"), module
            assert "__pycache__" not in module.parts, module
            assert module.name != "conftest.py", module


def test_marker_extraction_handles_both_pytestmark_forms(backend_root: Path) -> None:
    """The scalar and list forms are both in use today; both must be understood.

    `test_migrations_postgres.py` uses the list form; everything else uses the scalar form.
    A parser that understood only one would report the other as unmarked — a false positive
    that would get this guard disabled.
    """
    tests = _tests_dir(backend_root)
    scalar = tests / "unit" / "test_clock.py"
    listform = tests / "integration" / "test_migrations_postgres.py"

    assert scalar.is_file() and listform.is_file()
    assert "unit" in _module_markers(scalar), "scalar `pytestmark = pytest.mark.unit` not parsed"
    assert "integration" in _module_markers(listform), (
        "list form `pytestmark = [pytest.mark.integration]` not parsed"
    )
