"""Non-execution constitutional guard — `SIXEYES-CONSTITUTION-003 §2`.

`PROJECT_CONSTITUTION §2` ("Permanent non-execution boundary") forbids ten enumerated
actions and affirms that the human user is the final authority for Trade creation and
live Trade changes. §12 separately forbids the God Engine from "silently promot[ing]
research changes to production".

**Automatic, not manual — the distinction the identifier policy turns on.** §2 does
not forbid closing a Trade; it forbids closing a Trade *automatically*. Milestone 9
(Manual Trade Management) exists precisely to close trades, move stops, change targets
and modify positions **under human authorization**. So this guard forbids
`auto_close_trade`, not `close_trade`. Only names that are execution-facing under
*any* authorization — `place_order`, `route_order`, `send_order`, `submit_order`,
`submit_exchange_message` — are banned outright, because SixEyes may never place or
route an order at all. `test_manual_trade_operations_remain_permitted` locks this in:
a maintainer must not "tighten" the guard into prohibiting what the product is built
to do.

**What this guard can and cannot prove.** Milestone 0 has no Signal type, no Trade
type, no broker adapter — no execution surface. Nothing exists that could *behave*
incorrectly, so no behavioural assertion is possible here. This guard proves
**absence of capability** and **prevents introduction**. The behavioural guards
("Non-ACTIVE Signals never show TAKE TRADE", "Runtime states cannot auto-close
Trades" — `MASTER_ACCEPTANCE_MATRIX`) belong to the milestones that build those
subsystems. Per `CLAUDE_DEFINITION_OF_DONE`, a passing unit test alone is not
completion.

Six fail-closed controls, recorded as decision **D-9** in `BUILD_LOG.md`:

1. **Direct capability scan** — forbidden identifiers in definitions, calls,
   attributes, names, imported bindings.
2. **Reflective capability scan** — `getattr(x, "place_order")` and friends, with
   alias tracking, plus dynamic-namespace subscripts (`globals()["..."]`). An
   ordinary mapping lookup (`config["place_order"]`) is data access, not reflection.
3. **Dynamic import / dynamic code rejection** — `__import__`,
   `importlib.import_module`, `eval`, `exec`, `compile`, including reflective routes
   to them. A static import allowlist is worthless if `__import__("ib_insync")` walks
   past it: the name is built at run time, so nothing static can establish what loads.
   The construct is refused rather than parsed — the conclusion `migration_guard.py`
   reached for procedural SQL.
4. **Declared-distribution allowlist** — every declared dependency must be reviewed.
5. **Production import-root mapping** — every third-party import root in production
   maps to a reviewed, declared distribution. Dev tooling is an approved *dependency*
   but a forbidden production *import*.
6. **Execution ID-prefix guard** — no execution prefix may enter `ID_PREFIXES`.

**Why an allowlist, not a denylist of broker SDKs.** *No broker SDK is
execution-only*: `ib_insync`, `ccxt`, `alpaca-py`, `python-binance`, `schwab-py`,
`tastytrade`, `oandapyV20`, `MetaTrader5`, `robin-stocks`, `tradovate` all ship market
data *and* order entry, because that is what a broker API is. Banning them by name
would prohibit read-only integrations the frozen tree explicitly permits
(`CLAUDE_BUILD_HANDOFF`: "Broker integrations remain read-only"; Rithmic and dxFeed
are approved data providers, GAP-004/GAP-005) while still missing any SDK not on the
list. The capability-derived denylist is provably empty — vacuous. The allowlist
inverts it: every broker SDK, present and future, is caught with no dual-use
classification.

**Matching is on exact identifiers, never substrings.** Reflective constants are read
only in the *attribute-name argument position*, in a *dynamic-namespace* subscript, or
where the resolved value is actually *called*. Never comments, docstrings, or ordinary
mapping keys. This is load-bearing: `migration_guard.py` legitimately uses "execute" in
the SQL sense and the repo's own prose says "no order-routing capability". A substring
grep fires on both, and a guard that cries wolf gets switched off.
"""

from __future__ import annotations

import ast
import re
import sys
import tomllib
from collections.abc import Iterator
from pathlib import Path
from typing import Final

import pytest

from app.core.ids import ID_PREFIXES

pytestmark = pytest.mark.architecture

# Local path constants: this module is currently the only consumer. They are hoisted to
# a shared conftest fixture in the commit that introduces a second consumer (Phase 0.4
# C-8 fixture rule: no prospective fixtures).
_HERE: Final = Path(__file__).resolve()
_BACKEND_ROOT: Final = _HERE.parents[3]
_APP_DIR: Final = _BACKEND_ROOT / "app"
_TESTS_DIR: Final = _APP_DIR / "tests"
_PYPROJECT: Final = _BACKEND_ROOT / "pyproject.toml"
_REPO_ROOT: Final = _BACKEND_ROOT.parent
_CONSTITUTION: Final = _REPO_ROOT / "00_MASTER" / "PROJECT_CONSTITUTION.md"


# --------------------------------------------------------------------------- #
# Frozen prohibitions, pinned verbatim from PROJECT_CONSTITUTION §2 and §12.
# --------------------------------------------------------------------------- #
SECTION_2_HEADING: Final = "## 2. Permanent non-execution boundary"
SECTION_2_PREAMBLE: Final = "No SixEyes subsystem may:"
SECTION_2_FINAL_AUTHORITY: Final = (
    "The human user remains the final authority for Trade creation and live Trade changes."
)

PROHIBITIONS: Final[tuple[str, ...]] = (
    "place an order",
    "route an order to a broker",
    "submit an exchange message",
    "confirm a Trade on behalf of the user",
    "modify an open position automatically",
    "move a stop automatically",
    "change a target automatically",
    "close a Trade automatically",
    "add to a position automatically",
    "bypass account, risk, news, security, or licensing rules",
)

SECTION_12_HEADING: Final = "## 12. God Engine constitution"
SECTION_12_NO_SILENT_PROMOTION: Final = "silently promote research changes to production"


# --------------------------------------------------------------------------- #
# D-9 controls 1 & 2: forbidden capability identifiers, each naming its clause.
#
# A bare name is banned ONLY where the action is forbidden under any authorization.
# Where §2 forbids the action only when *automatic*, the `auto_` form is banned and the
# bare name is deliberately left permitted (Milestone 9 needs it).
# --------------------------------------------------------------------------- #
FORBIDDEN_IDENTIFIERS_BY_PROHIBITION: Final[dict[str, frozenset[str]]] = {
    "place an order": frozenset({"place_order"}),
    "route an order to a broker": frozenset({"route_order", "send_order"}),
    "submit an exchange message": frozenset({"submit_order", "submit_exchange_message"}),
    "confirm a Trade on behalf of the user": frozenset({"auto_confirm_trade"}),
    "modify an open position automatically": frozenset({"auto_modify_position"}),
    "add to a position automatically": frozenset({"auto_add_to_position"}),
    "move a stop automatically": frozenset({"auto_move_stop"}),
    "change a target automatically": frozenset({"auto_change_target"}),
    "close a Trade automatically": frozenset(
        {"auto_close_trade", "auto_close_position", "auto_close"}
    ),
    SECTION_12_NO_SILENT_PROMOTION: frozenset({"auto_promote"}),
}

FORBIDDEN_IDENTIFIERS: Final[frozenset[str]] = frozenset(
    name for names in FORBIDDEN_IDENTIFIERS_BY_PROHIBITION.values() for name in names
)

MANUAL_OPERATIONS_THAT_MUST_STAY_PERMITTED: Final[frozenset[str]] = frozenset(
    {
        "close_trade",
        "close_position",
        "modify_position",
        "add_to_position",
        "move_stop",
        "change_target",
        "confirm_trade",
        "create_order",
        "record_fill",
    }
)

REFLECTIVE_BUILTINS: Final[frozenset[str]] = frozenset({"getattr", "setattr", "delattr"})
REFLECTIVE_METHODS: Final[frozenset[str]] = frozenset(
    {"__getattribute__", "__getattr__", "__setattr__", "__delattr__"}
)
NAMESPACE_BUILTINS: Final[frozenset[str]] = frozenset({"globals", "locals", "vars"})

# D-9 control 3.
DYNAMIC_BUILTINS: Final[frozenset[str]] = frozenset({"__import__", "eval", "exec", "compile"})
DYNAMIC_IMPORTLIB_FUNCTIONS: Final[frozenset[str]] = frozenset({"import_module"})
DYNAMIC_NAMES: Final[frozenset[str]] = DYNAMIC_BUILTINS | DYNAMIC_IMPORTLIB_FUNCTIONS


# --------------------------------------------------------------------------- #
# D-9 control 4: reviewed DECLARED-dependency allowlist (pinned, PEP 503 names).
# --------------------------------------------------------------------------- #
ALLOWED_DECLARED_DISTRIBUTIONS: Final[frozenset[str]] = frozenset(
    {
        "fastapi",
        "pydantic",
        "pydantic-settings",
        "sqlalchemy",
        "alembic",
        "redis",
        "boto3",
        "psycopg",
        "ruff",
        "mypy",
        "pytest",
        "pytest-cov",
        "import-linter",
        "hypothesis",
        "pre-commit",
    }
)


# --------------------------------------------------------------------------- #
# D-9 control 5: reviewed PRODUCTION-import mapping (pinned).
#
# `botocore` is deliberately ABSENT: separate distribution, not declared, and no
# production module imports it (verified). Dev tooling is deliberately ABSENT:
# deriving this from the distribution allowlist would permit `import pytest` in
# production.
# --------------------------------------------------------------------------- #
PRODUCTION_IMPORT_ROOT_TO_DISTRIBUTION: Final[dict[str, str]] = {
    "fastapi": "fastapi",
    "pydantic": "pydantic",
    "pydantic_settings": "pydantic-settings",
    "sqlalchemy": "sqlalchemy",
    "alembic": "alembic",
    "redis": "redis",
    "boto3": "boto3",
    "psycopg": "psycopg",
}

ALLOWED_PRODUCTION_IMPORT_ROOTS: Final[frozenset[str]] = frozenset(
    PRODUCTION_IMPORT_ROOT_TO_DISTRIBUTION
)
FIRST_PARTY_ROOTS: Final[frozenset[str]] = frozenset({"app"})
DEV_ONLY_IMPORT_ROOTS: Final[frozenset[str]] = frozenset(
    {"pytest", "hypothesis", "mypy", "importlinter", "pytest_cov", "pre_commit", "ruff"}
)


# --------------------------------------------------------------------------- #
# D-9 control 6: execution ID prefixes.
#
# Deliberately narrow. `FILL` is NOT forbidden: a Fill is a recorded outcome of a
# manually confirmed Trade (§7). `RT` is Runtime state and legitimately issuable.
# --------------------------------------------------------------------------- #
FORBIDDEN_ID_PREFIXES: Final[frozenset[str]] = frozenset(
    {"ORD", "ORDER", "EXEC", "EXE", "ROUTE", "ROUT"}
)


def _production_modules() -> Iterator[Path]:
    """Every production module under `backend/app/`, excluding tests and caches."""
    for path in sorted(_APP_DIR.rglob("*.py")):
        if _TESTS_DIR in path.parents:
            continue
        if "__pycache__" in path.parts:
            continue
        yield path


def _assigned_values(tree: ast.AST) -> Iterator[tuple[list[ast.expr], ast.expr]]:
    """(targets, value) for every Assign and AnnAssign that has a value."""
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            yield node.targets, node.value
        elif isinstance(node, ast.AnnAssign) and node.value is not None:
            yield [node.target], node.value


def _module_aliases(tree: ast.AST, module: str) -> frozenset[str]:
    """Names bound to `module` by an ACTUAL import. Nothing is assumed.

    Seeding `{module}` unconditionally would treat a local variable named `importlib`
    or `builtins` as the real module. Only real `Import` nodes bind a module name.
    """
    aliases: set[str] = set()
    for node in ast.walk(tree):
        if not isinstance(node, ast.Import):
            continue
        for alias in node.names:
            if alias.name == module:
                aliases.add(alias.asname or module)
            elif alias.name.startswith(module + ".") and alias.asname is None:
                aliases.add(module)
    return frozenset(aliases)


def _callable_aliases(
    tree: ast.AST, module: str, names: frozenset[str], *, seed_bare: bool
) -> frozenset[str]:
    """Local names resolving to one of `names` from `module`, to a fixed point.

    `seed_bare` separates the two cases that matter. **Builtins** exist without any
    import, so the bare name IS the callable and is seeded. **importlib functions** do
    not: a locally defined ``def import_module(...)`` is an ordinary function, so
    nothing is seeded and the name is tracked only via `ImportFrom`, a module attribute,
    or an assignment from a tracked alias.
    """
    module_aliases = _module_aliases(tree, module)
    aliases: set[str] = set(names) if seed_bare else set()

    changed = True
    while changed:
        changed = False

        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and node.module == module:
                for alias in node.names:
                    if alias.name in names:
                        bound = alias.asname or alias.name
                        if bound not in aliases:
                            aliases.add(bound)
                            changed = True

        for targets, value in _assigned_values(tree):
            resolves = (isinstance(value, ast.Name) and value.id in aliases) or (
                isinstance(value, ast.Attribute)
                and value.attr in names
                and isinstance(value.value, ast.Name)
                and value.value.id in module_aliases
            )
            if not resolves:
                continue
            for target in targets:
                if isinstance(target, ast.Name) and target.id not in aliases:
                    aliases.add(target.id)
                    changed = True

    return frozenset(aliases)


def _called_names(tree: ast.AST) -> frozenset[str]:
    """Every bare name that is called somewhere in the module."""
    return frozenset(
        node.func.id
        for node in ast.walk(tree)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
    )


def _is_dynamic_namespace(
    expr: ast.expr, builtins_aliases: frozenset[str], importlib_aliases: frozenset[str]
) -> bool:
    """True if subscripting `expr` resolves a NAME rather than ordinary data.

    Recognised: `globals()` / `locals()` / `vars()`, the injected `__builtins__`
    mapping, and `<builtins|importlib alias>.__dict__`. An ordinary object such as
    `config` or `registry` is NOT a dynamic namespace, so `config["eval"]` is data.
    """
    if (
        isinstance(expr, ast.Call)
        and isinstance(expr.func, ast.Name)
        and expr.func.id in NAMESPACE_BUILTINS
    ):
        return True
    if isinstance(expr, ast.Name) and expr.id == "__builtins__":
        return True
    return (
        isinstance(expr, ast.Attribute)
        and expr.attr == "__dict__"
        and isinstance(expr.value, ast.Name)
        and expr.value.id in (builtins_aliases | importlib_aliases)
    )


def _direct_identifiers(tree: ast.AST) -> Iterator[str]:
    """Exact identifiers from definitions, attributes, names, and imported bindings."""
    for node in ast.walk(tree):
        match node:
            case ast.FunctionDef() | ast.AsyncFunctionDef() | ast.ClassDef():
                yield node.name
            case ast.Attribute():
                yield node.attr
            case ast.Name():
                yield node.id
            case ast.Import() | ast.ImportFrom():
                for alias in node.names:
                    yield alias.name.rsplit(".", 1)[-1]
                    if alias.asname:
                        yield alias.asname
            case _:
                continue


def _reflective_attr_name(
    expr: ast.AST, reflective_aliases: frozenset[str], builtins_aliases: frozenset[str]
) -> str | None:
    """The constant attribute name a getattr-family call resolves, if any."""
    if not isinstance(expr, ast.Call):
        return None

    func = expr.func
    index: int | None = None
    if isinstance(func, ast.Name) and func.id in reflective_aliases:
        index = 1
    elif isinstance(func, ast.Attribute):
        if (
            func.attr in REFLECTIVE_BUILTINS
            and isinstance(func.value, ast.Name)
            and func.value.id in builtins_aliases
        ):
            index = 1
        elif func.attr in REFLECTIVE_METHODS:
            index = 0

    if index is None or len(expr.args) <= index:
        return None
    arg = expr.args[index]
    if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
        return arg.value
    return None


def _subscript_key(expr: ast.AST) -> str | None:
    """The constant string key of a subscript, if any."""
    if not isinstance(expr, ast.Subscript):
        return None
    key = expr.slice
    if isinstance(key, ast.Constant) and isinstance(key.value, str):
        return key.value
    return None


def _reflectively_resolved_names(tree: ast.AST) -> Iterator[str]:
    """Capability names resolved by reflection.

    getattr-family calls always resolve an attribute, so their constant name argument
    is read. Subscripts are read only on a genuine dynamic namespace — an ordinary
    mapping lookup is data access, not reflection.
    """
    builtins_aliases = _module_aliases(tree, "builtins")
    importlib_aliases = _module_aliases(tree, "importlib")
    reflective_aliases = _callable_aliases(tree, "builtins", REFLECTIVE_BUILTINS, seed_bare=True)

    for node in ast.walk(tree):
        name = _reflective_attr_name(node, reflective_aliases, builtins_aliases)
        if name is not None:
            yield name
            continue
        key = _subscript_key(node)
        if (
            key is not None
            and isinstance(node, ast.Subscript)
            and _is_dynamic_namespace(node.value, builtins_aliases, importlib_aliases)
        ):
            yield key


def _dynamic_execution_calls(tree: ast.AST) -> Iterator[str]:
    """Dynamic-import / dynamic-code sites: direct, aliased, or reflective.

    A reflectively resolved dynamic name counts only when it is resolved through a
    known dynamic namespace, is immediately called, or is assigned to an alias that is
    later called. So `registry["import_module"]` alone is benign data access, while
    `h = registry["import_module"]; h("os")` is not.
    """
    builtins_aliases = _module_aliases(tree, "builtins")
    importlib_aliases = _module_aliases(tree, "importlib")
    reflective_aliases = _callable_aliases(tree, "builtins", REFLECTIVE_BUILTINS, seed_bare=True)

    dynamic_aliases = _callable_aliases(tree, "builtins", DYNAMIC_BUILTINS, seed_bare=True)
    dynamic_aliases |= _callable_aliases(
        tree, "importlib", DYNAMIC_IMPORTLIB_FUNCTIONS, seed_bare=False
    )
    called = _called_names(tree)

    def _resolved(expr: ast.expr) -> str | None:
        name = _reflective_attr_name(expr, reflective_aliases, builtins_aliases)
        if name is not None:
            return name
        return _subscript_key(expr)

    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue

        func = node.func
        if isinstance(func, ast.Name) and func.id in dynamic_aliases:
            yield func.id
        elif isinstance(func, ast.Attribute) and isinstance(func.value, ast.Name):
            qualifier = func.value.id
            via_importlib = (
                func.attr in DYNAMIC_IMPORTLIB_FUNCTIONS and qualifier in importlib_aliases
            )
            via_builtins = func.attr in DYNAMIC_BUILTINS and qualifier in builtins_aliases
            if via_importlib or via_builtins:
                yield f"{qualifier}.{func.attr}"

        # (b) the reflectively resolved value is immediately called
        resolved = _resolved(func)
        if resolved in DYNAMIC_NAMES:
            yield f"reflective:{resolved}"

    for node in ast.walk(tree):
        # (a) resolved through a known dynamic namespace
        key = _subscript_key(node)
        if (
            key in DYNAMIC_NAMES
            and isinstance(node, ast.Subscript)
            and _is_dynamic_namespace(node.value, builtins_aliases, importlib_aliases)
        ):
            yield f"reflective:{key}"

    # (c) assigned to an alias that is later called
    for targets, value in _assigned_values(tree):
        resolved = _resolved(value)
        if resolved not in DYNAMIC_NAMES:
            continue
        if any(isinstance(t, ast.Name) and t.id in called for t in targets):
            yield f"reflective:{resolved}"


def _import_roots(tree: ast.AST) -> Iterator[str]:
    """Top-level module root of every absolute import. Relative imports are skipped."""
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                yield alias.name.split(".", 1)[0]
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                continue
            if node.module:
                yield node.module.split(".", 1)[0]


def _normalise_distribution(raw: str) -> str:
    """PEP 503 normalisation of a requirement string to its distribution name."""
    name = re.split(r"[<>=!~\[;\s]", raw.strip(), maxsplit=1)[0]
    return re.sub(r"[-_.]+", "-", name).lower()


def _declared_distributions() -> set[str]:
    """Every distribution declared in pyproject: runtime, extras, and dev groups."""
    with _PYPROJECT.open("rb") as handle:
        data = tomllib.load(handle)

    requirements: list[str] = []
    project = data.get("project", {})
    requirements.extend(project.get("dependencies", []))
    for extra in project.get("optional-dependencies", {}).values():
        requirements.extend(extra)
    for group in data.get("dependency-groups", {}).values():
        requirements.extend(item for item in group if isinstance(item, str))

    return {_normalise_distribution(item) for item in requirements}


def _frozen_section(heading: str) -> str:
    """The body of a PROJECT_CONSTITUTION section, up to the next top-level heading."""
    text = _CONSTITUTION.read_text(encoding="utf-8")
    rest = text[text.index(heading) + len(heading) :]
    end = rest.find("\n## ")
    return rest if end == -1 else rest[:end]


def _parsed_production_modules() -> Iterator[tuple[Path, ast.Module]]:
    for path in _production_modules():
        yield path, ast.parse(path.read_text(encoding="utf-8"), filename=str(path))


# --------------------------------------------------------------------------- #
# 1. Capability scan — direct
# --------------------------------------------------------------------------- #


def test_production_source_declares_no_execution_capability() -> None:
    """No production module may define, call, or reference an execution symbol."""
    offences = [
        f"{path.relative_to(_BACKEND_ROOT)}: {name}"
        for path, tree in _parsed_production_modules()
        for name in sorted({n for n in _direct_identifiers(tree) if n in FORBIDDEN_IDENTIFIERS})
    ]
    assert offences == [], (
        "PROJECT_CONSTITUTION §2 (Permanent non-execution boundary) violated — "
        "production code references an order-routing / auto-execution capability:\n  "
        + "\n  ".join(offences)
    )


def test_the_scan_actually_covers_production_modules() -> None:
    """Anti-vacuity: a scan that walks nothing would pass trivially."""
    modules = list(_production_modules())
    assert len(modules) >= 10, f"production scan found only {len(modules)} modules"
    assert not any(_TESTS_DIR in path.parents for path in modules), "scan leaked into tests/"


def test_the_scan_excludes_the_test_suite() -> None:
    """This guard must not scan itself, or other tests, as production capability."""
    assert _HERE not in set(_production_modules()), "the non-execution guard is scanning itself"


def test_manual_trade_operations_remain_permitted() -> None:
    """Guard the guard: §2 forbids these actions AUTOMATICALLY, not at all.

    Milestone 9 (Manual Trade Management) exists to close trades, move stops, change
    targets and modify positions under explicit human authorization (§7). A maintainer
    must not tighten this denylist into prohibiting approved architecture.
    """
    overreach = sorted(MANUAL_OPERATIONS_THAT_MUST_STAY_PERMITTED & FORBIDDEN_IDENTIFIERS)
    assert overreach == [], (
        "the guard has overreached: these are human-authorized manual operations "
        f"required by §7 / Milestone 9, not automatic execution: {overreach}"
    )
    assert {"auto_close_trade", "auto_move_stop", "auto_modify_position"} <= FORBIDDEN_IDENTIFIERS


# --------------------------------------------------------------------------- #
# 2. Capability scan — reflective
# --------------------------------------------------------------------------- #


def test_production_source_uses_no_reflective_execution_lookup() -> None:
    """Reflection is not an escape hatch from §2."""
    offences = [
        f"{path.relative_to(_BACKEND_ROOT)}: reflective lookup of {name!r}"
        for path, tree in _parsed_production_modules()
        for name in sorted(
            {n for n in _reflectively_resolved_names(tree) if n in FORBIDDEN_IDENTIFIERS}
        )
    ]
    assert offences == [], (
        "PROJECT_CONSTITUTION §2 violated — production code reflectively resolves an "
        "order-routing / auto-execution capability:\n  " + "\n  ".join(offences)
    )


@pytest.mark.parametrize(
    "source",
    [
        'getattr(broker, "place_order")',
        'import builtins\nbuiltins.getattr(broker, "place_order")',
        'import builtins as b\nb.getattr(broker, "place_order")',
        'from builtins import getattr as g\ng(broker, "place_order")',
        'g = getattr\ng(broker, "place_order")',
        'import builtins\ng = builtins.getattr\ng(broker, "place_order")',
        'import builtins as b\ng = b.getattr\ng(broker, "place_order")',
        'g: object = getattr\ng(broker, "place_order")',
        'h = getattr\ng = h\ng(broker, "route_order")',
        'setattr(engine, "auto_promote", fn)',
        'delattr(engine, "auto_close_trade")',
        'broker.__getattribute__("route_order")',
        'broker.__setattr__("submit_order", fn)',
        'globals()["submit_order"]',
        'vars(module)["auto_close_position"]',
    ],
)
def test_reflective_scanner_detects_capability_lookups(source: str) -> None:
    """Regression: aliased, qualified, annotated, dunder and namespace forms."""
    names = set(_reflectively_resolved_names(ast.parse(source)))
    assert names & FORBIDDEN_IDENTIFIERS, f"reflective lookup not detected: {source!r}"


@pytest.mark.parametrize(
    "source",
    [
        'getattr(obj, name, "place_order")',
        'setattr(obj, name, "route_order")',
        'log.info("no order routing exists")',
        'describe("place_order")',
        'raise ValueError("place_order is forbidden")',
        'getattr(clock, "now")',
        'config["dependencies"]',
        'config["place_order"]',
        'registry["route_order"]',
        'getattr(trade, "close_trade")',
        'namespace["modify_position"]',
        "builtins = object()\nbuiltins.getattr",
    ],
)
def test_reflective_scanner_does_not_fire_on_benign_code(source: str) -> None:
    """A false-positive guard is a guard that gets disabled."""
    names = set(_reflectively_resolved_names(ast.parse(source)))
    assert not (names & FORBIDDEN_IDENTIFIERS), f"false positive: {source!r}"


# --------------------------------------------------------------------------- #
# 3. Dynamic import / dynamic code rejection
# --------------------------------------------------------------------------- #


def test_production_source_performs_no_dynamic_execution() -> None:
    """`__import__`, `importlib.import_module`, `eval`, `exec`, `compile` are refused."""
    offences = [
        f"{path.relative_to(_BACKEND_ROOT)}: {call}"
        for path, tree in _parsed_production_modules()
        for call in sorted(set(_dynamic_execution_calls(tree)))
    ]
    assert offences == [], (
        "Dynamic import / dynamic code execution in production. It bypasses the reviewed "
        "import allowlist (decision D-9) and can load an order-routing SDK whose name "
        "never appears in the source:\n  " + "\n  ".join(offences)
    )


@pytest.mark.parametrize(
    "source",
    [
        '__import__("ib_insync")',
        'import builtins\nbuiltins.__import__("ib_insync")',
        'import importlib\nimportlib.import_module("ib_insync")',
        'import importlib as il\nil.import_module("ib_insync")',
        'from importlib import import_module as load\nload("ib_insync")',
        'import importlib\nloader = importlib.import_module\nloader("ib_insync")',
        'import importlib as il\nloader = il.import_module\nloader("ib_insync")',
        'loader: object = __import__\nloader("ib_insync")',
        'getattr(importlib, "import_module")("ib_insync")',
        'importlib.__getattribute__("import_module")("ib_insync")',
        'import importlib\nimportlib.__dict__["import_module"]("ib_insync")',
        'globals()["__import__"]("ib_insync")',
        '__builtins__["__import__"]("ib_insync")',
        'h = registry["import_module"]\nh("ib_insync")',
        'eval("1+1")',
        'exec("import ib_insync")',
        'compile("x", "<s>", "exec")',
        'e = eval\ne("1+1")',
    ],
)
def test_dynamic_execution_scanner_detects_every_form(source: str) -> None:
    """Direct, qualified, aliased, annotated, reflective, and call-through forms."""
    assert set(_dynamic_execution_calls(ast.parse(source))), f"missed: {source!r}"


@pytest.mark.parametrize(
    "source",
    [
        "import importlib",
        'from app.core import ids\nids.new_id("SIG")',
        'def import_module(spec):\n    return spec\nimport_module("thing")',
        'importlib = object()\nimportlib.import_module("ordinary")',
        'config["eval"]',
        'metadata["compile"]',
        'registry["import_module"]',
    ],
)
def test_dynamic_execution_scanner_does_not_fire_on_benign_code(source: str) -> None:
    """Ordinary lookups and local definitions are not dynamic execution."""
    found = set(_dynamic_execution_calls(ast.parse(source)))
    assert found == set(), f"false positive: {source!r} -> {found}"


# --------------------------------------------------------------------------- #
# 4. Declared-dependency allowlist (D-9)
# --------------------------------------------------------------------------- #


def test_every_declared_dependency_is_on_the_reviewed_allowlist() -> None:
    """Fail closed on ANY new dependency until a human reviews it.

    This is what catches a broker SDK. A denylist cannot: no broker SDK is
    execution-only, so a capability-derived denylist is provably empty. import-linter
    cannot either — its vendor-SDK contract is vacuous while the package is uninstalled,
    and a declared-but-unimported dependency has no import-graph edge to break.
    """
    unreviewed = sorted(_declared_distributions() - ALLOWED_DECLARED_DISTRIBUTIONS)
    assert unreviewed == [], (
        "Unreviewed dependency declared in pyproject.toml. Every dependency must be "
        "reviewed against PROJECT_CONSTITUTION §2 (no order routing, no automated "
        "execution) and added to ALLOWED_DECLARED_DISTRIBUTIONS (decision D-9). "
        f"Unreviewed: {unreviewed}"
    )


def test_the_dependency_scan_actually_reads_dependencies() -> None:
    """Anti-vacuity: an empty declared set would make the check above trivial."""
    assert {"fastapi", "sqlalchemy", "alembic", "psycopg"} <= _declared_distributions()


def test_allowlist_is_not_broader_than_what_is_declared() -> None:
    """An allowlist broader than the real dependency set pre-approves unused packages."""
    stale = sorted(ALLOWED_DECLARED_DISTRIBUTIONS - _declared_distributions())
    assert stale == [], f"ALLOWED_DECLARED_DISTRIBUTIONS contains undeclared entries: {stale}"


# --------------------------------------------------------------------------- #
# 5. Production import-root mapping (D-9)
# --------------------------------------------------------------------------- #


def test_production_imports_only_stdlib_first_party_or_allowlisted_roots() -> None:
    """Catches a vendored SDK that never appears in pyproject at all."""
    permitted = ALLOWED_PRODUCTION_IMPORT_ROOTS | FIRST_PARTY_ROOTS | set(sys.stdlib_module_names)
    offences = [
        f"{path.relative_to(_BACKEND_ROOT)}: import {root}"
        for path, tree in _parsed_production_modules()
        for root in sorted({r for r in _import_roots(tree) if r not in permitted})
    ]
    assert offences == [], (
        "Unreviewed third-party import in production code. Every import root must be "
        "stdlib, first-party (`app`), or mapped in PRODUCTION_IMPORT_ROOT_TO_DISTRIBUTION "
        "(decision D-9). Offending:\n  " + "\n  ".join(offences)
    )


def test_every_production_import_root_maps_to_a_reviewed_declared_distribution() -> None:
    """The two controls must not drift: a permitted root needs a real package behind it."""
    declared = _declared_distributions()
    for root, dist in sorted(PRODUCTION_IMPORT_ROOT_TO_DISTRIBUTION.items()):
        assert dist in ALLOWED_DECLARED_DISTRIBUTIONS, (
            f"production import root {root!r} maps to {dist!r}, which is not on the "
            "reviewed distribution allowlist"
        )
        assert dist in declared, (
            f"production import root {root!r} maps to {dist!r}, which is not declared "
            "in pyproject.toml"
        )


def test_no_undeclared_transitive_dependency_is_authorised() -> None:
    """`botocore` is boto3's transitive dep, is not declared, and is not imported."""
    assert "botocore" not in ALLOWED_PRODUCTION_IMPORT_ROOTS
    assert "botocore" not in ALLOWED_DECLARED_DISTRIBUTIONS


def test_dev_tooling_is_never_importable_by_production() -> None:
    """Dev tools are approved DEPENDENCIES but forbidden IMPORTS in production."""
    permitted = ALLOWED_PRODUCTION_IMPORT_ROOTS | FIRST_PARTY_ROOTS | set(sys.stdlib_module_names)
    leaked = sorted(DEV_ONLY_IMPORT_ROOTS & permitted)
    assert leaked == [], f"dev-only tooling is importable by production code: {leaked}"
    assert {"pytest", "hypothesis", "mypy"} <= ALLOWED_DECLARED_DISTRIBUTIONS


def test_import_allowlist_resolves_the_roots_production_actually_uses() -> None:
    """Anti-vacuity: the allowlist must cover what production imports today."""
    assert {"sqlalchemy", "pydantic"} <= ALLOWED_PRODUCTION_IMPORT_ROOTS
    assert "pydantic_settings" in ALLOWED_PRODUCTION_IMPORT_ROOTS
    assert not ALLOWED_PRODUCTION_IMPORT_ROOTS & {"ib_insync", "ccxt", "alpaca"}


# --------------------------------------------------------------------------- #
# 6. Execution ID-prefix guard (D-9)
# --------------------------------------------------------------------------- #


def test_id_registry_declares_no_execution_prefix() -> None:
    """`ID_PREFIXES` must never issue an identifier for an order or an execution."""
    offending = sorted({p.upper() for p in ID_PREFIXES} & FORBIDDEN_ID_PREFIXES)
    assert offending == [], (
        f"PROJECT_CONSTITUTION §2 violated — ID_PREFIXES issues execution IDs: {offending}"
    )


def test_recording_a_trade_or_fill_remains_legitimate() -> None:
    """Guard the guard: §7 requires a Trade record with fills. Recording is permitted."""
    assert "TRD" in ID_PREFIXES
    assert not FORBIDDEN_ID_PREFIXES & {"TRD", "FILL", "RT"}


# --------------------------------------------------------------------------- #
# 7. Frozen-text anchor (§2 and §12)
# --------------------------------------------------------------------------- #


def test_every_forbidden_identifier_traces_to_a_frozen_prohibition() -> None:
    """No identifier may be denied without naming the clause that forbids it."""
    permitted_keys = set(PROHIBITIONS) | {SECTION_12_NO_SILENT_PROMOTION}
    unexplained = sorted(set(FORBIDDEN_IDENTIFIERS_BY_PROHIBITION) - permitted_keys)
    assert unexplained == [], f"forbidden identifiers with no frozen provenance: {unexplained}"
    assert FORBIDDEN_IDENTIFIERS, "the denylist is empty — the guard would be vacuous"


@pytest.mark.parametrize("prohibition", PROHIBITIONS)
def test_pinned_prohibitions_match_the_frozen_text(prohibition: str) -> None:
    """Each pinned §2 prohibition must still appear verbatim in the frozen constitution.

    Skipped when the frozen tree is absent: `00_MASTER/` is an *input*, not a deliverable
    (it is not packaged), so requiring it would fail from the shipped artifact. The
    literal pins remain the primary, always-on assertion.
    """
    if not _CONSTITUTION.is_file():
        pytest.skip(f"frozen authority not present at {_CONSTITUTION}")

    assert prohibition in _frozen_section(SECTION_2_HEADING), (
        f"PROJECT_CONSTITUTION §2 no longer contains the pinned prohibition "
        f"{prohibition!r} — the guard and the frozen text have drifted apart"
    )


def test_frozen_section_2_structure_is_intact() -> None:
    """The §2 preamble and the final-authority clause must still stand."""
    if not _CONSTITUTION.is_file():
        pytest.skip(f"frozen authority not present at {_CONSTITUTION}")

    section = _frozen_section(SECTION_2_HEADING)
    assert SECTION_2_PREAMBLE in section
    assert SECTION_2_FINAL_AUTHORITY in section


def test_no_prohibition_was_added_or_dropped_in_the_frozen_text() -> None:
    """The frozen §2 must contain exactly the ten prohibitions pinned here.

    Catches an *addition* to §2 that this guard does not yet enforce — the drift
    direction a per-item `in` check would silently miss.
    """
    if not _CONSTITUTION.is_file():
        pytest.skip(f"frozen authority not present at {_CONSTITUTION}")

    section = _frozen_section(SECTION_2_HEADING)
    preamble_at = section.index(SECTION_2_PREAMBLE)
    bullets = [
        line.strip()[2:].rstrip(",.")
        for line in section[preamble_at:].splitlines()
        if line.strip().startswith("- ")
    ]
    assert bullets == list(PROHIBITIONS), (
        "PROJECT_CONSTITUTION §2's prohibition list has changed. The guard pins:\n"
        f"  {list(PROHIBITIONS)}\nthe frozen text now says:\n  {bullets}"
    )


def test_section_12_promotion_clause_is_intact() -> None:
    """`auto_promote` is forbidden by §12; anchor that clause too.

    Without this, the provenance test would only be checking a constant this file
    declares about itself.
    """
    if not _CONSTITUTION.is_file():
        pytest.skip(f"frozen authority not present at {_CONSTITUTION}")

    assert SECTION_12_NO_SILENT_PROMOTION in _frozen_section(SECTION_12_HEADING), (
        "PROJECT_CONSTITUTION §12 no longer forbids silently promoting research changes "
        "to production — the provenance for `auto_promote` has drifted"
    )
