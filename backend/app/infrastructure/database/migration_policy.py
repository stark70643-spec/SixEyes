"""Static policy checks over migration source files (pre-execution enforcement).

Authority: `SIXEYES-DATA-DB-001` §6 (UTC timestamps), §7 (money), §11 (audit-table
protection, deterministic forward migrations).

This is the **pre-execution** half of enforcement; the runtime guard in
``migration_guard`` is the other half. Both share the one canonical protected-table
registry. This module is deliberately **ORM-free** (it imports no SQLAlchemy), so the
gate runs in CI and in a pre-commit hook on a machine with no database driver
installed. A gate that needs the ORM to boot is a gate that gets skipped.

Resolution, not pattern-matching
--------------------------------
An earlier version matched the literal names ``op`` and ``sa``, so all of these slipped
through::

    from alembic import op as operations      # aliased op
    operations.drop_table("audit_events")

    op.drop_table(table_name="audit_events")  # keyword argument
    op.alter_column("audit_events", ...)      # op not modelled
    with op.batch_alter_table("audit_events") as batch_op:
        batch_op.drop_column("payload")       # batch ops not modelled

    from sqlalchemy import Float as F         # aliased type
    sa.Column("price", F())

    MoneyType = sa.Float                      # aliased via assignment
    postgresql.TIMESTAMP(timezone=False)      # dialect type

This module therefore builds a **symbol table** for the module under inspection —
resolving import aliases, dialect modules, and simple assignment aliases — and resolves
each call and each column type through it.

**Unknown styles fail closed.** If an Alembic operation cannot be recognized, or a
column type cannot be resolved to a canonical name, that is a violation, not a pass.
Silence is never taken as safety.
"""

from __future__ import annotations

import ast
import re
from dataclasses import dataclass
from pathlib import Path

from app.infrastructure.database.column_policy import (
    ALLOWED_MONEY_TYPES,
    ALLOWED_TEMPORAL_TYPES,
    FORBIDDEN_MONEY_TYPES,
    MONETARY_NAME_HINTS,
    TEMPORAL_NAME_HINTS,
)
from app.infrastructure.database.migration_guard import (
    AmbiguousDestructiveSql,
    ProceduralSqlForbidden,
    ProtectedTableViolation,
    RawSqlForbidden,
    assert_raw_sql_allowed,
)
from app.infrastructure.database.protected_tables import is_protected

# --- Alembic operation vocabulary -------------------------------------------

#: Destructive ops -> the parameter name and position holding the target table.
DESTRUCTIVE_OPS: dict[str, tuple[str, int]] = {
    "drop_table": ("table_name", 0),
    "rename_table": ("old_table_name", 0),
    "drop_column": ("table_name", 0),
    "alter_column": ("table_name", 0),
    "drop_constraint": ("table_name", 1),  # (constraint_name, table_name)
    "drop_index": ("table_name", 1),
}

#: Additive ops — safe on any table, including protected ones (append-only stays append).
SAFE_OPS: frozenset[str] = frozenset(
    {
        "create_table",
        "add_column",
        "create_index",
        "create_unique_constraint",
        "create_foreign_key",
        "create_check_constraint",
        "create_primary_key",
        "create_table_comment",
        "bulk_insert",
    }
)

#: Ops handled by dedicated logic.
SPECIAL_OPS: frozenset[str] = frozenset({"execute", "batch_alter_table"})

#: Bind/connection accessors — grabbing the raw connection is an escape hatch around the
#: typed operations and the raw-SQL policy (F3). `get_context` also enables non-deterministic
#: dialect branching (§11). Both are refused.
BIND_OPS: frozenset[str] = frozenset({"get_bind", "get_context"})

KNOWN_OPS: frozenset[str] = frozenset(DESTRUCTIVE_OPS) | SAFE_OPS | SPECIAL_OPS

#: Batch operations permitted on a protected table (additive only).
SAFE_BATCH_PREFIXES: tuple[str, ...] = ("add_", "create_")

# --- F3: imports, dynamic execution, bind escape, indirection ---------------

#: Migrations may import ONLY these exact modules (not "any sqlalchemy/alembic submodule").
ALLOWED_MODULES: frozenset[str] = frozenset(
    {
        "__future__",
        "typing",
        "collections",
        "collections.abc",
        "decimal",
        "datetime",
        "uuid",
        "sqlalchemy",
        "sqlalchemy.dialects",
        "sqlalchemy.dialects.postgresql",
        "sqlalchemy.types",
        "sqlalchemy.sql",
        "alembic",
        "alembic.op",
    }
)

#: Symbols refused even from an allowed module: engine/connection factories are a direct
#: bind-escape vector.
DENIED_IMPORT_SYMBOLS: frozenset[str] = frozenset(
    {"create_engine", "create_async_engine", "create_mock_engine", "engine_from_config"}
)

#: Dynamic-dispatch / reflection builtins — refused wherever their name is referenced.
DYNAMIC_BUILTINS: frozenset[str] = frozenset(
    {
        "eval",
        "exec",
        "compile",
        "__import__",
        "getattr",
        "setattr",
        "delattr",
        "globals",
        "locals",
        "vars",
    }
)

#: Side-effectful builtins that have no place in a deterministic migration.
SIDE_EFFECT_BUILTINS: frozenset[str] = frozenset({"open", "breakpoint", "input", "exit", "quit"})

#: Connection/cursor methods; a call to any of these on a non-``op`` receiver is a bind
#: escape. (``op.execute`` is the one legitimate ``execute`` and is routed to the raw-SQL
#: policy instead.)
BIND_ESCAPE_METHODS: frozenset[str] = frozenset(
    {
        "execute",
        "exec_driver_sql",
        "executemany",
        "cursor",
        "raw_connection",
        "connect",
        "execution_options",
        "scalar",
        "scalars",
        "mappings",
    }
)


def _is_dunder(name: str) -> bool:
    return len(name) > 4 and name.startswith("__") and name.endswith("__")


# --- F4: alter_column / Column type enforcement -----------------------------

#: Exact reviewed canonical column types. Every `type_` (and Column type) must resolve to
#: one of these; ``ARRAY``/``Enum`` wrappers are validated recursively. Anything else — a
#: custom TypeDecorator/UserDefinedType, an unresolved name, a dynamically built type — is
#: refused (UNRESOLVED_TYPE). Binary floats are present (valid for non-money columns) but
#: rejected on monetary columns by the money policy.
ALTER_COLUMN_TYPE_ALLOWLIST: frozenset[str] = frozenset(
    {
        "Numeric",
        "NUMERIC",
        "DECIMAL",
        "Decimal",
        "Integer",
        "INTEGER",
        "BigInteger",
        "BIGINT",
        "SmallInteger",
        "SMALLINT",
        "Float",
        "FLOAT",
        "REAL",
        "Real",
        "Double",
        "DOUBLE",
        "DOUBLE_PRECISION",
        "DoublePrecision",
        "Boolean",
        "BOOLEAN",
        "String",
        "VARCHAR",
        "Text",
        "TEXT",
        "Unicode",
        "UnicodeText",
        "CHAR",
        "CITEXT",
        "DateTime",
        "DATETIME",
        "TIMESTAMP",
        "TimeStamp",
        "Date",
        "DATE",
        "Time",
        "TIME",
        "Interval",
        "INTERVAL",
        "LargeBinary",
        "BYTEA",
        "Uuid",
        "UUID",
        "JSON",
        "JSONB",
        "INET",
        "CIDR",
        "MACADDR",
        "Enum",
        "ENUM",
        "ARRAY",
    }
)

#: The exact keyword arguments an ordinary migration may pass to op.alter_column. Any other
#: keyword (or **kwargs) can hide dialect SQL and is refused (ALTER_AMBIGUOUS); the raw
#: ``postgresql_using`` fragment is refused explicitly (RAW_SQL_FORBIDDEN).
OP_ALTER_COLUMN_KEYWORDS: frozenset[str] = frozenset(
    {
        "table_name",
        "column_name",
        "nullable",
        "comment",
        "server_default",
        "new_column_name",
        "type_",
        "existing_type",
        "existing_server_default",
        "existing_nullable",
        "existing_comment",
        "schema",
    }
)

#: batch_op.alter_column reviewed keywords (no table_name/schema; +insert_before/after).
BATCH_ALTER_COLUMN_KEYWORDS: frozenset[str] = frozenset(
    {
        "column_name",
        "nullable",
        "comment",
        "server_default",
        "new_column_name",
        "type_",
        "existing_type",
        "existing_server_default",
        "existing_nullable",
        "existing_comment",
        "insert_before",
        "insert_after",
    }
)

#: Positional argument indices differ between op and batch alter_column.
#: (column_name, server_default, new_column_name, type_)
_OP_ALTER_INDICES: tuple[int, int, int, int] = (1, 4, 5, 6)
_BATCH_ALTER_INDICES: tuple[int, int, int, int] = (0, 3, 4, 5)

#: A ``server_default`` string is accepted only as a strict scalar literal: a decimal
#: number, a boolean/null keyword, or simple single-quoted text. Anything with a paren,
#: cast, operator, comment, semicolon, function shape, or identifier is refused.
_SAFE_DEFAULT_STRING: re.Pattern[str] = re.compile(
    r"-?\d+(\.\d+)?|(?i:true|false|null)|'[A-Za-z0-9 _.\-]*'"
)


def _is_literal_scalar(node: ast.expr) -> bool:
    """True for a literal constant or a unary-signed literal constant (e.g. ``-1``)."""
    if isinstance(node, ast.Constant):
        return True
    return (
        isinstance(node, ast.UnaryOp)
        and isinstance(node.op, ast.USub | ast.UAdd)
        and isinstance(node.operand, ast.Constant)
    )


def _literal_int(node: ast.expr | None) -> int | None:
    """Return the value of a literal integer AST node (incl. unary +/-), else None."""
    if (
        isinstance(node, ast.Constant)
        and isinstance(node.value, int)
        and not isinstance(node.value, bool)
    ):
        return node.value
    if (
        isinstance(node, ast.UnaryOp)
        and isinstance(node.op, ast.USub | ast.UAdd)
        and isinstance(node.operand, ast.Constant)
        and isinstance(node.operand.value, int)
        and not isinstance(node.operand.value, bool)
    ):
        return -node.operand.value if isinstance(node.op, ast.USub) else node.operand.value
    return None


def _safe_server_default(node: ast.expr) -> bool:
    """True if ``node`` is an exact, safe scalar-literal server default.

    Accepts None, bool, integer constants, and strict reviewed strings (decimal, boolean/
    null keyword, simple quoted text). Rejects Python float constants (binary, non-finite),
    any other string (function-looking, casts, operators, ``;``, comments, identifiers),
    ``sa.text(...)``, calls, and variables.
    """
    if not isinstance(node, ast.Constant):
        return False
    value = node.value
    if value is None or isinstance(value, bool):
        return True
    if isinstance(value, int):  # bool already handled above
        return True
    if isinstance(value, float):
        return False
    if isinstance(value, str):
        return _SAFE_DEFAULT_STRING.fullmatch(value) is not None
    return False


@dataclass(frozen=True)
class PolicyViolation:
    """A single migration-policy violation."""

    path: str
    line: int
    rule: str
    message: str

    def __str__(self) -> str:
        return f"{self.path}:{self.line}: [{self.rule}] {self.message}"


def _literal_str(node: ast.expr | None) -> str | None:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    return None


def _is_monetary(column_name: str) -> bool:
    lowered = column_name.lower()
    return any(hint in lowered for hint in MONETARY_NAME_HINTS)


def _is_temporal(column_name: str) -> bool:
    lowered = column_name.lower()
    return any(hint in lowered for hint in TEMPORAL_NAME_HINTS)


class _MigrationChecker(ast.NodeVisitor):
    """Resolves aliases, then checks every operation and column against policy."""

    def __init__(self, path: str) -> None:
        self.path = path
        self.violations: list[PolicyViolation] = []

        # names bound to the Alembic `op` object (canonical: `op`)
        self.op_names: set[str] = set()
        # names bound to a SQLAlchemy-ish module (sa, sqlalchemy, postgresql, ...)
        self.module_names: set[str] = set()
        # names bound to the `alembic` module (for alembic.op.<method> resolution)
        self.alembic_names: set[str] = set()
        # names bound to the `alembic.op` module (import alembic.op as ao -> ao.<method>)
        self.op_module_names: set[str] = set()
        # local name -> canonical op method (from alembic.op import drop_table as dt)
        self.op_bound_methods: dict[str, str] = {}
        # local name -> canonical SQLAlchemy type name (Float, DateTime, Numeric, ...)
        self.type_names: dict[str, str] = {}
        # batch context variable -> table it was opened on (None = unresolved)
        self.batch_tables: dict[str, str | None] = {}

    def _is_trusted_name(self, name: str) -> bool:
        """True if ``name`` is a tracked alias whose meaning the checker relies on."""
        return (
            name in self.op_names
            or name in self.module_names
            or name in self.alembic_names
            or name in self.op_module_names
            or name in self.op_bound_methods
        )

    # -- reporting -----------------------------------------------------------

    def _add(self, node: ast.AST, rule: str, message: str) -> None:
        self.violations.append(
            PolicyViolation(
                path=self.path,
                line=getattr(node, "lineno", 0),
                rule=rule,
                message=message,
            )
        )

    # -- symbol table --------------------------------------------------------

    def visit_Import(self, node: ast.Import) -> None:
        for alias in node.names:
            module = alias.name
            if module not in ALLOWED_MODULES:
                self._add(
                    node,
                    "FORBIDDEN_IMPORT",
                    f"import of {module!r} is not permitted in a migration. Ordinary "
                    "migrations may import only Alembic op, SQLAlchemy, and a small set of "
                    "stdlib modules; database drivers, subprocess/os, importlib, ctypes and "
                    "similar are refused (fail closed).",
                )
                continue
            # `import X.Y [as z]` binds `z` (if aliased) else the root package name `X`.
            bound = alias.asname or module.split(".")[0]
            root = module.split(".")[0]
            if root == "sqlalchemy":
                self.module_names.add(bound)
            if module == "alembic":
                self.alembic_names.add(bound)
            elif module == "alembic.op":
                # `import alembic.op` (no alias) binds `alembic`; `... as ao` binds `ao`.
                if alias.asname:
                    self.op_module_names.add(alias.asname)
                else:
                    self.alembic_names.add("alembic")
        self.generic_visit(node)

    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        module = node.module or ""
        if node.level > 0:
            self._add(
                node,
                "FORBIDDEN_IMPORT",
                "relative imports are not permitted in a migration (fail closed).",
            )
            return
        if any(alias.name == "*" for alias in node.names):
            self._add(
                node,
                "FORBIDDEN_IMPORT",
                f"`from {module} import *` is not permitted: a star import defeats symbol "
                "tracking and hides what a migration can call (fail closed).",
            )
            return
        if module not in ALLOWED_MODULES:
            self._add(
                node,
                "FORBIDDEN_IMPORT",
                f"import from {module!r} is not permitted in a migration (fail closed).",
            )
            return

        for alias in node.names:
            local = alias.asname or alias.name

            if alias.name in DENIED_IMPORT_SYMBOLS:
                self._add(
                    node,
                    "FORBIDDEN_IMPORT",
                    f"importing {alias.name!r} is refused: engine/connection factories are a "
                    "bind-escape around the typed operations (fail closed).",
                )
                continue

            if module == "alembic":
                if alias.name == "op":
                    self.op_names.add(local)
                else:
                    self._add(
                        node,
                        "FORBIDDEN_IMPORT",
                        f"`from alembic import {alias.name}` is not permitted; a migration "
                        "uses only `op` (fail closed).",
                    )
                continue

            if module == "alembic.op":
                # e.g. `from alembic.op import drop_table as dt` -> dt maps to drop_table.
                self.op_bound_methods[local] = alias.name
                continue

            if module.startswith("sqlalchemy"):
                if alias.name in ("dialects", "postgresql", "types", "sql"):
                    self.module_names.add(local)
                else:
                    # a type imported directly, possibly aliased
                    self.type_names[local] = alias.name
                continue

        self.generic_visit(node)

    def visit_Assign(self, node: ast.Assign) -> None:
        resolved = self._resolve_type(node.value)
        for target in node.targets:
            if not isinstance(target, ast.Name):
                continue
            # Rebinding an already-trusted alias (op, sa, ao, an imported op-method, ...)
            # subverts the checker's assumptions. Refuse it (fail closed).
            if self._is_trusted_name(target.id):
                self._add(
                    node,
                    "TRUSTED_REBIND",
                    f"rebinding the trusted alias {target.id!r} is not permitted: it would "
                    "let a migration point a checked name at arbitrary code (fail closed).",
                )
                continue
            if resolved is not None:
                # e.g. MoneyType = sa.Float
                self.type_names[target.id] = resolved
            elif isinstance(node.value, ast.Name) and node.value.id in self.op_names:
                # e.g. o = op  -> alias of the Alembic op object
                self.op_names.add(target.id)
        self.generic_visit(node)

    # -- type resolution -----------------------------------------------------

    def _resolve_type(self, node: ast.expr | None) -> str | None:
        """Resolve an expression to a canonical SQLAlchemy type name, or None."""
        if node is None:
            return None
        if isinstance(node, ast.Call):
            return self._resolve_type(node.func)
        if isinstance(node, ast.Name):
            return self.type_names.get(node.id)
        if isinstance(node, ast.Attribute):
            base = node.value
            if isinstance(base, ast.Name) and base.id in self.module_names:
                return node.attr
            if isinstance(base, ast.Attribute):
                # e.g. sqlalchemy.dialects.postgresql.TIMESTAMP
                return node.attr
        return None

    # -- Alembic op resolution ----------------------------------------------

    def _op_call_name(self, node: ast.Call) -> str | None:
        """Return the Alembic operation name if this call targets the op object.

        Resolves ``op.method`` (op bound name), ``ao.method`` (``import alembic.op as ao``),
        and ``alembic.op.method`` (``import alembic``) so none of these bypass the checks.
        """
        func = node.func
        if not isinstance(func, ast.Attribute):
            return None
        base = func.value
        # op.method  /  ao.method
        if isinstance(base, ast.Name) and (
            base.id in self.op_names or base.id in self.op_module_names
        ):
            return func.attr
        # alembic.op.method
        if (
            isinstance(base, ast.Attribute)
            and base.attr == "op"
            and isinstance(base.value, ast.Name)
            and base.value.id in self.alembic_names
        ):
            return func.attr
        return None

    def _batch_call(self, node: ast.Call) -> tuple[str, str | None] | None:
        """Return (op_name, table) if this call targets a batch context variable."""
        func = node.func
        if (
            isinstance(func, ast.Attribute)
            and isinstance(func.value, ast.Name)
            and func.value.id in self.batch_tables
        ):
            return func.attr, self.batch_tables[func.value.id]
        return None

    @staticmethod
    def _arg(node: ast.Call, name: str, index: int) -> ast.expr | None:
        """Fetch an argument by keyword name, falling back to position."""
        for keyword in node.keywords:
            if keyword.arg == name:
                return keyword.value
        if index < len(node.args):
            return node.args[index]
        return None

    # -- visitors ------------------------------------------------------------

    def visit_With(self, node: ast.With) -> None:
        for item in node.items:
            call = item.context_expr
            if not isinstance(call, ast.Call):
                continue
            op_name = self._op_call_name(call)
            if op_name != "batch_alter_table":
                continue

            table_node = self._arg(call, "table_name", 0)
            table = _literal_str(table_node)
            if table is None:
                self._add(
                    call,
                    "PROTECTED_AMBIGUOUS",
                    "op.batch_alter_table(...) table name is not a literal string, so it "
                    "cannot be checked against the protected-table registry; rejected "
                    "(fail closed).",
                )

            if isinstance(item.optional_vars, ast.Name):
                self.batch_tables[item.optional_vars.id] = table

        self.generic_visit(node)

    def _visit_args_only(self, node: ast.Call) -> None:
        """Recurse into a call's arguments but NOT its ``func``.

        A recognized trusted call (op.method, a dynamic builtin, ...) has already been
        judged; visiting its ``func`` would make :meth:`visit_Attribute` / :meth:`visit_Name`
        re-flag the *direct* callable as an escaping reference. Arguments are still walked so
        a nested ``eval``/``op.drop_table`` inside them is caught.
        """
        for arg in node.args:
            self.visit(arg)
        for keyword in node.keywords:
            self.visit(keyword.value)

    def visit_Call(self, node: ast.Call) -> None:
        func = node.func

        # --- dunder reflection: op.__getattribute__(...), object.__getattribute__(op, ...)
        if isinstance(func, ast.Attribute) and _is_dunder(func.attr):
            self._add(
                node,
                "DYNAMIC_EXECUTION",
                f"dunder attribute call {func.attr!r} is refused: reflection can dispatch a "
                "forbidden operation dynamically (fail closed).",
            )
            self._visit_args_only(node)
            return

        # --- dynamic / side-effect builtins invoked directly: eval(...), open(...), ...
        if isinstance(func, ast.Name):
            if func.id in DYNAMIC_BUILTINS or func.id == "__builtins__":
                self._add(
                    node,
                    "DYNAMIC_EXECUTION",
                    f"{func.id}(...) is refused in a migration: dynamic execution / reflection "
                    "cannot be checked against policy (fail closed).",
                )
                self._visit_args_only(node)
                return
            if func.id in SIDE_EFFECT_BUILTINS:
                self._add(
                    node,
                    "FORBIDDEN_BUILTIN",
                    f"{func.id}(...) is a side-effectful builtin with no place in a "
                    "deterministic migration (fail closed).",
                )
                self._visit_args_only(node)
                return
            # --- bare op-method call: drop_table("x")  (from alembic.op import drop_table)
            if func.id in self.op_bound_methods:
                self._check_op_call(node, self.op_bound_methods[func.id])
                self._visit_args_only(node)
                return

        # --- op.method / ao.method / alembic.op.method ---
        op_name = self._op_call_name(node)
        if op_name is not None:
            self._check_op_call(node, op_name)
            self._visit_args_only(node)
            return

        # --- batch_op.<operation>(...) ---
        batch = self._batch_call(node)
        if batch is not None:
            batch_op_name, table = batch
            if table is None:
                self._add(
                    node,
                    "PROTECTED_AMBIGUOUS",
                    f"batch operation {batch_op_name!r} runs on an unresolved table; "
                    "rejected (fail closed).",
                )
            elif is_protected(table) and not batch_op_name.startswith(SAFE_BATCH_PREFIXES):
                self._add(
                    node,
                    "PROTECTED_TABLE",
                    f"batch_op.{batch_op_name}(...) on protected audit/event table "
                    f"{table!r} is forbidden. Only additive batch operations "
                    "(add_*/create_*) are permitted (SIXEYES-DATA-DB-001 §11/§8).",
                )
            if batch_op_name == "alter_column":
                self._check_alter_column(node, batch=True)
            self._visit_args_only(node)
            return

        # --- bind escape: conn.execute(...), op.get_bind().execute(...), .cursor(), ... ---
        # (op.execute was already handled by _op_call_name above and returned.)
        if isinstance(func, ast.Attribute) and func.attr in BIND_ESCAPE_METHODS:
            self._add(
                node,
                "BIND_EXECUTION",
                f".{func.attr}(...) reaches the raw database connection, bypassing the typed "
                "operations and the raw-SQL policy. Data changes use op.bulk_insert / a "
                "reviewed op.execute; the bind is not accessible (fail closed).",
            )
            self._visit_args_only(node)
            return

        # --- Column(...) type policy ---
        resolved_call = self._resolve_type(func)
        if resolved_call == "Column":
            self._check_column(node)

        self.generic_visit(node)

    def visit_Attribute(self, node: ast.Attribute) -> None:
        # Any dunder attribute *access* (not just calls) is reflection — refuse it.
        if _is_dunder(node.attr):
            self._add(
                node,
                "DYNAMIC_EXECUTION",
                f"dunder attribute access {node.attr!r} is refused (reflection; fail closed).",
            )
            self.generic_visit(node)
            return
        # A tracked op referenced as `op.<x>` anywhere other than a direct call is an escape
        # (visit_Call consumes direct-call funcs, so reaching here means indirection).
        if isinstance(node.value, ast.Name) and node.value.id in self.op_names:
            if node.attr in BIND_OPS:
                self._add(
                    node,
                    "BIND_EXECUTION",
                    f"op.{node.attr} accesses the raw database connection; refused (fail closed).",
                )
            else:
                self._add(
                    node,
                    "UNKNOWN_OP_STYLE",
                    f"op.{node.attr} is referenced outside a direct call; a migration may not "
                    "capture or indirect an Alembic operation (fail closed).",
                )
        self.generic_visit(node)

    def visit_Name(self, node: ast.Name) -> None:
        if not isinstance(node.ctx, ast.Load):
            return
        if node.id in DYNAMIC_BUILTINS or node.id == "__builtins__":
            self._add(
                node,
                "DYNAMIC_EXECUTION",
                f"{node.id} is referenced: dynamic execution / reflection is refused "
                "(fail closed).",
            )
        elif node.id in SIDE_EFFECT_BUILTINS:
            self._add(
                node,
                "FORBIDDEN_BUILTIN",
                f"{node.id} is a side-effectful builtin; refused (fail closed).",
            )
        elif node.id in self.op_bound_methods or node.id in self.op_module_names:
            self._add(
                node,
                "UNKNOWN_OP_STYLE",
                f"{node.id!r} (an Alembic operation) is referenced outside a direct call; "
                "capturing or indirecting an operation is refused (fail closed).",
            )

    def _check_op_call(self, node: ast.Call, op_name: str) -> None:
        if op_name in BIND_OPS:
            self._add(
                node,
                "BIND_EXECUTION",
                f"op.{op_name}() reaches the raw database connection, an escape hatch around "
                "the typed operations and the raw-SQL policy. Data changes use "
                "op.bulk_insert / a reviewed op.execute (fail closed).",
            )
            return

        if op_name == "execute":
            self._check_execute(node)
            return

        if op_name == "batch_alter_table":
            return  # handled in visit_With

        if op_name == "alter_column":
            table = _literal_str(self._arg(node, "table_name", 0))
            if table is None:
                self._add(
                    node,
                    "PROTECTED_AMBIGUOUS",
                    "op.alter_column(...) table name is not a literal string; rejected "
                    "(fail closed).",
                )
            elif is_protected(table):
                self._add(
                    node,
                    "PROTECTED_TABLE",
                    f"op.alter_column({table!r}, ...) targets a protected audit/event table. "
                    "Forbidden in an ordinary migration (SIXEYES-DATA-DB-001 §11/§8).",
                )
            self._check_alter_column(node, batch=False)
            return

        if op_name not in KNOWN_OPS:
            self._add(
                node,
                "UNKNOWN_OP_STYLE",
                f"op.{op_name}(...) is not a recognized Alembic operation. Unknown "
                "operation styles cannot be checked against the protected-table registry; "
                "rejected (fail closed). Add it to the policy vocabulary if legitimate.",
            )
            return

        if op_name not in DESTRUCTIVE_OPS:
            return  # additive op

        param, index = DESTRUCTIVE_OPS[op_name]
        table_node = self._arg(node, param, index)
        table = _literal_str(table_node)

        if table is None:
            self._add(
                node,
                "PROTECTED_AMBIGUOUS",
                f"op.{op_name}(...) table name is not a literal string, so it cannot be "
                "checked against the protected-table registry; rejected (fail closed).",
            )
            return

        if is_protected(table):
            self._add(
                node,
                "PROTECTED_TABLE",
                f"op.{op_name}({table!r}) targets a protected audit/event table. Forbidden "
                "in an ordinary migration (SIXEYES-DATA-DB-001 §11/§8). See "
                "docs/MIGRATION_POLICY.md.",
            )

        if op_name == "rename_table":
            new_table = _literal_str(self._arg(node, "new_table_name", 1))
            if new_table is None:
                self._add(
                    node,
                    "PROTECTED_AMBIGUOUS",
                    "op.rename_table(...) new name is not a literal string; rejected "
                    "(fail closed).",
                )
            elif is_protected(new_table):
                self._add(
                    node,
                    "PROTECTED_TABLE",
                    f"op.rename_table(..., {new_table!r}) would shadow a protected "
                    "audit/event table. Forbidden (SIXEYES-DATA-DB-001 §11/§8).",
                )

    def _check_execute(self, node: ast.Call) -> None:
        if not node.args and not node.keywords:
            self._add(
                node,
                "RAW_SQL_AMBIGUOUS",
                "op.execute() called with no literal SQL; rejected (fail closed).",
            )
            return

        sql_node = self._arg(node, "sqltext", 0)
        sql = _literal_str(sql_node)
        if sql is None:
            self._add(
                node,
                "RAW_SQL_AMBIGUOUS",
                "op.execute(...) argument is not a literal string (dynamic or computed "
                "SQL). It cannot be verified against the protected-table registry; "
                "rejected (fail closed).",
            )
            return

        try:
            assert_raw_sql_allowed(sql)
        except ProceduralSqlForbidden as exc:
            self._add(node, "PROCEDURAL_SQL", str(exc))
        except RawSqlForbidden as exc:
            self._add(node, "RAW_SQL_FORBIDDEN", str(exc))
        except ProtectedTableViolation as exc:
            self._add(node, "PROTECTED_TABLE", str(exc))
        except AmbiguousDestructiveSql as exc:
            self._add(node, "RAW_SQL_AMBIGUOUS", str(exc))

    @staticmethod
    def _kw(node: ast.Call, name: str) -> ast.expr | None:
        for keyword in node.keywords:
            if keyword.arg == name:
                return keyword.value
        return None

    def _alter_type_valid(self, node: ast.expr) -> tuple[str | None, bool]:
        """Recursively validate a type expression against the exact canonical allowlist.

        Returns ``(outer_canonical_name, is_valid)``. A wrapper (ARRAY/Enum) is valid only
        if every nested type argument is itself valid; every non-type constructor argument
        must be a literal constant. A custom/unresolved/dynamic type is invalid.
        """
        resolved = self._resolve_type(node)
        if resolved is None or resolved not in ALTER_COLUMN_TYPE_ALLOWLIST:
            return resolved, False
        if isinstance(node, ast.Call):
            for arg in [*node.args, *(k.value for k in node.keywords)]:
                if _is_literal_scalar(arg):
                    continue  # a literal scalar constructor argument (18, 8, -1, True, "s")
                _, ok = self._alter_type_valid(arg)  # otherwise it must be a nested type
                if not ok:
                    return resolved, False
        return resolved, True

    def _valid_money_numeric(self, type_node: ast.expr) -> bool:
        """True if ``type_node`` is Numeric/DECIMAL with valid explicit precision/scale."""
        if not isinstance(type_node, ast.Call):
            return False  # a bare Numeric name has no precision -> not fixed precision
        for keyword in type_node.keywords:
            if (
                keyword.arg == "asdecimal"
                and isinstance(keyword.value, ast.Constant)
                and keyword.value.value is False
            ):
                return False
        precision = _literal_int(self._arg(type_node, "precision", 0))
        scale = _literal_int(self._arg(type_node, "scale", 1))
        if precision is None or scale is None:
            return False
        return precision > 0 and 0 <= scale <= precision

    def _check_type_against_policy(
        self, node: ast.Call, name: str | None, type_node: ast.expr
    ) -> None:
        """Validate a column type: exact canonical allowlist, then money/UTC policy."""
        outer, valid = self._alter_type_valid(type_node)
        if not valid:
            self._add(
                node,
                "UNRESOLVED_TYPE",
                "the column type is not an exact reviewed canonical type (or a nested type "
                "argument / precision / scale is non-literal or dynamic). Custom, unresolved "
                "and dynamically-built types cannot be verified and can execute I/O "
                "functions; rejected (fail closed). Declare a reviewed type, e.g. "
                "sa.Numeric(18, 8) or sa.DateTime(timezone=True).",
            )
            return

        monetary = name is not None and _is_monetary(name)
        temporal = name is not None and _is_temporal(name)

        if monetary:
            if outer in FORBIDDEN_MONEY_TYPES:
                self._add(
                    node,
                    "MONEY_FLOAT",
                    f"monetary column {name!r} uses floating-point type {outer!r}. Persisted "
                    "money must use fixed-precision sa.Numeric(precision, scale) "
                    "(SIXEYES-DATA-DB-001 §7).",
                )
            elif outer not in ALLOWED_MONEY_TYPES:
                self._add(
                    node,
                    "MONEY_TYPE",
                    f"monetary column {name!r} uses non-numeric type {outer!r}. Persisted "
                    "money must use fixed-precision sa.Numeric(precision, scale) "
                    "(SIXEYES-DATA-DB-001 §7).",
                )
            elif not self._valid_money_numeric(type_node):
                self._add(
                    node,
                    "MONEY_TYPE",
                    f"monetary column {name!r} must declare explicit fixed precision: "
                    "sa.Numeric(precision, scale) with literal integers, precision > 0, "
                    "0 <= scale <= precision, asdecimal not False (SIXEYES-DATA-DB-001 §7).",
                )

        if temporal and outer not in ALLOWED_TEMPORAL_TYPES:
            self._add(
                node,
                "TEMPORAL_TYPE",
                f"temporal column {name!r} uses non-temporal type {outer!r}. Timestamps must "
                "be timezone-aware sa.DateTime(timezone=True) (SIXEYES-DATA-DB-001 §6).",
            )

        if outer in ALLOWED_TEMPORAL_TYPES:
            self._check_timezone_aware(node, type_node, name or "<column>", outer)

    def _check_alter_column(self, node: ast.Call, *, batch: bool) -> None:
        reviewed = BATCH_ALTER_COLUMN_KEYWORDS if batch else OP_ALTER_COLUMN_KEYWORDS
        col_idx, sd_idx, nc_idx, type_idx = _BATCH_ALTER_INDICES if batch else _OP_ALTER_INDICES

        # (2) starred / **kwargs / unknown keywords hide the real arguments -> fail closed.
        ambiguous = False
        if any(isinstance(a, ast.Starred) for a in node.args):
            self._add(
                node,
                "ALTER_AMBIGUOUS",
                "alter_column(*args) hides its arguments and cannot be verified; rejected "
                "(fail closed).",
            )
            ambiguous = True
        for keyword in node.keywords:
            if keyword.arg is None:
                self._add(
                    node,
                    "ALTER_AMBIGUOUS",
                    "alter_column(**kwargs) hides its arguments; rejected (fail closed).",
                )
                ambiguous = True
            elif keyword.arg == "postgresql_using":
                self._add(
                    node,
                    "RAW_SQL_FORBIDDEN",
                    "alter_column postgresql_using is a raw SQL USING fragment; refused in an "
                    "ordinary migration (fail closed).",
                )
            elif keyword.arg not in reviewed:
                self._add(
                    node,
                    "ALTER_AMBIGUOUS",
                    f"alter_column keyword {keyword.arg!r} is not reviewed and may hide "
                    "dialect SQL; rejected (fail closed).",
                )
                ambiguous = True
        if ambiguous:
            return

        # (3) sentinels: type_/new_column_name None -> absent; server_default False -> unchanged.
        type_node = self._arg(node, "type_", type_idx)
        if isinstance(type_node, ast.Constant) and type_node.value is None:
            type_node = None
        new_node = self._arg(node, "new_column_name", nc_idx)
        if isinstance(new_node, ast.Constant) and new_node.value is None:
            new_node = None
        sd_node = self._arg(node, "server_default", sd_idx)
        if isinstance(sd_node, ast.Constant) and sd_node.value is False:
            sd_node = None

        if sd_node is not None and not _safe_server_default(sd_node):
            self._add(
                node,
                "RAW_SQL_FORBIDDEN",
                "alter_column server_default must be a safe scalar literal (a number, "
                "true/false/null, or simple quoted text). sa.text(...), SQL expressions, "
                "function-looking strings and dynamic values are refused (fail closed).",
            )

        renaming = new_node is not None
        new_col = _literal_str(new_node) if renaming else None
        if renaming and new_col is None:
            self._add(
                node,
                "ALTER_AMBIGUOUS",
                "alter_column new_column_name is not a literal string; rejected (fail closed).",
            )
            return
        effective = new_col if renaming else _literal_str(self._arg(node, "column_name", col_idx))

        if type_node is not None:
            if effective is None:
                self._add(
                    node,
                    "ALTER_AMBIGUOUS",
                    "alter_column changes a column type but the effective column name is not "
                    "a literal, so the money/UTC policy cannot be applied; rejected "
                    "(fail closed).",
                )
                return
            self._check_type_against_policy(node, effective, type_node)
        elif (
            renaming
            and effective is not None
            and (_is_monetary(effective) or _is_temporal(effective))
        ):
            self._add(
                node,
                "ALTER_AMBIGUOUS",
                f"renaming a column to the monetary/temporal name {effective!r} without "
                "declaring type_: the persisted type cannot be verified (fail closed).",
            )

    def _check_column(self, node: ast.Call) -> None:
        name = _literal_str(self._arg(node, "name", 0))  # may be None (non-literal)

        sd_node = self._kw(node, "server_default")
        if sd_node is not None and not _safe_server_default(sd_node):
            self._add(
                node,
                "RAW_SQL_FORBIDDEN",
                "Column server_default must be a safe scalar literal (a number, "
                "true/false/null, or simple quoted text). sa.text(...), SQL expressions, "
                "function-looking strings and dynamic values are refused (fail closed).",
            )

        type_node = node.args[1] if len(node.args) > 1 else self._kw(node, "type_")

        if type_node is None:
            return
        if isinstance(type_node, ast.Constant) and type_node.value is None:
            return

        self._check_type_against_policy(node, name, type_node)

    def _check_timezone_aware(
        self, node: ast.Call, type_node: ast.expr, column: str, type_name: str
    ) -> None:
        if not isinstance(type_node, ast.Call):
            self._add(
                node,
                "NAIVE_TIMESTAMP",
                f"column {column!r} uses {type_name} without arguments, so it is naive. "
                "All database timestamps are timezone-aware UTC: use "
                "timezone=True (SIXEYES-DATA-DB-001 §6).",
            )
            return

        for keyword in type_node.keywords:
            if keyword.arg == "timezone":
                value = keyword.value
                if isinstance(value, ast.Constant) and value.value is True:
                    return
                self._add(
                    node,
                    "NAIVE_TIMESTAMP",
                    f"column {column!r} declares {type_name}(timezone=...) that is not "
                    "True. All database timestamps are timezone-aware UTC "
                    "(SIXEYES-DATA-DB-001 §6).",
                )
                return

        self._add(
            node,
            "NAIVE_TIMESTAMP",
            f"column {column!r} uses {type_name}() with no timezone=True, so it is naive. "
            "All database timestamps are timezone-aware UTC (SIXEYES-DATA-DB-001 §6).",
        )


def check_source(source: str, path: str = "<string>") -> list[PolicyViolation]:
    """Return every policy violation in a migration's source text."""
    try:
        tree = ast.parse(source, filename=path)
    except SyntaxError as exc:
        return [
            PolicyViolation(
                path=path,
                line=exc.lineno or 0,
                rule="UNPARSABLE",
                message=f"migration could not be parsed: {exc.msg}; rejected (fail closed).",
            )
        ]

    checker = _MigrationChecker(path)
    checker.visit(tree)
    return checker.violations


def check_file(path: Path) -> list[PolicyViolation]:
    """Return every policy violation in the migration file at ``path``."""
    return check_source(path.read_text(encoding="utf-8"), str(path))


def check_directory(versions_dir: Path) -> list[PolicyViolation]:
    """Return every policy violation across all migrations in ``versions_dir``."""
    violations: list[PolicyViolation] = []
    for path in sorted(versions_dir.glob("*.py")):
        violations.extend(check_file(path))
    return violations
