"""Alembic migration environment for SixEyes v3.

Authority: `SIXEYES-DATA-DB-001` (§11 migrations) and `SIXEYES-CONFIG-DI-001` (typed
configuration; secret references only; fail closed; no global service locator).

Enforcement checkpoints, in order:

1. **Mandatory static preflight** - :func:`run_static_preflight` runs before *both* the
   online and the offline run. `alembic upgrade head` and `alembic upgrade head --sql`
   cannot skip policy by avoiding `make migration-check`.
2. **Offline: validate, THEN emit.** SQL is generated into a *private in-memory buffer*,
   the complete buffered text is validated, and only then is it written to the real
   destination. If validation fails, **no migration SQL is emitted at all** - not even
   partially. Emitting first and inspecting afterwards is not validation.
3. **Online: connection listener.** Every statement Alembic sends to the database passes
   through :func:`guard_before_cursor_execute` before execution, covering both statements
   compiled from Alembic operations and raw ``op.execute()`` SQL.

The preflight and the listener are imported from real application modules rather than
defined here, because ``env.py`` is exec'd by Alembic and cannot be imported by a test.
Defining them here would make their wiring unverifiable.

The database URL is resolved only through the approved path (typed config -> secret
reference -> resolver). There is no inline URL, no default password, and no fallback DSN.
Configuration is loaded once, here at the migration composition root, and passed
explicitly - no global service locator.
"""

from __future__ import annotations

import io
import os
import sys
from typing import TextIO

from alembic import context
from sqlalchemy import engine_from_config, event, pool

from app.core.config import load_runtime_profile
from app.infrastructure.database.migration_guard import (
    assert_statement_allowed,
    guard_before_cursor_execute,
)
from app.infrastructure.database.migration_preflight import run_static_preflight
from app.infrastructure.database.naming import metadata
from app.infrastructure.secrets.resolver import resolve_reference

config = context.config

#: Deterministic target metadata. Empty in Milestone 0 (no domain tables); it carries the
#: naming convention that every future table inherits.
target_metadata = metadata


def resolve_database_url() -> str:
    """Resolve the database URL through typed config + secret reference. Fail closed.

    Raises whatever the config loader or the resolver raises (``ConfigError`` /
    ``SecretResolutionError``). Nothing is swallowed and nothing is defaulted.
    """
    profile = load_runtime_profile(
        env=os.environ,
        config_file=os.environ.get("SIXEYES_CONFIG_FILE"),
    )
    return resolve_reference(profile.database.url_reference, env=os.environ)


def offline_destination() -> TextIO:
    """Where validated SQL is finally written (Alembic's own buffer, else stdout)."""
    destination: TextIO | None = getattr(config, "output_buffer", None)
    if destination is None:
        return sys.stdout
    return destination


def run_migrations_offline() -> None:
    """Emit SQL without a DBAPI connection ('--sql' mode). Validate BEFORE emitting.

    Alembic writes offline SQL straight to its output the moment each statement is
    generated. If that destination is the real output, a destructive statement has already
    escaped by the time anything inspects it. So the migration is run against a **private
    StringIO**; the complete text is then validated; and only on success is it written to
    the real destination. On failure, nothing is written.
    """
    run_static_preflight()

    url = resolve_database_url()
    buffer = io.StringIO()

    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
        compare_server_default=True,
        include_schemas=True,
        output_buffer=buffer,
    )

    with context.begin_transaction():
        context.run_migrations()

    generated_sql = buffer.getvalue()

    # Validate the COMPLETE generated script. This raises before a single character
    # reaches the real destination.
    assert_statement_allowed(generated_sql)

    offline_destination().write(generated_sql)


def run_migrations_online() -> None:
    """Run migrations against a live connection, with the runtime guard installed."""
    run_static_preflight()

    url = resolve_database_url()

    section = config.get_section(config.config_ini_section) or {}
    section["sqlalchemy.url"] = url

    connectable = engine_from_config(
        section,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    # Executable enforcement of SIXEYES-DATA-DB-001 §11 - not a comment, not a
    # convention. Covers Alembic operations AND raw op.execute() SQL, because both arrive
    # here as statements on the connection.
    event.listen(connectable, "before_cursor_execute", guard_before_cursor_execute)

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
            compare_server_default=True,
            include_schemas=True,
            transaction_per_migration=True,
        )
        with context.begin_transaction():
            context.run_migrations()

    connectable.dispose()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
