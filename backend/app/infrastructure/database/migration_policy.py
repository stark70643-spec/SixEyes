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
from dataclasses import dataclass
from pathlib import Path

from app.infrastructure.database.column_policy import (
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
        "get_bind",
        "get_context",
    }
)

#: Ops handled by dedicated logic.
SPECIAL_OPS: frozenset[str] = frozenset({"execute", "batch_alter_table"})

KNOWN_OPS: frozenset[str] = frozenset(DESTRUCTIVE_OPS) | SAFE_OPS | SPECIAL_OPS

#: Batch operations permitted on a protected table (additive only).
SAFE_BATCH_PREFIXES: tuple[str, ...] = ("add_", "create_")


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
        # local name -> canonical SQLAlchemy type name (Float, DateTime, Numeric, ...)
        self.type_names: dict[str, str] = {}
        # batch context variable -> table it was opened on (None = unresolved)
        self.batch_tables: dict[str, str | None] = {}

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
            root = alias.name.split(".")[0]
            if root in ("sqlalchemy", "alembic"):
                self.module_names.add(alias.asname or root)
        self.generic_visit(node)

    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        module = node.module or ""
        for alias in node.names:
            local = alias.asname or alias.name

            if module == "alembic" and alias.name == "op":
                self.op_names.add(local)
                continue

            if module.startswith("sqlalchemy"):
                # a submodule (e.g. `from sqlalchemy.dialects import postgresql`)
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
        """Return the Alembic operation name if this call targets the op object."""
        func = node.func
        if (
            isinstance(func, ast.Attribute)
            and isinstance(func.value, ast.Name)
            and func.value.id in self.op_names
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

    def visit_Call(self, node: ast.Call) -> None:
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

        # --- op.<operation>(...) ---
        op_name = self._op_call_name(node)
        if op_name is not None:
            self._check_op_call(node, op_name)

        # --- getattr(op, "...")(...) — an unresolvable operation style ---
        if (
            isinstance(node.func, ast.Call)
            and isinstance(node.func.func, ast.Name)
            and node.func.func.id == "getattr"
            and node.func.args
        ):
            first = node.func.args[0]
            if isinstance(first, ast.Name) and first.id in self.op_names:
                self._add(
                    node,
                    "UNKNOWN_OP_STYLE",
                    "Alembic operation invoked dynamically via getattr(); it cannot be "
                    "checked against policy; rejected (fail closed).",
                )

        # --- Column(...) type policy ---
        resolved_call = self._resolve_type(node.func)
        if resolved_call == "Column":
            self._check_column(node)

        self.generic_visit(node)

    def _check_op_call(self, node: ast.Call, op_name: str) -> None:
        if op_name == "execute":
            self._check_execute(node)
            return

        if op_name == "batch_alter_table":
            return  # handled in visit_With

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

    def _check_column(self, node: ast.Call) -> None:
        name = _literal_str(self._arg(node, "name", 0))
        if name is None:
            return

        type_node: ast.expr | None = None
        if len(node.args) > 1:
            type_node = node.args[1]
        else:
            for keyword in node.keywords:
                if keyword.arg == "type_":
                    type_node = keyword.value
                    break

        if type_node is None:
            return

        resolved = self._resolve_type(type_node)
        monetary = _is_monetary(name)
        temporal = _is_temporal(name)

        # Unresolvable type on a policy-relevant column -> fail closed.
        if resolved is None:
            if monetary or temporal:
                self._add(
                    node,
                    "UNRESOLVED_TYPE",
                    f"column {name!r} is policy-relevant (monetary or temporal) but its "
                    "type could not be resolved to a canonical SQLAlchemy type. "
                    "Noncanonical or dynamically-built type declarations cannot be "
                    "verified; rejected (fail closed). Declare it canonically, e.g. "
                    "sa.Numeric(18, 8) or sa.DateTime(timezone=True).",
                )
            return

        if monetary and resolved in FORBIDDEN_MONEY_TYPES:
            self._add(
                node,
                "MONEY_FLOAT",
                f"monetary column {name!r} uses floating-point type {resolved!r} "
                "(possibly via an alias). Persisted money must use fixed-precision "
                "sa.Numeric(precision, scale) with an explicit currency "
                "(SIXEYES-DATA-DB-001 §7).",
            )

        if resolved in ALLOWED_TEMPORAL_TYPES:
            self._check_timezone_aware(node, type_node, name, resolved)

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
