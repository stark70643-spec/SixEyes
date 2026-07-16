"""Unit tests for tools/secret_scan.py (Phase 0.5, task 0.5.4).

The scanner is a repository-level stdlib tool outside the ``app`` package, so it
is loaded by file path. Every synthetic credential below is assembled at runtime
from fragments; no contiguous credential-shaped literal exists in this file, so
the scanner (which scans this tracked test itself) cannot match its own fixtures.
All scans run against isolated temporary trees; the canonical tree is never
mutated. One subprocess test runs the real script against the real repository
from a non-repository working directory.
"""

from __future__ import annotations

import hashlib
import importlib.util
import os
import subprocess
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest

pytestmark = pytest.mark.unit

REPO_ROOT = Path(__file__).resolve().parents[4]
SCRIPT = REPO_ROOT / "tools" / "secret_scan.py"


def _load() -> ModuleType:
    spec = importlib.util.spec_from_file_location("p4_secret_scan", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    # Register before exec so dataclasses resolve the module during creation.
    sys.modules["p4_secret_scan"] = module
    spec.loader.exec_module(module)
    return module


_SS = _load()


def _akia_token() -> str:
    return "AK" + "IA" + "C" * 16


def _cred_url() -> str:
    return "postgres:" + "//alice:hun" + "ter2pw@db.example:5432/app"


def _key_block() -> str:
    return "-----BEGIN RSA PRIV" + "ATE KEY-----"


def _pw_assignment() -> str:
    return "pass" + "word = " + '"hunter2secret99"'


def _sha(token: str) -> str:
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def _scan(root: Path, paths: list[str], allow: tuple[Any, ...] = ()) -> Any:
    return _SS.scan_files(root, paths, allow)


def test_clean_tree_passes(tmp_path: Path) -> None:
    (tmp_path / "README.md").write_text("nothing sensitive here\n", encoding="utf-8")
    result = _scan(tmp_path, ["README.md"])
    assert result.ok
    assert result.scanned == 1
    assert result.allowlisted == 0


def test_private_key_block_fails(tmp_path: Path) -> None:
    (tmp_path / "keys.md").write_text(_key_block() + "\n", encoding="utf-8")
    result = _scan(tmp_path, ["keys.md"])
    assert not result.ok
    assert any("R1" in e and "keys.md" in e for e in result.errors)


def test_credential_url_fails_and_is_redacted(tmp_path: Path) -> None:
    token = _cred_url()
    (tmp_path / "cfg.md").write_text(f"db is {token}\n", encoding="utf-8")
    result = _scan(tmp_path, ["cfg.md"])
    assert not result.ok
    joined = "\n".join(result.errors)
    assert "R2" in joined and "cfg.md" in joined
    assert "sha256=" in joined
    # The matched value and its password must never be echoed.
    assert token not in joined
    assert "hun" + "ter2pw" not in joined


def test_token_prefix_fails(tmp_path: Path) -> None:
    (tmp_path / "notes.txt").write_text(f"deploy key {_akia_token()}\n", encoding="utf-8")
    result = _scan(tmp_path, ["notes.txt"])
    assert not result.ok
    assert any("R3" in e and "notes.txt" in e for e in result.errors)


def test_password_assignment_fails(tmp_path: Path) -> None:
    (tmp_path / "settings.toml").write_text(_pw_assignment() + "\n", encoding="utf-8")
    result = _scan(tmp_path, ["settings.toml"])
    assert not result.ok
    assert any("R4" in e and "settings.toml" in e for e in result.errors)


def test_masked_and_indirect_values_pass(tmp_path: Path) -> None:
    lines = [
        "postgres:" + "//sixeyes:***@localhost:5432/db",
        "postgres:" + "//u:${PGPASS}@h:5432/db",
        "postgres:" + "//u:<placeholder>@h:5432/db",
        "PASS" + "WORD: ${POSTGRES_PASSWORD}",
        "secret_" + 'key = "env:VAULT_NAME"',
    ]
    (tmp_path / "cfg.yml").write_text("\n".join(lines) + "\n", encoding="utf-8")
    result = _scan(tmp_path, ["cfg.yml"])
    assert result.ok, result.errors


def test_env_file_flagged_by_name_and_never_read(tmp_path: Path) -> None:
    marker = "NEVERREAD" + "THISVALUE"
    (tmp_path / ".env").write_text(f"API_KEY={marker}\n", encoding="utf-8")
    (tmp_path / "ok.md").write_text("clean\n", encoding="utf-8")
    result = _scan(tmp_path, [".env", "ok.md"])
    assert not result.ok
    joined = "\n".join(result.errors)
    assert any("R5" in e and ".env" in e for e in result.errors)
    # Content is judged by NAME only; the file body must never be opened.
    assert marker not in joined


def test_env_example_never_opened(tmp_path: Path) -> None:
    # Invalid UTF-8: if the scanner opened it, it would fail as undecodable.
    (tmp_path / ".env.example").write_bytes(b"\xff\xfe\x00broken")
    (tmp_path / "ok.md").write_text("clean\n", encoding="utf-8")
    result = _scan(tmp_path, [".env.example", "ok.md"])
    assert result.ok, result.errors


def test_allowlist_exact_match_suppresses(tmp_path: Path) -> None:
    token = _akia_token()
    (tmp_path / "a.md").write_text(f"{token}\n", encoding="utf-8")
    entry = _SS.AllowEntry("a.md", "R3", _sha(token), "synthetic fixture")
    result = _scan(tmp_path, ["a.md"], (entry,))
    assert result.ok, result.errors
    assert result.allowlisted == 1


def test_allowlist_wrong_path_fails_both_ways(tmp_path: Path) -> None:
    token = _akia_token()
    (tmp_path / "a.md").write_text(f"{token}\n", encoding="utf-8")
    entry = _SS.AllowEntry("b.md", "R3", _sha(token), "wrong path")
    result = _scan(tmp_path, ["a.md"], (entry,))
    assert not result.ok
    joined = "\n".join(result.errors)
    assert "a.md" in joined  # the finding is NOT suppressed
    assert "stale allowlist entry" in joined  # and the entry itself fails


def test_stale_allowlist_entry_fails_closed(tmp_path: Path) -> None:
    (tmp_path / "clean.md").write_text("nothing\n", encoding="utf-8")
    entry = _SS.AllowEntry("clean.md", "R3", "0" * 64, "obsolete")
    result = _scan(tmp_path, ["clean.md"], (entry,))
    assert not result.ok
    assert any("stale allowlist entry" in e for e in result.errors)


def test_duplicate_occurrences_need_matching_entry_count(tmp_path: Path) -> None:
    token = _akia_token()
    (tmp_path / "a.md").write_text(f"{token}\n{token}\n", encoding="utf-8")
    one = _SS.AllowEntry("a.md", "R3", _sha(token), "only one entry")
    result = _scan(tmp_path, ["a.md"], (one,))
    assert not result.ok
    assert any("allowlist mismatch" in e for e in result.errors)
    result = _scan(tmp_path, ["a.md"], (one, one))
    assert result.ok, result.errors
    assert result.allowlisted == 2


def test_undecodable_file_fails_closed(tmp_path: Path) -> None:
    (tmp_path / "bad.md").write_bytes(b"\xff\xfe\x00broken")
    result = _scan(tmp_path, ["bad.md"])
    assert not result.ok
    assert any("undecodable" in e and "bad.md" in e for e in result.errors)


def test_missing_file_fails_closed(tmp_path: Path) -> None:
    result = _scan(tmp_path, ["ghost.md"])
    assert not result.ok
    assert any("unreadable" in e and "ghost.md" in e for e in result.errors)


def test_symlink_rejected_not_followed(tmp_path: Path) -> None:
    (tmp_path / "real.md").write_text("clean\n", encoding="utf-8")
    os.symlink(tmp_path / "real.md", tmp_path / "link.md")
    result = _scan(tmp_path, ["link.md", "real.md"])
    assert not result.ok
    assert any("non-regular or symlinked" in e and "link.md" in e for e in result.errors)


def test_path_outside_root_fails_closed(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    root.mkdir()
    (tmp_path / "evil.md").write_text("outside\n", encoding="utf-8")
    result = _scan(root, ["../evil.md"])
    assert not result.ok
    assert any("outside the repository root" in e for e in result.errors)


def test_unclassified_file_fails_closed(tmp_path: Path) -> None:
    (tmp_path / "data.bin").write_bytes(b"\x00\x01")
    result = _scan(tmp_path, ["data.bin"])
    assert not result.ok
    assert any("unclassified" in e and "data.bin" in e for e in result.errors)


def test_nonempty_placeholder_fails_closed(tmp_path: Path) -> None:
    (tmp_path / ".gitkeep").write_bytes(b"x")
    (tmp_path / "ok.md").write_text("clean\n", encoding="utf-8")
    result = _scan(tmp_path, [".gitkeep", "ok.md"])
    assert not result.ok
    assert any("placeholder" in e and ".gitkeep" in e for e in result.errors)


def test_vacuous_scan_fails_closed(tmp_path: Path) -> None:
    result = _scan(tmp_path, [])
    assert not result.ok
    assert any("vacuous scan" in e for e in result.errors)


def test_discovery_fails_closed_outside_git(tmp_path: Path) -> None:
    with pytest.raises(_SS.ScanError):
        _SS.discover_tracked_files(tmp_path)


def test_errors_are_sorted_deterministically(tmp_path: Path) -> None:
    token = _akia_token()
    (tmp_path / "z.md").write_text(f"{token}\n", encoding="utf-8")
    (tmp_path / "a.md").write_text(f"{token}\n", encoding="utf-8")
    result = _scan(tmp_path, ["z.md", "a.md"])
    assert not result.ok
    assert list(result.errors) == sorted(result.errors)


def test_real_script_passes_on_repository(tmp_path: Path) -> None:
    proc = subprocess.run(
        [sys.executable, str(SCRIPT)],
        cwd=tmp_path,  # deliberately NOT the repository: no CWD dependence
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "SECRET SCAN: PASS" in proc.stdout
