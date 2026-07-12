"""Account and Risk service interfaces.

Architecture-stage code only.
"""

from __future__ import annotations

from typing import Protocol

from app.schemas.account_risk_contracts import (
    AccountSnapshot,
    DailyAccountState,
    PositionProposal,
    UserRiskPolicy,
)


class AccountRepository(Protocol):
    async def get(self, account_id: str) -> AccountSnapshot:
        ...


class DailyStateRepository(Protocol):
    async def get_current(self, account_id: str) -> DailyAccountState:
        ...


class AccountRuleEvaluator(Protocol):
    async def evaluate(self, account_id: str, signal_id: str) -> str:
        """Return an Account Rule Decision ID."""
        ...


class PositionSizingService(Protocol):
    async def propose(
        self,
        *,
        signal_id: str,
        account: AccountSnapshot,
        policy: UserRiskPolicy,
    ) -> PositionProposal:
        ...
