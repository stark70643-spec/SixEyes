"""Fail-closed plaintext-secret scanner over tracked repository files (task 0.5.4).

Scans every classified tracked text file (enumerated with ``git ls-files``) for
obvious plaintext credentials: private-key blocks, credential-bearing URLs,
well-known token prefixes, literal password/secret assignments, and committed
environment files. Exit status 0 means every file was classified and scanned and
no unexplained match remains. Anything else - a match, an unreadable, symlinked,
non-regular, undecodable, or unclassified file, a path escaping the repository
root, a discovery failure, a vacuous scan, or a stale/mismatched allowlist
entry - exits nonzero. The scanner never opens ``.env*`` content (including
``.env.example``); such names are judged by name alone under rule R5.

Known non-secret fixtures (unit-test URLs that exist to prove the config layer
REJECTS inline credentials, and the documented disposable CI PostgreSQL
literals) are represented in ``ALLOWLIST`` as SHA-256 digests of the matched
text - never the text itself - together with the exact path and rule. Every
entry must match exactly its declared number of occurrences; stale, missing,
or multiply matched entries fail closed. Diagnostics identify file, line, and
rule, and redact the matched value.
"""

from __future__ import annotations

import hashlib
import os
import re
import stat
import subprocess
from collections import Counter
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

#: Repository root, derived from this file's location - no CWD dependence.
REPO_ROOT = Path(__file__).resolve().parent.parent

#: Tracked file types the scanner reads as UTF-8 text. `.lock` is deliberately
#: included: backend/uv.lock is tracked UTF-8 text and can contain URLs.
#:
#: The frontend (Phase 0.5) source suffixes below are UTF-8 text and are scanned
#: by the SAME secret rules as every other text file - never skipped or allowlisted.
#: `.ts`, `.tsx`, `.js`, `.html` are required by the approved skeleton. The
#: JS-family variants `.jsx`, `.mjs`, `.cjs` are included on the same principle by
#: which `.yml` and `.yaml` both appear here: a text language's spelling variants
#: are treated uniformly, so a future `.mjs`/`.jsx`/`.cjs` source cannot silently
#: fail closed. `.css` is deliberately NOT added: it is a distinct language (not a
#: variant of an included family) and is absent from the approved skeleton.
_TEXT_SUFFIXES = frozenset(
    {
        ".py",
        ".md",
        ".json",
        ".txt",
        ".csv",
        ".yml",
        ".yaml",
        ".toml",
        ".sh",
        ".ini",
        ".cfg",
        ".rst",
        ".mako",
        ".lock",
        # frontend (Phase 0.5) UTF-8 text sources
        ".ts",
        ".tsx",
        ".js",
        ".jsx",
        ".mjs",
        ".cjs",
        ".html",
    }
)
#: Dotfiles and suffixless names that are text but carry no usable Path suffix.
_TEXT_BASENAMES = frozenset({"Makefile", ".gitignore", ".editorconfig", ".gitattributes"})
#: Confirmed binary artifacts, never opened (the legacy source archive).
_BINARY_SUFFIXES = frozenset({".zip"})
#: Empty placeholder files, never opened; a NON-empty placeholder fails closed.
_PLACEHOLDER_BASENAMES = frozenset({".gitkeep"})


class ScanError(Exception):
    """Raised when tracked-file discovery cannot produce a trustworthy list."""


def _skip_masked_or_indirect_url(match: re.Match[str]) -> bool:
    """A URL password that is a pure mask (***), a shell/compose indirection
    (contains ``$``), or a template placeholder (``<...>``) cannot leak a value."""
    pw = match.group("pw")
    return set(pw) == {"*"} or "$" in pw or (pw.startswith("<") and pw.endswith(">"))


@dataclass(frozen=True)
class Rule:
    rule_id: str
    name: str
    pattern: re.Pattern[str]
    skip: Callable[[re.Match[str]], bool] | None = None


RULES: tuple[Rule, ...] = (
    Rule(
        "R1",
        "private key block",
        re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----"),
    ),
    Rule(
        "R2",
        "credential-bearing URL",
        re.compile(r"[A-Za-z][A-Za-z0-9+.-]*://[^\s:/@\"']+:(?P<pw>[^\s@\"']+)@[^\s\"']+"),
        _skip_masked_or_indirect_url,
    ),
    Rule(
        "R3",
        "well-known token prefix",
        re.compile(
            r"AKIA[0-9A-Z]{16}"
            r"|gh[opsur]_[A-Za-z0-9]{20,}"
            r"|sk-[A-Za-z0-9_\-]{24,}"
            r"|xox[baprs]-[A-Za-z0-9\-]{10,}"
            r"|glpat-[A-Za-z0-9_\-]{20,}"
            r"|AIza[0-9A-Za-z_\-]{35}"
        ),
    ),
    Rule(
        "R4",
        "literal password/secret assignment",
        # No leading \b: POSTGRES_PASSWORD etc. must match. The value charset
        # excludes $, :, {, so sanctioned indirections (${VAR}, env:NAME, %(v)s)
        # structurally cannot match.
        re.compile(
            r"(?i)(?:password|passwd|secret_key|api_key|apikey|auth_token|access_token)"
            r"\b\s*[:=]\s*[\"']?(?P<val>[A-Za-z0-9_!.\-]{6,})"
        ),
    ),
)


@dataclass(frozen=True)
class AllowEntry:
    """One narrowly justified non-secret match: exact path, exact rule, SHA-256
    of the matched text (never the text itself), and a short justification."""

    path: str
    rule_id: str
    sha256: str
    reason: str


#: Every entry below was derived from a full scan and individually reviewed.
#: An entry suppresses ONLY its exact (path, rule, digest) and must match
#: exactly as many times as it is listed, or the scan fails closed. Digests are
#: SHA-256 of the matched text; the text itself never appears in this file.
ALLOWLIST: tuple[AllowEntry, ...] = (
    AllowEntry(
        ".github/workflows/ci.yml",
        "R2",
        "8bc29520987173efd474cb420aab86ed6708262a8a5edcf169ccd6d9292ce912",
        "documented disposable NON-SECRET CI PostgreSQL admin DSN (service container"
        " lives only for the job; commented as such in the workflow)",
    ),
    AllowEntry(
        ".github/workflows/ci.yml",
        "R4",
        "2f24f229993786b6baf5d4e9d0052d4babf1faf4c559e24eb946a5be8e3991d0",
        "documented disposable NON-SECRET CI PostgreSQL service password",
    ),
    AllowEntry(
        "backend/app/tests/integration/test_migrations_postgres.py",
        "R2",
        "ff6340d54936447df8a82ebc8a0977a90374b84bad4c77a2e18609368ed1fba4",
        "single-letter placeholder DSN fixture for the throwaway-name safety guard",
    ),
    AllowEntry(
        "backend/app/tests/integration/test_migrations_postgres.py",
        "R2",
        "ff6340d54936447df8a82ebc8a0977a90374b84bad4c77a2e18609368ed1fba4",
        "second occurrence of the same placeholder DSN fixture (two guard tests)",
    ),
    AllowEntry(
        "backend/app/tests/integration/test_migrations_postgres.py",
        "R2",
        "2637daa2cb920f9197ec95fca5fc9864ff93ed97bba2ae710a8edb3c8d16096d",
        "placeholder DSN fixture, name-collision variant of the throwaway guard",
    ),
    AllowEntry(
        "backend/app/tests/unit/test_config.py",
        "R2",
        "f20c36d3ada7689a3938e42282a08a99886481737f6ad87586ad71eb03b5fbfd",
        "fixture proving the config layer REJECTS inline credentials in references",
    ),
    AllowEntry(
        "backend/app/tests/unit/test_config.py",
        "R2",
        "69837a42567c7ba72b4af162d275b130d198b77e3de0b5a5e238bfaf739ff8cd",
        "fixture proving the config layer REJECTS inline-credential references",
    ),
    AllowEntry(
        "backend/app/tests/unit/test_config.py",
        "R3",
        "1a5d44a2dca19669d72edf4c4f1c27c4c1ca4b4408fbb17f6ce4ad452d78ddb3",
        "AWS documentation's canonical fake access-key, used as a rejection fixture",
    ),
    AllowEntry(
        "backend/app/tests/unit/test_migration_config.py",
        "R2",
        "26a71a819588e3129c7ef95d191ad40c24a363e18200426a9d8a8f76090a3156",
        "fixture proving migration config REJECTS inline credentials",
    ),
    AllowEntry(
        "backend/app/tests/unit/test_references.py",
        "R2",
        "69837a42567c7ba72b4af162d275b130d198b77e3de0b5a5e238bfaf739ff8cd",
        "fixture proving reference validation REJECTS credential URLs",
    ),
    AllowEntry(
        "backend/app/tests/unit/test_references.py",
        "R3",
        "1a5d44a2dca19669d72edf4c4f1c27c4c1ca4b4408fbb17f6ce4ad452d78ddb3",
        "AWS documentation's canonical fake access-key, used as a rejection fixture",
    ),
    AllowEntry(
        "backend/app/tests/unit/test_references.py",
        "R3",
        "0efa3045ea031d80082c1aa01828d3eb1bc97e98e0230673143ad7b7c61e5167",
        "fake vendor-token fixture proving bare credential values are rejected",
    ),
    AllowEntry(
        "backend/app/tests/unit/test_references.py",
        "R3",
        "0394eebc9eb2cec1d3f5c3391cb910d6475958f54955e8ea46d51f264933505e",
        "fake vendor-token fixture proving error messages never leak the value",
    ),
)


@dataclass(frozen=True)
class ScanResult:
    errors: tuple[str, ...]
    scanned: int
    allowlisted: int

    @property
    def ok(self) -> bool:
        return not self.errors


def _redact(token: str) -> str:
    """First six characters only; the value itself is never echoed."""
    return f"{token[:6]}***({len(token)} chars)"


def classify(rel_path: str) -> str:
    """Classify a tracked path: env | placeholder | binary | text | unclassified.

    Classification is exhaustive by construction: any tracked file that fits no
    known category is reported as unclassified and the scan fails closed rather
    than silently skipping it.
    """
    name = PurePosixPath(rel_path).name
    if name.startswith(".env"):
        return "env"
    if name in _PLACEHOLDER_BASENAMES:
        return "placeholder"
    suffix = PurePosixPath(rel_path).suffix
    if suffix in _BINARY_SUFFIXES:
        return "binary"
    if suffix in _TEXT_SUFFIXES or name in _TEXT_BASENAMES:
        return "text"
    return "unclassified"


def discover_tracked_files(repo_root: Path) -> list[str]:
    """Enumerate tracked files with git; fail closed on any discovery problem."""
    try:
        proc = subprocess.run(
            ["git", "-C", str(repo_root), "ls-files", "-z"],
            capture_output=True,
            check=False,
        )
    except OSError as exc:
        raise ScanError(f"cannot run git ls-files: {exc}") from exc
    if proc.returncode != 0:
        raise ScanError(f"git ls-files failed with exit status {proc.returncode}")
    chunks = [chunk for chunk in proc.stdout.split(b"\x00") if chunk]
    try:
        return sorted(chunk.decode("utf-8") for chunk in chunks)
    except UnicodeDecodeError as exc:
        raise ScanError("a tracked path is not valid UTF-8; refusing to scan") from exc


def scan_files(
    repo_root: Path,
    rel_paths: Sequence[str],
    allowlist: Sequence[AllowEntry],
) -> ScanResult:
    """Scan the given repository-relative tracked paths; deterministic and fail-closed."""
    errors: list[str] = []
    findings: Counter[tuple[str, str, str]] = Counter()
    finding_msgs: dict[tuple[str, str, str], list[str]] = {}
    scanned = 0
    root_resolved = repo_root.resolve()

    for rel in sorted(rel_paths):
        kind = classify(rel)
        if kind == "env":
            # Judged by NAME only; .env* content is never opened (rule R5).
            if PurePosixPath(rel).name != ".env.example":
                errors.append(
                    f"rule R5 (committed environment file): {rel} must not be tracked"
                    " (only .env.example may be; content never read)"
                )
            continue
        pure = PurePosixPath(rel)
        if pure.is_absolute() or ".." in pure.parts:
            errors.append(f"tracked path {rel} resolves outside the repository root")
            continue
        full = repo_root / rel
        try:
            st = os.lstat(full)
        except OSError as exc:
            errors.append(f"unreadable tracked file {rel}: {exc.strerror or exc}")
            continue
        if stat.S_ISLNK(st.st_mode) or not stat.S_ISREG(st.st_mode):
            errors.append(f"non-regular or symlinked tracked file {rel}: refusing to follow")
            continue
        if not full.resolve().is_relative_to(root_resolved):
            errors.append(f"tracked path {rel} resolves outside the repository root")
            continue
        if kind == "placeholder":
            if st.st_size != 0:
                errors.append(f"placeholder file {rel} is not empty; reclassify it before scanning")
            continue
        if kind == "binary":
            continue
        if kind == "unclassified":
            errors.append(
                f"unclassified tracked file {rel}: unknown file type; classify it explicitly"
            )
            continue
        try:
            data = full.read_bytes()
        except OSError as exc:
            errors.append(f"unreadable tracked file {rel}: {exc.strerror or exc}")
            continue
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"undecodable tracked file {rel}: {exc.reason} at byte {exc.start}")
            continue
        scanned += 1
        for lineno, line in enumerate(text.splitlines(), start=1):
            for rule in RULES:
                for match in rule.pattern.finditer(line):
                    if rule.skip is not None and rule.skip(match):
                        continue
                    token = match.group(0)
                    digest = hashlib.sha256(token.encode("utf-8")).hexdigest()
                    key = (rel, rule.rule_id, digest)
                    findings[key] += 1
                    finding_msgs.setdefault(key, []).append(
                        f"rule {rule.rule_id} ({rule.name}) matched at {rel}:{lineno}:"
                        f" {_redact(token)} sha256={digest}"
                    )

    allowed: Counter[tuple[str, str, str]] = Counter(
        (entry.path, entry.rule_id, entry.sha256) for entry in allowlist
    )
    allowlisted = 0
    for key, count in sorted(findings.items()):
        expected = allowed.get(key, 0)
        if expected == count:
            allowlisted += count
        elif expected == 0:
            errors.extend(finding_msgs[key])
        else:
            errors.append(
                f"allowlist mismatch for {key[0]} rule {key[1]} sha256={key[2]}:"
                f" {expected} entr{'y' if expected == 1 else 'ies'} but {count}"
                f" match{'' if count == 1 else 'es'}; fail closed"
            )
    for key in sorted(allowed):
        if key not in findings:
            errors.append(
                f"stale allowlist entry for {key[0]} rule {key[1]} sha256={key[2]}:"
                " it no longer matches; remove it"
            )
    if scanned == 0:
        errors.append("vacuous scan: no tracked text files were scanned")
    return ScanResult(tuple(sorted(errors)), scanned, allowlisted)


def main() -> int:
    try:
        files = discover_tracked_files(REPO_ROOT)
    except ScanError as exc:
        print(f"SECRET SCAN: FAIL - {exc}")
        print("No bypass.")
        return 1
    result = scan_files(REPO_ROOT, files, ALLOWLIST)
    if result.ok:
        print(
            f"SECRET SCAN: PASS - {result.scanned} tracked text file(s) scanned,"
            f" {result.allowlisted} allowlisted match(es)."
        )
        return 0
    print(f"SECRET SCAN: FAIL - {len(result.errors)} problem(s):")
    for error in result.errors:
        print(f"  - {error}")
    print("No bypass.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
