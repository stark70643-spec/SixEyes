"""Stage 17 final release audit helper tests."""

from app.services.final_release_audit import (
    AuditFinding,
    Severity,
    decide_release,
    freeze_ready,
    implementation_complete,
)


def test_blocker_prevents_release() -> None:
    decision = decide_release([
        AuditFinding(
            finding_id="F-1",
            category="TEST",
            severity=Severity.BLOCKER,
            resolved=False,
            evidence="failure",
        )
    ])
    assert decision.status == "NOT_READY"


def test_warning_allows_release_candidate_with_warnings() -> None:
    decision = decide_release([
        AuditFinding(
            finding_id="F-1",
            category="TEST",
            severity=Severity.WARNING,
            resolved=False,
            evidence="warning",
        )
    ])
    assert decision.status == "RELEASE_CANDIDATE_WITH_WARNINGS"


def test_clean_release_candidate() -> None:
    decision = decide_release([])
    assert decision.status == "RELEASE_CANDIDATE"


def test_freeze_requires_no_candidates() -> None:
    assert freeze_ready(candidate_count=0, unresolved_blockers=0)
    assert not freeze_ready(candidate_count=1, unresolved_blockers=0)


def test_architecture_is_not_implementation() -> None:
    assert not implementation_complete(
        documented_components=100,
        production_components=10,
    )
