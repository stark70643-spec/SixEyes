"""Shared fixtures for the SixEyes backend test suite.

**Deliberately minimal.** A fixture lives here only when at least two test modules
genuinely consume it (Phase 0.4 C-8 rule). An empty or speculative conftest is
scaffolding pretending to be structure, and a prospective fixture nobody uses is dead
code that looks load-bearing.

**No autouse fixtures, and none that mutate the environment.**
`app/tests/integration/test_migrations_postgres.py` owns its own autouse `SIXEYES_*`
environment scrub and is verified against live PostgreSQL (Phase 0.3 Rev4 F7). A root
autouse fixture would silently apply to it and could invalidate that evidence, so the
root conftest stays inert: it hands out values, it never changes global state.
"""

from __future__ import annotations

from pathlib import Path

import pytest


@pytest.fixture(scope="session")
def backend_root() -> Path:
    """Absolute path to `backend/` — the root of the Python project under test.

    Consumed by `architecture/test_layer_boundaries.py` (which reads the import-linter
    contracts out of `pyproject.toml`) and `architecture/test_test_taxonomy.py` (which
    walks the test tree). It replaces per-file `Path(__file__).resolve().parents[N]`
    arithmetic, where the correct `N` differs by directory depth and silently rots the
    moment a file moves.
    """
    return Path(__file__).resolve().parents[2]
