"""CLI: validate that every architecture document ID cited by SixEyes source exists
in the frozen architecture authority set.

Authority: ``SIXEYES-ARCH-REPO-001`` §9 - runtime source may reference architecture
document IDs but must not embed large copied architecture prose. The mapping lives in
``docs/ARCHITECTURE_LINKS.md``, which states that this tool validates that a document ID
referenced by source exists in the frozen architecture.

This is a static, fail-closed gate. It discovers, from the deliverable reference roots,
every ``SIXEYES-*`` identifier that source cites, and, from the frozen-authority roots,
every identifier those documents declare. Every referenced identifier must resolve to a
declaration; any unresolved reference, malformed declaration, conflicting duplicate
declaration, missing/unreadable scan root, unreadable/undecodable source file, or a
vacuous scan (no references or no declarations discovered) fails the gate.

Two authority declaration forms are accepted, and the identifier may be bare or
backtick-quoted::

    **Document ID:** `SIXEYES-ARCH-REPO-001`     (standard, backtick-quoted)
    **Document ID:** SIXEYES-MAI-001             (standard, bare - also valid)
    **Certificate ID:** `SIXEYES-V3-FREEZE-RC1`  (the freeze certificate)

A declaration whose value is an angle-bracket placeholder (e.g. ``<ID>`` in the document
template) is a TEMPLATE, not a real declaration, and is ignored. Any other value after a
declaration label is malformed and fails the gate.

Referenced identifiers are matched as bare tokens, so a trailing section suffix such as
``SIXEYES-ARCH-REPO-001 §5`` resolves against the base ``SIXEYES-ARCH-REPO-001``.

Run from the backend project (mirrors ``migration_check``)::

    cd backend && uv run python ../tools/docs_validation.py

Or via the Makefile: ``make docs-validate``.

Exit codes: 0 = every reference resolves and every declaration is well-formed;
1 = at least one problem (fail closed).
"""

from __future__ import annotations

import os
import re
from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

# --- Accepted syntax (documented constants) -------------------------------------------
# A cited identifier: "SIXEYES-" followed by hyphen-separated upper-case/digit segments.
# _ID_TOKEN.finditer stops at the first character outside the class, so a trailing section
# marker written after an identifier (e.g. "<id> §5") is excluded and the reference
# resolves against the base identifier. This comment carries no literal example identifier
# on purpose: this file lives in a scanned reference root, and any real-looking token here
# would itself become a reference the validator must resolve.
_ID_TOKEN = re.compile(r"SIXEYES-[A-Z0-9]+(?:-[A-Z0-9]+)*")
# The same shape anchored, for validating a declaration's value in full.
_STRICT_ID = re.compile(r"\ASIXEYES-[A-Z0-9]+(?:-[A-Z0-9]+)*\Z")
# A declaration label: bold "**Document ID:**" or "**Certificate ID:**".
_DECL_LABEL = re.compile(r"\A\*\*(?:Document|Certificate) ID:\*\*")
# A template placeholder value, e.g. "<ID>" in the document template (not a real id).
_TEMPLATE_VALUE = re.compile(r"\A<[^>]+>\Z")

# Only these suffixes are opened; everything else (binaries, .pyc, zips, coverage data,
# images) is excluded by omission. .env* files are never opened.
_TEXT_SUFFIXES = frozenset(
    {".py", ".md", ".txt", ".json", ".toml", ".yaml", ".yml", ".cfg", ".ini", ".rst"}
)
# Directory names pruned everywhere: VCS, virtualenvs, caches, editor/build dirs.
_PRUNE_DIRS = frozenset(
    {
        ".git",
        ".venv",
        "venv",
        "node_modules",
        "__pycache__",
        ".pytest_cache",
        ".mypy_cache",
        ".ruff_cache",
        ".idea",
        ".vscode",
        "dist",
        "build",
        ".eggs",
    }
)

# Deliverable roots (relative to repo root) whose source may CITE architecture IDs.
REFERENCE_ROOTS: tuple[str, ...] = (
    "docs",
    "backend/app",
    "backend/migrations",
    "schemas",
    "tools",
)
# Subpaths pruned from reference scanning: evidence artifacts (including the untracked
# local run log) are records, not deliverable source that cites architecture.
REFERENCE_PRUNE_SUBPATHS: tuple[str, ...] = ("docs/verification/evidence",)
# Authority roots are DISCOVERED dynamically: every top-level "NN_*" directory.
_AUTHORITY_DIR = re.compile(r"\A[0-9]{2}_")


@dataclass(frozen=True)
class ValidationResult:
    """Outcome of a validation run. ``errors`` is empty iff the gate passes."""

    errors: tuple[str, ...]
    referenced: tuple[str, ...]
    declared: tuple[str, ...]

    @property
    def ok(self) -> bool:
        return not self.errors


class _ReadFailure:
    """Sentinel for a source file that could not be read or decoded (fail closed)."""

    def __init__(self, message: str) -> None:
        self.message = message


def discover_authority_roots(repo_root: Path) -> list[Path]:
    """Return, sorted, every top-level ``NN_*`` directory (the frozen-authority roots)."""
    if not repo_root.is_dir():
        return []
    return [
        child
        for child in sorted(repo_root.iterdir())
        if child.is_dir() and _AUTHORITY_DIR.match(child.name)
    ]


def _walk_text_files(base: Path, pruned_dirs: frozenset[Path]) -> list[Path]:
    """Yield, in deterministic order, the text files under ``base`` worth scanning.

    Prunes cache/VCS/virtualenv directories by name and any directory whose resolved
    path is in ``pruned_dirs``; opens only allow-listed text suffixes; never ``.env*``.
    """
    results: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(base):
        here = Path(dirpath)
        dirnames[:] = sorted(
            d for d in dirnames if d not in _PRUNE_DIRS and (here / d).resolve() not in pruned_dirs
        )
        for name in sorted(filenames):
            if name.startswith(".env"):
                continue
            path = here / name
            if path.suffix in _TEXT_SUFFIXES:
                results.append(path)
    return results


def _safe_read(path: Path) -> str | _ReadFailure:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return _ReadFailure(f"unreadable source file {path}: {exc}")


def _declaration_value(line: str) -> str:
    """Extract the identifier value from a declaration line (after the bold label).

    Strips surrounding backticks and whitespace, so both a backtick-quoted value and a
    bare (un-quoted) value reduce to the same identifier string.
    """
    match = _DECL_LABEL.match(line)
    assert match is not None  # caller checks _DECL_LABEL first
    return line[match.end() :].strip().strip("`").strip()


def validate(
    repo_root: Path,
    reference_roots: tuple[str, ...],
    authority_roots: list[Path],
    reference_prune_subpaths: tuple[str, ...] = (),
) -> ValidationResult:
    """Reconcile referenced identifiers against authority declarations (fail closed)."""
    errors: list[str] = []

    ref_dirs: list[Path] = []
    for rel in reference_roots:
        candidate = repo_root / rel
        if candidate.is_dir():
            ref_dirs.append(candidate)
        else:
            errors.append(f"reference root missing or not a directory: {rel}")

    auth_dirs: list[Path] = []
    for candidate in authority_roots:
        if candidate.is_dir():
            auth_dirs.append(candidate)
        else:
            errors.append(f"authority root missing or not a directory: {candidate}")

    pruned = frozenset((repo_root / sub).resolve() for sub in reference_prune_subpaths)

    # Referenced identifiers: id -> first file that cites it (for a helpful message).
    referenced: dict[str, Path] = {}
    for base in ref_dirs:
        for path in _walk_text_files(base, pruned):
            content = _safe_read(path)
            if isinstance(content, _ReadFailure):
                errors.append(content.message)
                continue
            for match in _ID_TOKEN.finditer(content):
                referenced.setdefault(match.group(0), path)

    # Authority declarations: id -> distinct files declaring it (for duplicate detection).
    declared: dict[str, set[str]] = {}
    for base in auth_dirs:
        for path in _walk_text_files(base, frozenset()):
            if path.suffix != ".md":
                continue
            content = _safe_read(path)
            if isinstance(content, _ReadFailure):
                errors.append(content.message)
                continue
            for lineno, line in enumerate(content.splitlines(), start=1):
                if not _DECL_LABEL.match(line):
                    continue
                value = _declaration_value(line)
                if _TEMPLATE_VALUE.match(value):
                    continue
                if not _STRICT_ID.match(value):
                    errors.append(
                        f"malformed authority declaration at {path}:{lineno}: {line.strip()!r}"
                    )
                    continue
                declared.setdefault(value, set()).add(str(path))

    for identifier, files in sorted(declared.items()):
        if len(files) > 1:
            joined = ", ".join(sorted(files))
            errors.append(f"conflicting duplicate authority declaration for {identifier}: {joined}")

    if not referenced:
        errors.append(
            "vacuous scan: no referenced SIXEYES-* identifiers discovered in reference roots"
        )
    if not declared:
        errors.append("vacuous scan: no authority declarations discovered in authority roots")

    authority_ids = set(declared)
    for identifier in sorted(referenced):
        if identifier not in authority_ids:
            errors.append(
                f"unresolved architecture ID {identifier} referenced in "
                f"{referenced[identifier]} has no authority declaration"
            )

    return ValidationResult(
        errors=tuple(sorted(errors)),
        referenced=tuple(sorted(referenced)),
        declared=tuple(sorted(declared)),
    )


def main() -> int:
    result = validate(
        REPO_ROOT,
        REFERENCE_ROOTS,
        discover_authority_roots(REPO_ROOT),
        REFERENCE_PRUNE_SUBPATHS,
    )
    if result.errors:
        print(f"DOCS VALIDATION: FAIL - {len(result.errors)} problem(s)\n")
        for error in result.errors:
            print(f"  {error}")
        print(
            "\nEvery architecture ID cited by source must resolve to a frozen "
            "**Document ID:** or **Certificate ID:** declaration. Fix the reference or "
            "the declaration. No bypass."
        )
        return 1

    print(
        f"DOCS VALIDATION: PASS - {len(result.referenced)} referenced ID(s) all resolve "
        f"against {len(result.declared)} authority declaration(s)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
