"""Signal Intelligence service interfaces.

Architecture-stage code only.
"""

from __future__ import annotations

from typing import Protocol

from app.schemas.signal_pipeline_contracts import (
    SignalActivationDecision,
    SignalCandidate,
    SignalLifecycleSnapshot,
    SignalQAResult,
    TheoreticalSignalOutcome,
)


class SignalCandidateRepository(Protocol):
    async def add(self, candidate: SignalCandidate) -> None:
        ...

    async def get(self, candidate_id: str) -> SignalCandidate:
        ...


class SignalQAService(Protocol):
    async def evaluate(self, candidate: SignalCandidate) -> SignalQAResult:
        ...


class SignalActivationService(Protocol):
    async def evaluate(
        self,
        candidate: SignalCandidate,
        qa_result: SignalQAResult,
    ) -> SignalActivationDecision:
        ...


class SignalLifecycleRepository(Protocol):
    async def get(self, signal_id: str) -> SignalLifecycleSnapshot:
        ...

    async def compare_and_set(
        self,
        expected_version: int,
        new_state: SignalLifecycleSnapshot,
    ) -> None:
        ...


class SignalOutcomeTracker(Protocol):
    async def update(self, signal_id: str) -> TheoreticalSignalOutcome:
        ...
