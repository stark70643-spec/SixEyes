"""Unit tests for the architecture document-ID validator (``tools/docs_validation.py``).

Covers success; unresolved reference; malformed declaration; conflicting duplicate
declaration; missing reference root; missing authority root; unreadable/undecodable
source; the ``**Certificate ID:**`` form; the ``<ID>`` template placeholder; a bare
(un-backtick-quoted) declaration; dynamic authority-root discovery; and invocation of
the real script from a non-repository working directory.

The validator is loaded from its file path with ``importlib`` (it lives in ``tools/``,
which is deliberately not an importable package). Behaviour is exercised against isolated
temporary trees; the live frozen authority and production tree are never mutated.

Synthetic identifiers are assembled at runtime by :func:`sid`, so no contiguous fake
``SIXEYES-...`` literal ever appears in this file, which itself sits in a scanned
reference root and would otherwise pollute the live validator's reference set.
"""

from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest

pytestmark = pytest.mark.unit

REPO_ROOT = Path(__file__).resolve().parents[4]
SCRIPT = REPO_ROOT / "tools" / "docs_validation.py"

# Assembled so the literal below is "SIXEYES-" immediately followed by a quote, which the
# reference-token regex cannot match (it needs an alphanumeric after the hyphen).
_PREFIX = "SIXEYES-"


def sid(suffix: str) -> str:
    """Return a synthetic, well-formed architecture ID (never a real one)."""
    return _PREFIX + suffix


def _load() -> ModuleType:
    name = "docs_validation_under_test"
    spec = importlib.util.spec_from_file_location(name, SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    # Register before exec so @dataclass with `from __future__ import annotations` can
    # resolve the module via sys.modules[cls.__module__] during class processing.
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


dv = _load()


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _doc_decl(identifier: str, *, quoted: bool = True) -> str:
    value = f"`{identifier}`" if quoted else identifier
    return f"# Heading\n\n**Document ID:** {value}\n"


def _cert_decl(identifier: str) -> str:
    return f"# Certificate\n\n**Certificate ID:** `{identifier}`\n"


def _cite(identifier: str) -> str:
    return f"This module conforms to {identifier} for its behaviour.\n"


def _tree(tmp_path: Path, *, ref: str, frozen: str) -> Path:
    """Build a minimal repo: ``src/`` (reference root) and ``frozen/`` (authority root)."""
    _write(tmp_path / "src" / "module.md", ref)
    _write(tmp_path / "frozen" / "doc.md", frozen)
    return tmp_path


def _run(tmp_path: Path) -> Any:
    return dv.validate(tmp_path, ("src",), [tmp_path / "frozen"], ())


# --- success ---------------------------------------------------------------------------


def test_success_all_references_resolve(tmp_path: Path) -> None:
    identifier = sid("ALPHA-001")
    _tree(tmp_path, ref=_cite(identifier), frozen=_doc_decl(identifier))
    result = _run(tmp_path)
    assert result.ok
    assert result.errors == ()
    assert identifier in result.referenced
    assert identifier in result.declared


def test_section_suffix_reference_resolves_to_base_id(tmp_path: Path) -> None:
    identifier = sid("ALPHA-001")
    _tree(tmp_path, ref=f"See {identifier} §5 for the rule.\n", frozen=_doc_decl(identifier))
    result = _run(tmp_path)
    assert result.ok
    assert identifier in result.referenced


# --- fail closed -----------------------------------------------------------------------


def test_unresolved_reference_fails(tmp_path: Path) -> None:
    _tree(tmp_path, ref=_cite(sid("GHOST-999")), frozen=_doc_decl(sid("ALPHA-001")))
    result = _run(tmp_path)
    assert not result.ok
    assert any("unresolved architecture ID" in e and sid("GHOST-999") in e for e in result.errors)


def test_malformed_declaration_fails(tmp_path: Path) -> None:
    frozen = "# Heading\n\n**Document ID:** not-a-valid-id\n"
    _tree(tmp_path, ref=_cite(sid("ALPHA-001")), frozen=frozen)
    result = _run(tmp_path)
    assert not result.ok
    assert any("malformed authority declaration" in e for e in result.errors)


def test_conflicting_duplicate_declaration_fails(tmp_path: Path) -> None:
    identifier = sid("ALPHA-001")
    _write(tmp_path / "src" / "module.md", _cite(identifier))
    _write(tmp_path / "frozen" / "a.md", _doc_decl(identifier))
    _write(tmp_path / "frozen" / "b.md", _doc_decl(identifier))
    result = dv.validate(tmp_path, ("src",), [tmp_path / "frozen"], ())
    assert not result.ok
    assert any("conflicting duplicate authority declaration" in e for e in result.errors)


def test_missing_reference_root_fails(tmp_path: Path) -> None:
    _write(tmp_path / "frozen" / "doc.md", _doc_decl(sid("ALPHA-001")))
    result = dv.validate(tmp_path, ("does_not_exist",), [tmp_path / "frozen"], ())
    assert not result.ok
    assert any("reference root missing" in e for e in result.errors)


def test_missing_authority_root_fails(tmp_path: Path) -> None:
    _write(tmp_path / "src" / "module.md", _cite(sid("ALPHA-001")))
    result = dv.validate(tmp_path, ("src",), [tmp_path / "frozen_absent"], ())
    assert not result.ok
    assert any("authority root missing" in e for e in result.errors)


def test_unreadable_source_fails(tmp_path: Path) -> None:
    identifier = sid("ALPHA-001")
    _write(tmp_path / "src" / "module.md", _cite(identifier))
    (tmp_path / "src" / "binary.md").write_bytes(b"\xff\xfe\x00 not valid utf-8 \xff")
    _write(tmp_path / "frozen" / "doc.md", _doc_decl(identifier))
    result = dv.validate(tmp_path, ("src",), [tmp_path / "frozen"], ())
    assert not result.ok
    assert any("unreadable source file" in e for e in result.errors)


def test_vacuous_scan_fails(tmp_path: Path) -> None:
    _write(tmp_path / "src" / "empty.md", "# nothing to cite here\n")
    _write(tmp_path / "frozen" / "empty.md", "# no declarations here\n")
    result = _run(tmp_path)
    assert not result.ok
    assert any("vacuous scan" in e for e in result.errors)


# --- accepted-syntax variants ----------------------------------------------------------


def test_certificate_id_form_resolves(tmp_path: Path) -> None:
    identifier = sid("V3-FROZEN-RC1")
    _tree(tmp_path, ref=_cite(identifier), frozen=_cert_decl(identifier))
    result = _run(tmp_path)
    assert result.ok
    assert identifier in result.declared


def test_bare_unquoted_declaration_resolves(tmp_path: Path) -> None:
    identifier = sid("MAI-001")
    _tree(tmp_path, ref=_cite(identifier), frozen=_doc_decl(identifier, quoted=False))
    result = _run(tmp_path)
    assert result.ok
    assert identifier in result.declared


def test_template_placeholder_is_ignored_not_malformed(tmp_path: Path) -> None:
    identifier = sid("ALPHA-001")
    frozen = _doc_decl(identifier) + "\n**Document ID:** `<ID>`\n"
    _tree(tmp_path, ref=_cite(identifier), frozen=frozen)
    result = _run(tmp_path)
    assert result.ok
    assert "<ID>" not in result.declared
    assert not any("malformed" in e for e in result.errors)


# --- dynamic discovery -----------------------------------------------------------------


def test_discover_authority_roots_matches_numbered_dirs_only(tmp_path: Path) -> None:
    (tmp_path / "00_MASTER").mkdir()
    (tmp_path / "22_CLAUDE_HANDOFF").mkdir()
    (tmp_path / "docs").mkdir()
    (tmp_path / "backend").mkdir()
    (tmp_path / "notes.md").write_text("x", encoding="utf-8")
    roots = dv.discover_authority_roots(tmp_path)
    names = sorted(p.name for p in roots)
    assert names == ["00_MASTER", "22_CLAUDE_HANDOFF"]


# --- real script, non-repository working directory -------------------------------------


def test_real_script_passes_from_non_repo_cwd(tmp_path: Path) -> None:
    result = subprocess.run(
        [sys.executable, str(SCRIPT)],
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "DOCS VALIDATION: PASS" in result.stdout
