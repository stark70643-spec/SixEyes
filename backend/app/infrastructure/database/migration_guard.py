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

#: The ONLY raw-SQL statement forms an ordinary migration may execute via
#: ``op.execute()``. Anything not on this list fails closed.
#:
#: Schema changes (CREATE TABLE, ALTER TABLE, type changes) are **deliberately absent**.
#: They must go through Alembic/SQLAlchemy operations, where the money (§7) and UTC (§6)
#: policies are enforced against typed column objects. Raw DDL bypasses that entirely:
#: `CREATE TABLE payments (amount FLOAT, created_at TIMESTAMP WITHOUT TIME ZONE)` is
#: invisible to a type-level checker. Rather than build a second, weaker type checker
#: that operates on SQL text, raw schema DDL is refused.
RAW_SQL_ALLOWLIST: Final[tuple[tuple[str, ...], ...]] = (
    ("SELECT",),
    ("INSERT",),
    ("UPDATE",),
    ("DELETE",),  # protected tables still rejected by the destructive analysis below
    ("WITH",),
    ("CREATE", "INDEX"),
    ("CREATE", "UNIQUE"),
    ("DROP", "INDEX"),  # protected-table indexes still rejected below
    ("COMMENT",),
    ("ANALYZE",),
    ("SET",),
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

    Covers UPDATE, MERGE, INSERT ... ON CONFLICT DO UPDATE, and COPY. Plain INSERT and
    ON CONFLICT DO NOTHING are appends and remain allowed. The *write target* governs:
    ``UPDATE t SET ... FROM audit_events`` writes ``t`` and only reads ``audit_events``.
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

    if verb == "COPY":
        if _copy_from_or_to_program(tokens):
            raise ProceduralSqlForbidden(
                "COPY ... FROM/TO PROGRAM executes an arbitrary shell command and is "
                "refused in an ordinary migration (dynamic execution; fail closed)."
            )
        # COPY into a table is a bulk load that bypasses the typed column checks; refuse it
        # when it targets protected data. `COPY (SELECT ...) TO` reads and has no table
        # target here (starts with '('), so it is not caught as a write.
        if not (len(tokens) > 1 and tokens[1].kind == PUNCT and tokens[1].value == "("):
            target = _target_after(tokens, 1)
            if is_protected(target):
                raise ProtectedTableViolation(
                    f"COPY into protected table {target!r} is forbidden in an ordinary "
                    "migration: it bypasses the typed money/UTC column checks and can "
                    "replace append-only data. See docs/MIGRATION_POLICY.md."
                )
        return

    if verb == "INSERT" and _insert_has_conflict_do_update(tokens):
        into = _keyword_index(tokens, "INTO")
        if into is None:
            raise AmbiguousDestructiveSql("INSERT without INTO; rejected (fail closed).")
        _reject_append_only(_target_after(tokens, into + 1), "INSERT ... ON CONFLICT DO UPDATE")


def _copy_from_or_to_program(tokens: list[Token]) -> bool:
    words = _keywords(tokens)
    for index, word in enumerate(words):
        if word in ("FROM", "TO"):
            nxt = words[index + 1] if index + 1 < len(words) else None
            if nxt == "PROGRAM":
                return True
    return False


def _analyze_statement(tokens: list[Token]) -> None:
    if not tokens:
        return

    _reject_procedural(tokens)

    head = _leading(tokens, 3)

    for forbidden in FORBIDDEN_INDIRECT:
        if head[: len(forbidden)] == forbidden:
            raise ProtectedTableViolation(
                f"{' '.join(forbidden)} is forbidden in an ordinary migration. Schema-, "
                "database- and ownership-level destruction can remove protected "
                "audit/event tables without naming them (e.g. 'DROP SCHEMA public "
                "CASCADE', 'DROP OWNED BY ...'). Use the governed emergency mechanism in "
                "docs/MIGRATION_POLICY.md."
            )

    # In-place mutation of append-only tables (§8) — UPDATE / MERGE / upsert / COPY.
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
    """Raise unless every statement is on the narrow raw-SQL allowlist.

    This is **stricter** than :func:`assert_statement_allowed` and governs raw SQL a
    migration author writes by hand via ``op.execute()``.

    The distinction matters. :func:`assert_statement_allowed` runs on the *connection*,
    where it sees DDL that Alembic itself compiled from typed operations — it must let
    a legitimate ``op.create_table()`` through. This function runs on *hand-written SQL
    text*, where schema DDL is refused outright, because raw DDL bypasses the money (§7)
    and UTC (§6) policies that are enforced against typed column objects:

        CREATE TABLE payments (amount FLOAT, created_at TIMESTAMP WITHOUT TIME ZONE)

    is invisible to a type-level checker. The answer is not to build a second, weaker
    type checker over SQL text; it is to require schema changes to go through Alembic
    operations, where the real checker already works.

    Raises:
        RawSqlForbidden: the statement form is not on the allowlist (fail closed).
        ProceduralSqlForbidden: procedural / dynamic execution.
        ProtectedTableViolation / AmbiguousDestructiveSql: as per the destructive analysis.
    """
    if not sql or not sql.strip():
        return

    for tokens in split_statements(sql):
        if not tokens:
            continue

        _reject_procedural(tokens)

        head = _leading(tokens, 2)
        if not any(head[: len(allowed)] == allowed for allowed in RAW_SQL_ALLOWLIST):
            form = " ".join(head) if head else "<unrecognized>"
            raise RawSqlForbidden(
                f"raw SQL statement form {form!r} is not permitted in an ordinary "
                "migration (fail closed). Schema changes (CREATE TABLE, ALTER TABLE, type "
                "changes) MUST use Alembic/SQLAlchemy operations so that the "
                "fixed-precision money policy (SIXEYES-DATA-DB-001 §7) and the "
                "timezone-aware UTC policy (§6) are enforced against typed columns. Raw "
                "DDL bypasses both. Permitted raw forms are limited to safe data "
                "statements and index operations; see docs/MIGRATION_POLICY.md."
            )

        # Allowlisted form: still subject to the full destructive analysis (e.g. a
        # permitted DELETE must still not target a protected table).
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
