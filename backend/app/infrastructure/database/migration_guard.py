"""Executable protection for audit/event tables — conservative tokenizer + allowlist.

Authority: `SIXEYES-DATA-DB-001 §11` (audit tables are never truncated by ordinary
migration scripts), `§8` (append-only history is never destroyed in place).

Why this is not a regex
-----------------------
The previous implementation matched a destructive verb with a regex, took the *first*
captured table, and set ``resolved = True``. That is unsound, and it was bypassable::

    DROP TABLE safe_table, audit_events            -- 2nd target never inspected
    TRUNCATE TABLE ONLY audit_events               -- ONLY broke the pattern
    ALTER TABLE ONLY audit_events DROP COLUMN p    -- ONLY broke the pattern
    ALTER TABLE audit_events SET SCHEMA archive    -- form not modelled at all
    ALTER TABLE audit_events ALTER COLUMN p TYPE text
    DROP SCHEMA public CASCADE                     -- takes protected tables with it
    DROP OWNED BY sixeyes CASCADE                  -- ownership-mediated destruction

This module **tokenizes** the SQL (respecting string literals, dollar quoting, quoted
identifiers and nested comments), splits it into statements, and classifies each one
against an **allowlist**:

* a statement with no destructive construct is allowed;
* a destructive statement is parsed to completion and **every** target in a
  comma-separated list is checked;
* any destructive statement whose form is not fully understood is **rejected**.

Fail-closed is the default, not the exception.

Design rules
------------
1. Every target of a comma-separated list is inspected — never only the first.
2. PostgreSQL ``ONLY`` is understood wherever it may appear.
3. Quoted and schema-qualified identifiers are normalized (``"Audit"."audit_events"``).
   Unquoted identifiers are case-folded the way PostgreSQL folds them.
4. Indirect destruction (``DROP SCHEMA`` / ``DATABASE`` / ``OWNED`` / ``ROLE``,
   ``REASSIGN OWNED``, ``ALTER SCHEMA`` / ``DATABASE``) is refused outright: an ordinary
   migration has no business performing schema-, database- or ownership-level
   destruction, and such statements can destroy protected tables without naming them.
5. On a protected table, ``ALTER TABLE`` is restricted to an **additive allowlist**
   (``ADD ...``, ``VALIDATE CONSTRAINT``). Everything else — ``RENAME``, ``DROP
   COLUMN``, ``SET SCHEMA``, ``ALTER COLUMN ... TYPE``, ``OWNER TO`` — is refused.
   Syntax that does not exist yet is refused by default rather than allowed by default.
6. Renaming or moving an *unprotected* table **into** a protected name or schema is also
   refused: it would shadow or impersonate the audit trail.
7. Multi-statement SQL is split and every statement is inspected.
8. There is **no bypass**: no flag, no environment variable, no comment directive.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Final

from app.infrastructure.database.protected_tables import (
    PROTECTED_SCHEMAS,
    is_append_only,
    is_protected,
    is_protected_schema,
)

if TYPE_CHECKING:  # pragma: no cover
    # Typing-only: keeps this module importable (and the static gate runnable) without
    # SQLAlchemy installed, while still giving the listener a fully typed signature.
    from sqlalchemy.engine import Connection, ExecutionContext
    from sqlalchemy.engine.interfaces import DBAPICursor


class ProtectedTableViolation(RuntimeError):
    """A migration attempted a destructive change to a protected audit/event table."""


class AmbiguousDestructiveSql(RuntimeError):
    """Destructive SQL could not be fully parsed or resolved (fail closed)."""


class ProceduralSqlForbidden(RuntimeError):
    """Raised for procedural / dynamic-execution SQL (DO, CALL, EXECUTE, functions...).

    Refused unconditionally, without inspecting the body: a procedural block is an opaque
    program whose target can be constructed at run time, so no static inspection of the
    SQL text can establish what it will destroy.
    """


class RawSqlForbidden(RuntimeError):
    """Raised when hand-written raw SQL is not on the narrow allowlist (fail closed)."""


class DisallowedFunctionSql(RawSqlForbidden):
    """A DML statement calls a function that is not on the reviewed positive allowlist.

    Arbitrary function execution (``dblink_exec``, ``lo_import``, ``pg_read_file``,
    ``pg_terminate_backend``, user-defined functions, ...) is refused by default. Only
    explicitly reviewed, deterministic, non-procedural functions are permitted.
    """


class DataModifyingCteForbidden(RawSqlForbidden):
    """A ``WITH`` statement contains a data-modifying CTE (INSERT/UPDATE/DELETE/MERGE).

    A data-modifying CTE can mutate a protected table from inside a query whose leading
    keyword is the innocuous ``WITH``. Refused outright (fail closed).
    """


class SqlTokenizeError(AmbiguousDestructiveSql):
    """The SQL could not be tokenized (unterminated literal, etc.) — fail closed."""


# ---------------------------------------------------------------------------
# Tokenizer
# ---------------------------------------------------------------------------

WORD: Final = "WORD"
PUNCT: Final = "PUNCT"
STRING: Final = "STRING"
NUMBER: Final = "NUMBER"

_WORD_START: Final = frozenset("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ_")
_WORD_BODY: Final = _WORD_START | frozenset("0123456789$")


@dataclass(frozen=True)
class Token:
    """A single SQL token. ``quoted`` marks a double-quoted identifier."""

    kind: str
    value: str
    quoted: bool = False

    @property
    def upper(self) -> str:
        return self.value.upper()


def tokenize(sql: str) -> list[Token]:
    """Tokenize SQL, stripping comments. Raise on malformed input (fail closed)."""
    tokens: list[Token] = []
    i = 0
    n = len(sql)

    while i < n:
        ch = sql[i]

        if ch.isspace():
            i += 1
            continue

        if sql.startswith("--", i):
            end = sql.find("\n", i)
            i = n if end == -1 else end + 1
            continue

        if sql.startswith("/*", i):
            depth = 1
            i += 2
            while i < n and depth:
                if sql.startswith("/*", i):
                    depth += 1
                    i += 2
                elif sql.startswith("*/", i):
                    depth -= 1
                    i += 2
                else:
                    i += 1
            if depth:
                raise SqlTokenizeError("unterminated block comment; rejected (fail closed)")
            continue

        if ch == "'":
            i += 1
            closed = False
            while i < n:
                if sql[i] == "'":
                    if i + 1 < n and sql[i + 1] == "'":
                        i += 2
                        continue
                    closed = True
                    break
                i += 1
            if not closed:
                raise SqlTokenizeError("unterminated string literal; rejected (fail closed)")
            i += 1
            tokens.append(Token(STRING, "'...'"))
            continue

        if ch == "$":
            end_tag = sql.find("$", i + 1)
            if end_tag != -1:
                tag = sql[i : end_tag + 1]
                close = sql.find(tag, end_tag + 1)
                if close == -1:
                    raise SqlTokenizeError(
                        "unterminated dollar-quoted string; rejected (fail closed)"
                    )
                i = close + len(tag)
                tokens.append(Token(STRING, "$$...$$"))
                continue

        if ch == '"':
            i += 1
            buf: list[str] = []
            closed = False
            while i < n:
                if sql[i] == '"':
                    if i + 1 < n and sql[i + 1] == '"':
                        buf.append('"')
                        i += 2
                        continue
                    closed = True
                    break
                buf.append(sql[i])
                i += 1
            if not closed:
                raise SqlTokenizeError("unterminated quoted identifier; rejected (fail closed)")
            i += 1
            tokens.append(Token(WORD, "".join(buf), quoted=True))
            continue

        if ch in _WORD_START:
            start = i
            while i < n and sql[i] in _WORD_BODY:
                i += 1
            tokens.append(Token(WORD, sql[start:i]))
            continue

        if ch.isdigit():
            start = i
            while i < n and (sql[i].isdigit() or sql[i] == "."):
                i += 1
            tokens.append(Token(NUMBER, sql[start:i]))
            continue

        tokens.append(Token(PUNCT, ch))
        i += 1

    return tokens


def split_statements(sql: str) -> list[list[Token]]:
    """Split tokenized SQL into statements on ``;``. Every statement is inspected."""
    statements: list[list[Token]] = []
    current: list[Token] = []

    for token in tokenize(sql):
        if token.kind == PUNCT and token.value == ";":
            if current:
                statements.append(current)
            current = []
        else:
            current.append(token)

    if current:
        statements.append(current)
    return statements


# ---------------------------------------------------------------------------
# Identifier parsing
# ---------------------------------------------------------------------------


def _is_keyword(token: Token, word: str) -> bool:
    return token.kind == WORD and not token.quoted and token.upper == word


def _parse_qualified_name(tokens: list[Token], i: int) -> tuple[str | None, int]:
    """Parse ``[schema.]name`` at ``i``. Unquoted parts are case-folded."""
    if i >= len(tokens) or tokens[i].kind != WORD:
        return None, i

    first = tokens[i]
    parts: list[str] = [first.value if first.quoted else first.value.lower()]
    i += 1

    while (
        i + 1 < len(tokens)
        and tokens[i].kind == PUNCT
        and tokens[i].value == "."
        and tokens[i + 1].kind == WORD
    ):
        nxt = tokens[i + 1]
        parts.append(nxt.value if nxt.quoted else nxt.value.lower())
        i += 2

    return ".".join(parts), i


def _parse_table_list(tokens: list[Token], i: int) -> tuple[list[str], int]:
    """Parse a comma-separated table list, honouring ``ONLY`` and trailing ``*``.

    Every element must parse. A list whose elements cannot all be resolved is rejected —
    this is what makes ``DROP TABLE safe_table, audit_events`` impossible to sneak past.
    """
    names: list[str] = []

    while True:
        if i < len(tokens) and _is_keyword(tokens[i], "ONLY"):
            i += 1

        name, i = _parse_qualified_name(tokens, i)
        if name is None:
            raise AmbiguousDestructiveSql(
                "a destructive statement has a table target that could not be parsed; "
                "rejected (fail closed)"
            )
        names.append(name)

        if i < len(tokens) and tokens[i].kind == PUNCT and tokens[i].value == "*":
            i += 1

        if i < len(tokens) and tokens[i].kind == PUNCT and tokens[i].value == ",":
            i += 1
            continue
        break

    return names, i


def _skip_optional(tokens: list[Token], i: int, *words: str) -> int:
    """Skip an optional keyword sequence such as ``IF EXISTS``."""
    j = i
    for word in words:
        if j < len(tokens) and _is_keyword(tokens[j], word):
            j += 1
        else:
            return i
    return j


# ---------------------------------------------------------------------------
# Statement classification
# ---------------------------------------------------------------------------

#: ALTER TABLE actions permitted on a PROTECTED table. Strictly additive.
PROTECTED_ALTER_ALLOWLIST: Final[frozenset[str]] = frozenset({"ADD", "VALIDATE"})

#: Operations that can destroy protected data without ever naming a table.
FORBIDDEN_INDIRECT: Final[tuple[tuple[str, ...], ...]] = (
    ("DROP", "SCHEMA"),
    ("DROP", "DATABASE"),
    ("DROP", "OWNED"),
    ("DROP", "ROLE"),
    ("DROP", "USER"),
    ("DROP", "TABLESPACE"),
    ("REASSIGN", "OWNED"),
    ("ALTER", "SCHEMA"),
    ("ALTER", "DATABASE"),
)

#: Procedural / dynamic-execution constructs. These are refused **unconditionally**,
#: without inspecting what is inside them.
#:
#: Rationale: a procedural body is an opaque program, not a statement. Its effect cannot
#: be determined by inspecting tokens — `DO $$ BEGIN EXECUTE 'TRUNCATE TABLE ' ||
#: target; END $$;` builds its victim's name at run time, and no amount of static
#: analysis of the SQL text will reveal it. The only honest positions are (a) implement
#: a full PL/pgSQL interpreter, or (b) refuse the construct. We refuse it.
#:
#: Attempting to *partially* parse PL/pgSQL would reproduce exactly the failure this
#: guard was rebuilt to eliminate: a denylist that looks like an allowlist.
PROCEDURAL_CONSTRUCTS: Final[tuple[tuple[str, ...], ...]] = (
    ("DO",),
    ("CALL",),
    ("EXECUTE",),
    ("PERFORM",),
    ("CREATE", "FUNCTION"),
    ("CREATE", "PROCEDURE"),
    ("CREATE", "TRIGGER"),
    ("CREATE", "RULE"),
    ("ALTER", "FUNCTION"),
    ("ALTER", "PROCEDURE"),
    ("ALTER", "TRIGGER"),
    ("ALTER", "RULE"),
    ("CREATE", "OR"),  # CREATE OR REPLACE {FUNCTION,PROCEDURE,RULE,TRIGGER}
)

#: Leading forms an ordinary migration may execute via **hand-written** ``op.execute()``.
#: Anything not here fails closed.
#:
#: ``SELECT``, ``WITH``, ``VALUES``, ``COPY`` and ``SET`` are **deliberately absent**
#: (Rev4 Finding 2). A standalone read/CTE/values/bulk-load can invoke arbitrary functions,
#: casts, operators, or view logic that no text inspection can bound; and an arbitrary
#: ``SET`` can change ``role``, ``search_path``, ``session_replication_role`` and other
#: security-sensitive session behavior. The only permitted reads/session changes are the
#: exact reviewed templates in ``_RAW_SQL_TEMPLATES``.
#:
#: Schema DDL (CREATE TABLE, ALTER TABLE, type changes) is also absent: it must go through
#: Alembic ops, where the money (§7) and UTC (§6) policies are enforced against typed
#: column objects. Raw DDL bypasses that entirely.
RAW_SQL_ALLOWLIST: Final[tuple[tuple[str, ...], ...]] = (
    ("INSERT",),
    ("UPDATE",),
    ("DELETE",),  # protected/append-only tables still rejected by the analysis below
    ("CREATE", "INDEX"),
    ("CREATE", "UNIQUE"),
    ("DROP", "INDEX"),  # protected-table indexes still rejected below
    ("COMMENT",),
    ("ANALYZE",),
)

#: Reads / CTEs / VALUES / SET are refused in authored SQL unless the whole statement
#: matches one of these exact reviewed templates (normalized token signature). Kept minimal
#: by design; ``SET`` has **no** approved template (arbitrary SET is security-sensitive).
_RAW_SQL_TEMPLATES: Final[frozenset[str]] = frozenset({"SELECT 1"})

#: DML leading keywords whose bodies are scanned for arbitrary execution vectors (F2). DDL
#: is deliberately excluded on the connection listener: Alembic legitimately compiles
#: ``DEFAULT now()`` and functional indexes into DDL, which the listener must let through.
DML_LEADING: Final[frozenset[str]] = frozenset(
    {"SELECT", "WITH", "INSERT", "UPDATE", "DELETE", "MERGE", "VALUES"}
)

#: The ONLY functions raw DML may call, and ONLY as ``pg_catalog.<name>`` (unquoted).
#: pg_catalog qualification defeats search_path shadowing: unqualified ``lower()`` can
#: resolve to attacker-defined ``public.lower()``, but ``pg_catalog.lower()`` cannot.
#: Deterministic and side-effect-free (§11: no now/random/gen_random_uuid), non-procedural
#: (no dblink/lo_*/pg_read_file/pg_*_backend/setval). Extend only under review (Decision 1).
FUNCTION_ALLOWLIST: Final[frozenset[str]] = frozenset(
    {
        "count",
        "sum",
        "min",
        "max",
        "avg",
        "lower",
        "upper",
        "length",
        "char_length",
        "character_length",
        "btrim",
        "ltrim",
        "rtrim",
        "replace",
        "concat",
        "concat_ws",
        "split_part",
        "left",
        "right",
        "reverse",
        "strpos",
        "abs",
        "ceil",
        "ceiling",
        "floor",
        "round",
        "mod",
        "sign",
        "trunc",
        "div",
    }
)

#: Read-only catalog-introspection functions emitted by SQLAlchemy/Alembic *reflection*
#: (e.g. ``has_table``'s ``pg_catalog.pg_table_is_visible`` at the start of every
#: ``alembic upgrade``). The online connection listener necessarily sees this framework SQL,
#: not just migration-authored SQL, so these must be permitted or NO online migration can
#: run. Every entry is a metadata accessor that returns type/definition/visibility text and
#: has no capacity to mutate data or execute arbitrary code. Destructive or side-effecting
#: catalog functions (``dblink*``, ``lo_*``, ``pg_read_file``, ``pg_*_backend``, ``setval``,
#: ...) are deliberately ABSENT and remain rejected. Verified against SQLAlchemy 2.0.51's
#: psycopg reflection; extend only under review (Decision 1).
INTROSPECTION_FUNCTION_ALLOWLIST: Final[frozenset[str]] = frozenset(
    {
        "format_type",
        "pg_get_constraintdef",
        "pg_get_expr",
        "pg_get_indexdef",
        "pg_get_serial_sequence",
        "pg_get_viewdef",
        "pg_table_is_visible",
        "pg_type_is_visible",
        "version",
    }
)

#: The set actually consulted by the function-call gate: functions a migration may call,
#: plus the read-only reflection functions the framework emits. Both require ``pg_catalog``
#: qualification (enforced BEFORE this set is consulted), so a shadowed ``public.<fn>`` can
#: never match an entry here.
_ALLOWED_PG_CATALOG_FUNCTIONS: Final[frozenset[str]] = (
    FUNCTION_ALLOWLIST | INTROSPECTION_FUNCTION_ALLOWLIST
)

#: Reviewed built-in scalar cast targets, aligned with §7 (money: no binary floating point)
#: and §6 (timestamps are timezone-aware UTC). Binary floats (real/double precision/float4/
#: float8) are ABSENT. Bare ``timestamp``/``time`` are NOT here: they are handled specially
#: and accepted ONLY as ``WITH TIME ZONE``. User-defined/unknown/naive types are refused.
ALLOWED_CAST_TYPES: Final[frozenset[str]] = frozenset(
    {
        "smallint",
        "integer",
        "int",
        "int2",
        "int4",
        "int8",
        "bigint",
        "numeric",
        "decimal",
        "boolean",
        "bool",
        "text",
        "varchar",
        "char",
        "character",
        "bpchar",
        "date",
        "timestamptz",
        "timetz",
        "interval",
        "uuid",
        "bytea",
        "json",
        "jsonb",
    }
)

#: Cast target types that CAN be spelled naive; accepted only when WITH TIME ZONE (§6).
_NAIVE_CAPABLE_TEMPORAL: Final[frozenset[str]] = frozenset({"timestamp", "time"})

#: A WORD immediately before ``(`` that is SQL grammar, not a schema-qualifiable function:
#: clause keywords, non-shadowable special-form expressions (COALESCE/NULLIF/GREATEST/
#: LEAST/EXTRACT/TRIM/SUBSTRING/POSITION/OVERLAY — these cannot be written ``schema.fn()``
#: and invoke no user code), and cast target type names. Skipped ONLY when the occurrence
#: is unqualified and unquoted; a qualified/quoted spelling is treated as a function call.
#: ``CAST`` is deliberately absent (handled by the cast type-check); ``OPERATOR`` is refused.
_NON_FUNCTION_KEYWORDS: Final[frozenset[str]] = frozenset(
    {
        "VALUES",
        "IN",
        "EXISTS",
        "ANY",
        "ALL",
        "SOME",
        "ARRAY",
        "ROW",
        "OVER",
        "PARTITION",
        "GROUPING",
        "DISTINCT",
        "WHEN",
        "AND",
        "OR",
        "NOT",
        "ON",
        "USING",
        "UNION",
        "INTERSECT",
        "EXCEPT",
        "RETURNING",
        "WHERE",
        "HAVING",
        "BY",
        "FROM",
        "SELECT",
        "WITH",
        "SET",
        "AS",
        "CASE",
        "BETWEEN",
        "SIMILAR",
        "COLLATE",
        "TABLE",
        "LATERAL",
        "ORDINALITY",
        "CONFLICT",  # INSERT ... ON CONFLICT (col) conflict-target column list
        "COALESCE",
        "NULLIF",
        "GREATEST",
        "LEAST",
        "EXTRACT",
        "TRIM",
        "SUBSTRING",
        "POSITION",
        "OVERLAY",
        "NORMALIZE",
        "NUMERIC",
        "DECIMAL",
        "VARCHAR",
        "CHARACTER",
        "CHAR",
        "BIT",
        "VARBIT",
        "TIMESTAMP",
        "TIME",
        "INTERVAL",
        "NUMBER",
        "DECFLOAT",
        "FLOAT",
    }
)


def _keywords(tokens: list[Token]) -> list[str | None]:
    return [t.upper if (t.kind == WORD and not t.quoted) else None for t in tokens]


def _leading(tokens: list[Token], count: int) -> tuple[str, ...]:
    return tuple(w for w in _keywords(tokens)[:count] if w is not None)


def _has_destructive_construct(tokens: list[Token]) -> bool:
    """True if the statement contains any destructive construct at all."""
    words = _keywords(tokens)
    for index, word in enumerate(words):
        if word is None:
            continue
        nxt = words[index + 1] if index + 1 < len(words) else None

        if word in ("DROP", "TRUNCATE", "REASSIGN", "RENAME"):
            return True
        # DELETE is destructive only as `DELETE FROM`. `ON DELETE CASCADE` is a
        # legitimate part of a foreign-key definition inside CREATE TABLE.
        if word == "DELETE" and nxt == "FROM":
            return True
        if word == "ALTER" and nxt in ("TABLE", "SCHEMA", "DATABASE"):
            return True
    return False


def _reject_protected(target: str, what: str) -> None:
    if is_protected(target):
        raise ProtectedTableViolation(
            f"{what} targets protected audit/event table {target!r}. Forbidden in an "
            "ordinary migration (SIXEYES-DATA-DB-001 §11/§8): audit and append-only "
            "event tables are never dropped, truncated, renamed away, or destructively "
            "replaced. See docs/MIGRATION_POLICY.md for the governed emergency mechanism."
        )


def _analyze_alter_table(tokens: list[Token]) -> None:
    i = _skip_optional(tokens, 2, "IF", "EXISTS")
    names, i = _parse_table_list(tokens, i)

    action: str | None = None
    for token in tokens[i:]:
        if token.kind == WORD and not token.quoted:
            action = token.upper
            break

    if action is None:
        raise AmbiguousDestructiveSql("ALTER TABLE with no parsable action; rejected (fail closed)")

    for name in names:
        if is_protected(name) and action not in PROTECTED_ALTER_ALLOWLIST:
            raise ProtectedTableViolation(
                f"ALTER TABLE {name!r} ... {action} is forbidden on a protected "
                "audit/event table. Only additive changes (ADD ..., VALIDATE CONSTRAINT) "
                "are permitted; RENAME, DROP COLUMN, SET SCHEMA, ALTER COLUMN ... TYPE "
                "and ownership changes are not (SIXEYES-DATA-DB-001 §11/§8). See "
                "docs/MIGRATION_POLICY.md."
            )

    if any(is_protected(name) for name in names):
        return

    _reject_move_into_protected(tokens, i, action)


def _reject_move_into_protected(tokens: list[Token], i: int, action: str) -> None:
    """Refuse renaming/moving an unprotected table into a protected name or schema."""
    words = _keywords(tokens)

    if action == "RENAME":
        for index in range(i, len(tokens)):
            if words[index] == "TO":
                new_name, _ = _parse_qualified_name(tokens, index + 1)
                if new_name is None:
                    raise AmbiguousDestructiveSql(
                        "ALTER TABLE ... RENAME TO has an unparsable target; rejected (fail closed)"
                    )
                if is_protected(new_name):
                    raise ProtectedTableViolation(
                        f"renaming a table to {new_name!r} would shadow a protected "
                        "audit/event table. Forbidden (SIXEYES-DATA-DB-001 §11/§8)."
                    )
                return
        return

    if action == "SET":
        for index in range(i, len(tokens) - 1):
            if words[index] == "SET" and words[index + 1] == "SCHEMA":
                schema, _ = _parse_qualified_name(tokens, index + 2)
                if schema is None:
                    raise AmbiguousDestructiveSql(
                        "ALTER TABLE ... SET SCHEMA has an unparsable target; "
                        "rejected (fail closed)"
                    )
                if is_protected_schema(schema):
                    raise ProtectedTableViolation(
                        f"moving a table into protected schema {schema!r} is forbidden "
                        f"(protected schemas: {sorted(PROTECTED_SCHEMAS)})."
                    )
                return


def _reject_procedural(tokens: list[Token]) -> None:
    """Refuse procedural / dynamic-execution constructs outright, anywhere in the tokens.

    Checked over the whole token stream, not just the leading keywords: `EXECUTE` and
    `PERFORM` appear *inside* a `DO $$ ... $$` body, and a dollar-quoted body is a single
    token to the lexer. Both the wrapper and the payload are therefore refused.
    """
    head = _leading(tokens, 2)
    for construct in PROCEDURAL_CONSTRUCTS:
        if head[: len(construct)] == construct:
            raise ProceduralSqlForbidden(
                f"{' '.join(construct)} is forbidden in an ordinary migration. Procedural "
                "and dynamic-execution constructs (DO, CALL, EXECUTE, CREATE/ALTER "
                "FUNCTION/PROCEDURE/TRIGGER/RULE) are opaque programs, not statements: "
                "their effect cannot be determined by inspecting SQL text, because they can "
                "build a target name at run time. They are refused without inspecting their "
                "body. Use Alembic operations, or the governed emergency mechanism in "
                "docs/MIGRATION_POLICY.md."
            )


def _reject_append_only(target: str, what: str) -> None:
    if is_append_only(target):
        raise ProtectedTableViolation(
            f"{what} performs in-place mutation of append-only table {target!r}. Forbidden "
            "in an ordinary migration (SIXEYES-DATA-DB-001 §8): append-only history is "
            "corrected only by new versions or compensating records, never mutated, "
            "deleted, or replaced in place. Plain INSERT (and ON CONFLICT DO NOTHING) is "
            "the supported append. See docs/MIGRATION_POLICY.md."
        )


# ---------------------------------------------------------------------------
# F2: arbitrary function / cast / operator / CTE execution vectors in DML
# ---------------------------------------------------------------------------


def _signature(tokens: list[Token]) -> str:
    """Normalized token signature for template matching: WORD upper-cased, else literal
    value. Whitespace and keyword case collapse; token structure is preserved."""
    return " ".join(t.upper if t.kind == WORD and not t.quoted else t.value for t in tokens)


def _kw_at(tokens: list[Token], k: int) -> str | None:
    if 0 <= k < len(tokens) and tokens[k].kind == WORD and not tokens[k].quoted:
        return tokens[k].upper
    return None


def _skip_paren_group(tokens: list[Token], k: int) -> int:
    """If tokens[k] opens a ``(...)`` (e.g. a type precision), return the index after its
    matching ``)``; otherwise return k unchanged."""
    if k >= len(tokens) or not (tokens[k].kind == PUNCT and tokens[k].value == "("):
        return k
    depth = 0
    for j in range(k, len(tokens)):
        if tokens[j].kind == PUNCT and tokens[j].value == "(":
            depth += 1
        elif tokens[j].kind == PUNCT and tokens[j].value == ")":
            depth -= 1
            if depth == 0:
                return j + 1
    return len(tokens)


def _collist_paren(tokens: list[Token], head: tuple[str, ...]) -> set[int]:
    """Index of the ``(`` that opens a table column list — the paren right after a table
    reference in ``INSERT INTO t (...)`` or ``CREATE [UNIQUE] INDEX ... ON t (...)``. It is
    a column list, not a function call."""
    anchor: int | None = None
    if head and head[0] == "INSERT":
        anchor = _keyword_index(tokens, "INTO")
    elif head and head[0] == "CREATE" and "INDEX" in head:
        anchor = _keyword_index(tokens, "ON")
    if anchor is None:
        return set()
    name, j = _parse_qualified_name(tokens, anchor + 1)
    if name is None:
        return set()
    if j < len(tokens) and tokens[j].kind == PUNCT and tokens[j].value == "(":
        return {j}
    return set()


def _check_cast_target(tokens: list[Token], idx: int) -> None:
    """Validate the type reference beginning at ``idx`` (right after ``AS`` or ``::``).

    Must be an unqualified, unquoted, reviewed built-in scalar type. ``timestamp``/``time``
    are accepted only ``WITH TIME ZONE`` (§6); binary floats are absent (§7); user-defined,
    quoted and unknown types are refused.
    """
    if idx >= len(tokens):
        raise DisallowedFunctionSql("cast with no target type; rejected (fail closed).")
    t = tokens[idx]
    if t.kind != WORD:
        raise DisallowedFunctionSql("cast target is not a plain type name; rejected (fail closed).")
    if t.quoted:
        raise DisallowedFunctionSql(f'quoted cast type "{t.value}" refused; fail closed.')
    nxt = tokens[idx + 1] if idx + 1 < len(tokens) else None
    if nxt is not None and nxt.kind == PUNCT and nxt.value == ".":
        raise DisallowedFunctionSql(
            f"schema-qualified cast type {t.value}.<...> refused (user-defined type); fail closed."
        )
    name = t.value.lower()
    if name in _NAIVE_CAPABLE_TEMPORAL:
        j = _skip_paren_group(tokens, idx + 1)  # optional precision, e.g. timestamp(6)
        if (
            _kw_at(tokens, j) == "WITH"
            and _kw_at(tokens, j + 1) == "TIME"
            and _kw_at(tokens, j + 2) == "ZONE"
        ):
            return
        raise DisallowedFunctionSql(
            f"naive cast to {name.upper()} refused: all database timestamps are "
            "timezone-aware UTC (SIXEYES-DATA-DB-001 §6). Use timestamptz / WITH TIME ZONE."
        )
    if name not in ALLOWED_CAST_TYPES:
        raise DisallowedFunctionSql(f"cast to unreviewed type {t.value!r} refused; fail closed.")


def _cast_as_index(tokens: list[Token], open_idx: int) -> int | None:
    """Index of the top-level ``AS`` inside a ``CAST(`` whose ``(`` is at ``open_idx``."""
    depth = 0
    for j in range(open_idx, len(tokens)):
        tok = tokens[j]
        if tok.kind == PUNCT and tok.value == "(":
            depth += 1
        elif tok.kind == PUNCT and tok.value == ")":
            depth -= 1
            if depth == 0:
                return None
        elif depth == 1 and tok.kind == WORD and not tok.quoted and tok.upper == "AS":
            return j
    return None


def _check_casts(tokens: list[Token]) -> None:
    """Type-check every ``x::T`` and ``CAST(x AS T)`` in the statement."""
    for idx in range(len(tokens)):
        t = tokens[idx]
        if (
            t.kind == PUNCT
            and t.value == ":"
            and idx + 1 < len(tokens)
            and tokens[idx + 1].kind == PUNCT
            and tokens[idx + 1].value == ":"
        ):
            _check_cast_target(tokens, idx + 2)
        if (
            t.kind == WORD
            and not t.quoted
            and t.upper == "CAST"
            and idx + 1 < len(tokens)
            and tokens[idx + 1].kind == PUNCT
            and tokens[idx + 1].value == "("
        ):
            as_idx = _cast_as_index(tokens, idx + 1)
            if as_idx is None:
                raise DisallowedFunctionSql("CAST(...) with no AS <type>; rejected (fail closed).")
            _check_cast_target(tokens, as_idx + 1)


def _reject_function_call(tokens: list[Token], idx: int, fname: Token) -> None:
    """A genuine function call must be exactly ``pg_catalog.<allowlisted>``, unquoted."""
    if fname.quoted:
        raise DisallowedFunctionSql(
            f"quoted function name {fname.value!r} refused (may name a user function); fail closed."
        )
    dot = tokens[idx - 1] if idx >= 1 else None
    schema = tokens[idx - 2] if idx >= 2 else None
    if (
        dot is None
        or dot.kind != PUNCT
        or dot.value != "."
        or schema is None
        or schema.kind != WORD
    ):
        raise DisallowedFunctionSql(
            f"unqualified function {fname.value!r} could be shadowed via search_path; write "
            "pg_catalog.<fn>; fail closed."
        )
    third = tokens[idx - 3] if idx >= 3 else None
    if third is not None and third.kind == PUNCT and third.value == ".":
        raise DisallowedFunctionSql(f"multi-part function name ...{fname.value!r}; fail closed.")
    if schema.quoted or schema.value.lower() != "pg_catalog":
        raise DisallowedFunctionSql(
            f"function {schema.value}.{fname.value} is not pg_catalog-qualified; fail closed."
        )
    if fname.value.lower() not in _ALLOWED_PG_CATALOG_FUNCTIONS:
        raise DisallowedFunctionSql(
            f"pg_catalog.{fname.value} is not on the reviewed function allowlist; fail closed."
        )


def _reject_unsafe_expressions(tokens: list[Token], head: tuple[str, ...]) -> None:
    """Reject every execution vector in an expression: casts (type-checked), CAST(),
    OPERATOR(), and any function call not written ``pg_catalog.<allowlisted>``. The whole
    token stream is scanned, so nested calls are inspected independently of their wrappers.
    """
    _check_casts(tokens)
    collist = _collist_paren(tokens, head)
    for idx in range(len(tokens) - 1):
        t, nxt = tokens[idx], tokens[idx + 1]
        if not (nxt.kind == PUNCT and nxt.value == "("):
            continue
        if t.kind != WORD:
            continue
        if (idx + 1) in collist:  # table column list, not a call
            continue
        prev = tokens[idx - 1] if idx > 0 else None
        if prev is not None and prev.kind == WORD and not prev.quoted and prev.upper == "AS":
            continue  # AS alias (column-def list)
        qualified = prev is not None and prev.kind == PUNCT and prev.value == "."
        up = t.upper if not t.quoted else None
        if up == "CAST":
            continue  # type-checked in _check_casts
        if up == "OPERATOR":
            raise DisallowedFunctionSql(
                "OPERATOR(...) invokes a possibly user-defined operator function; refused "
                "(fail closed)."
            )
        # A special-form grammar keyword is safe ONLY unqualified and unquoted; a qualified
        # (public.coalesce) or quoted ("coalesce") spelling is a real function call.
        if up is not None and up in _NON_FUNCTION_KEYWORDS and not qualified:
            continue
        _reject_function_call(tokens, idx, t)


def _reject_data_modifying_cte(tokens: list[Token], head: tuple[str, ...]) -> None:
    """Refuse ``WITH ... (INSERT/UPDATE/DELETE/MERGE ...)`` outright (fail closed)."""
    if not head or head[0] != "WITH":
        return
    for word in _keywords(tokens):
        if word in ("INSERT", "UPDATE", "DELETE", "MERGE"):
            raise DataModifyingCteForbidden(
                "a data-modifying CTE (WITH ... INSERT/UPDATE/DELETE/MERGE) is refused in an "
                "ordinary migration: it can mutate protected data from inside a query whose "
                "leading keyword is the innocuous WITH. Rejected (fail closed)."
            )


def _reject_subquery(tokens: list[Token], head: tuple[str, ...]) -> None:
    """Authored-only: a nested SELECT inside INSERT/UPDATE/DELETE can read a view whose
    logic is not in the text (fail closed on view execution)."""
    if not head or head[0] not in ("INSERT", "UPDATE", "DELETE"):
        return
    if any(w == "SELECT" for w in _keywords(tokens)):
        raise RawSqlForbidden(
            "a subquery/SELECT inside authored migration DML is refused: it can invoke view "
            "or function logic not visible in this SQL text. Rejected (fail closed)."
        )


def _reject_copy(tokens: list[Token], head: tuple[str, ...]) -> None:
    """COPY is never emitted by Alembic and is not permitted in a migration; ``COPY ...
    FROM/TO PROGRAM`` is arbitrary command execution."""
    if not head or head[0] != "COPY":
        return
    words = _keywords(tokens)
    for i, word in enumerate(words):
        if word in ("FROM", "TO") and i + 1 < len(words) and words[i + 1] == "PROGRAM":
            raise ProceduralSqlForbidden(
                "COPY ... FROM/TO PROGRAM executes an arbitrary shell command; refused "
                "(fail closed)."
            )
    raise RawSqlForbidden("COPY is not permitted in an ordinary migration; fail closed.")


def _analyze_dml_safety(tokens: list[Token], head: tuple[str, ...]) -> None:
    """F2 on the connection listener: reject data-modifying CTEs and unsafe expressions in
    DML. DDL is out of scope, so Alembic-compiled ``DEFAULT now()`` / functional indexes pass.
    """
    if not head or head[0] not in DML_LEADING:
        return
    _reject_data_modifying_cte(tokens, head)  # BEFORE expression analysis
    _reject_unsafe_expressions(tokens, head)


def _keyword_index(tokens: list[Token], word: str, start: int = 0) -> int | None:
    for index in range(start, len(tokens)):
        if _is_keyword(tokens[index], word):
            return index
    return None


def _target_after(tokens: list[Token], start: int) -> str:
    """Parse a table target at ``start``, honouring a leading ``ONLY``. Fail closed."""
    i = start
    if i < len(tokens) and _is_keyword(tokens[i], "ONLY"):
        i += 1
    name, _ = _parse_qualified_name(tokens, i)
    if name is None:
        raise AmbiguousDestructiveSql(
            "an in-place-mutation statement has a table target that could not be parsed; "
            "rejected (fail closed)."
        )
    return name


def _insert_has_conflict_do_update(tokens: list[Token]) -> bool:
    """True for ``INSERT ... ON CONFLICT ... DO UPDATE`` (an in-place upsert)."""
    words = _keywords(tokens)
    for index, word in enumerate(words):
        if word == "CONFLICT":
            do_index = _next_keyword_index(words, "DO", index + 1)
            if do_index is not None:
                after = words[do_index + 1] if do_index + 1 < len(words) else None
                return after == "UPDATE"
    return False


def _next_keyword_index(words: list[str | None], word: str, start: int) -> int | None:
    for index in range(start, len(words)):
        if words[index] == word:
            return index
    return None


def _analyze_in_place_mutation(tokens: list[Token], head: tuple[str, ...]) -> None:
    """Reject in-place mutation of an append-only table (SIXEYES-DATA-DB-001 §8).

    Covers UPDATE, MERGE, and INSERT ... ON CONFLICT DO UPDATE. Plain INSERT and
    ON CONFLICT DO NOTHING are appends and remain allowed. The *write target* governs:
    ``UPDATE t SET ... FROM audit_events`` writes ``t`` and only reads ``audit_events``.
    (COPY is handled wholesale by :func:`_reject_copy`.)
    """
    if not head:
        return
    verb = head[0]

    if verb == "UPDATE":
        _reject_append_only(_target_after(tokens, 1), "UPDATE")
        return

    if verb == "MERGE":
        into = _keyword_index(tokens, "INTO")
        if into is None:
            raise AmbiguousDestructiveSql("MERGE without INTO; rejected (fail closed).")
        # MERGE's purpose is conditional UPDATE/DELETE; refuse it on an append-only table
        # outright rather than parse its WHEN clauses (fail closed on ambiguity).
        _reject_append_only(_target_after(tokens, into + 1), "MERGE")
        return

    if verb == "INSERT" and _insert_has_conflict_do_update(tokens):
        into = _keyword_index(tokens, "INTO")
        if into is None:
            raise AmbiguousDestructiveSql("INSERT without INTO; rejected (fail closed).")
        _reject_append_only(_target_after(tokens, into + 1), "INSERT ... ON CONFLICT DO UPDATE")


def _analyze_statement(tokens: list[Token]) -> None:
    if not tokens:
        return

    _reject_procedural(tokens)

    head = _leading(tokens, 4)

    _reject_copy(tokens, head)

    for forbidden in FORBIDDEN_INDIRECT:
        if head[: len(forbidden)] == forbidden:
            raise ProtectedTableViolation(
                f"{' '.join(forbidden)} is forbidden in an ordinary migration. Schema-, "
                "database- and ownership-level destruction can remove protected "
                "audit/event tables without naming them (e.g. 'DROP SCHEMA public "
                "CASCADE', 'DROP OWNED BY ...'). Use the governed emergency mechanism in "
                "docs/MIGRATION_POLICY.md."
            )

    # F2: arbitrary function / cast / operator execution and data-modifying CTEs in DML.
    _analyze_dml_safety(tokens, head)

    # In-place mutation of append-only tables (§8) — UPDATE / MERGE / upsert.
    _analyze_in_place_mutation(tokens, head)

    if not _has_destructive_construct(tokens):
        return

    if head[:2] == ("DROP", "TABLE"):
        i = _skip_optional(tokens, 2, "IF", "EXISTS")
        for name in _parse_table_list(tokens, i)[0]:
            _reject_protected(name, "DROP TABLE")
        return

    if head[:1] == ("TRUNCATE",):
        i = _skip_optional(tokens, 1, "TABLE")
        for name in _parse_table_list(tokens, i)[0]:
            _reject_protected(name, "TRUNCATE")
        return

    if head[:2] == ("DELETE", "FROM"):
        # DELETE is in-place removal (§8 append-only concern), not destruction (§11): it
        # is rejected on the append-only tier, permitting DELETE on mutable-state tables.
        for name in _parse_table_list(tokens, 2)[0]:
            _reject_append_only(name, "DELETE FROM")
        return

    if head[:2] == ("ALTER", "TABLE"):
        _analyze_alter_table(tokens)
        return

    raise AmbiguousDestructiveSql(
        "statement contains a destructive construct in a form this guard does not fully "
        "parse; rejected (fail closed). Rewrite it canonically, or use the governed "
        "emergency mechanism in docs/MIGRATION_POLICY.md."
    )


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


def assert_statement_allowed(sql: str) -> None:
    """Raise if ``sql`` destructively targets protected audit/event data.

    Every statement in multi-statement SQL is inspected, and every target of a
    comma-separated list is inspected. Anything destructive that cannot be parsed to
    completion is rejected.

    Raises:
        ProtectedTableViolation: definitively targets protected data destructively.
        AmbiguousDestructiveSql: destructive but not fully resolvable (fail closed).
    """
    if not sql or not sql.strip():
        return

    for statement in split_statements(sql):
        _analyze_statement(statement)


def assert_raw_sql_allowed(sql: str) -> None:
    """Raise unless every statement is a narrow, reviewed form of authored raw SQL.

    This is **stricter** than :func:`assert_statement_allowed` and governs raw SQL a
    migration author writes by hand via ``op.execute()``. The distinction matters:
    :func:`assert_statement_allowed` runs on the *connection*, where it sees DDL that
    Alembic itself compiled from typed operations — it must let a legitimate
    ``op.create_table()`` through. This function runs on *hand-written SQL text*, which is
    fully reviewable and therefore held to the strictest bar.

    Refused outright (fail closed):

    * ``SELECT``/``WITH``/``VALUES`` — any standalone read/CTE can invoke arbitrary
      functions, casts, operators, or *view logic not visible in the text*. The only
      permitted read is the exact reviewed template in ``_RAW_SQL_TEMPLATES``.
    * ``COPY`` — bulk I/O; ``COPY ... FROM/TO PROGRAM`` is command execution.
    * ``SET`` — an arbitrary ``SET`` can change ``role``, ``search_path``,
      ``session_replication_role`` and other security-sensitive session behavior.
    * schema DDL (CREATE TABLE, ALTER TABLE, type changes) — must go through Alembic ops,
      where the money (§7) and UTC (§6) policies are enforced against typed columns.

    Permitted forms (``INSERT``/``UPDATE``/``DELETE``/index/comment) are further restricted
    to forbid subqueries, ``::``/``CAST`` to non-reviewed types, ``OPERATOR(...)``, and any
    function not written ``pg_catalog.<allowlisted>``.

    Raises:
        RawSqlForbidden: the statement form / an expression is not permitted (fail closed).
        ProceduralSqlForbidden: procedural / dynamic execution.
        ProtectedTableViolation / AmbiguousDestructiveSql: per the destructive analysis.
    """
    if not sql or not sql.strip():
        return

    for tokens in split_statements(sql):
        if not tokens:
            continue

        _reject_procedural(tokens)
        head = _leading(tokens, 4)
        _reject_copy(tokens, head)

        if _signature(tokens) in _RAW_SQL_TEMPLATES:
            continue

        if head[:1] and head[0] in ("SELECT", "WITH", "VALUES", "TABLE", "SET"):
            raise RawSqlForbidden(
                f"{head[0]} is not permitted in authored migration SQL (reviewed templates "
                "only): a standalone read/CTE/VALUES can invoke arbitrary functions, casts, "
                "operators, or view logic that static analysis cannot bound, and an arbitrary "
                "SET can change role/search_path/session_replication_role. Fail closed."
            )

        if not any(head[: len(allowed)] == allowed for allowed in RAW_SQL_ALLOWLIST):
            form = " ".join(head) if head else "<unrecognized>"
            raise RawSqlForbidden(
                f"raw SQL statement form {form!r} is not permitted in an ordinary migration "
                "(fail closed). Schema changes (CREATE TABLE, ALTER TABLE, type changes) MUST "
                "use Alembic/SQLAlchemy operations so that the fixed-precision money policy "
                "(SIXEYES-DATA-DB-001 §7) and the timezone-aware UTC policy (§6) are enforced "
                "against typed columns; see docs/MIGRATION_POLICY.md."
            )

        # Permitted form: refuse view-reading subqueries and every expression execution
        # vector, then run the full destructive/append-only analysis.
        _reject_subquery(tokens, head)
        _reject_unsafe_expressions(tokens, head)
        _analyze_statement(tokens)


def guard_before_cursor_execute(
    conn: Connection,
    cursor: DBAPICursor,
    statement: str,
    parameters: object,
    execution_context: ExecutionContext,
    executemany: bool,
) -> None:
    """SQLAlchemy ``before_cursor_execute`` listener enforcing the protected-table policy.

    Lives here, in the production module, rather than inside ``migrations/env.py`` so
    that its registration on Alembic's real engine can be tested (``env.py`` is exec'd by
    Alembic and is not importable).

    Every statement Alembic sends to the database passes through here — those compiled
    from Alembic operations and those from raw ``op.execute()`` alike.
    """
    del conn, cursor, parameters, execution_context, executemany
    assert_statement_allowed(statement)


def assert_operation_allowed(operation: str, table_name: str | None) -> None:
    """Raise if an Alembic operation destructively targets a protected table."""
    if table_name is None:
        raise AmbiguousDestructiveSql(
            f"{operation!r} target table could not be determined statically; "
            "rejected (fail closed)."
        )
    if is_protected(table_name):
        raise ProtectedTableViolation(
            f"op.{operation}({table_name!r}) targets a protected audit/event table and is "
            "forbidden in an ordinary migration (SIXEYES-DATA-DB-001 §11/§8). See "
            "docs/MIGRATION_POLICY.md for the governed emergency mechanism."
        )


#: Alembic operations that destroy, rename, or destructively alter table data.
DESTRUCTIVE_ALEMBIC_OPS: Final[frozenset[str]] = frozenset(
    {"drop_table", "rename_table", "drop_column", "alter_column", "drop_constraint"}
)
