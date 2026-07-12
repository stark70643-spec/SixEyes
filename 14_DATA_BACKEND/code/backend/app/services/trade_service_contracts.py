"""Manual Trade Management service interfaces.

Architecture-stage code only.
"""

from __future__ import annotations

from typing import Protocol

from app.schemas.trade_management_contracts import (
    TradeFill,
    TradeLifecycleSnapshot,
    TradePnLSnapshot,
    TradeRecord,
)


class TradeRepository(Protocol):
    async def get(self, trade_id: str) -> TradeRecord:
        ...

    async def compare_and_set(
        self,
        expected_version: int,
        trade: TradeRecord,
    ) -> None:
        ...


class TradeFillRepository(Protocol):
    async def add(self, fill: TradeFill) -> None:
        ...

    async def list_for_trade(self, trade_id: str) -> list[TradeFill]:
        ...


class TradeLifecycleService(Protocol):
    async def apply_fill(
        self,
        trade_id: str,
        fill: TradeFill,
    ) -> TradeLifecycleSnapshot:
        ...


class TradePnLService(Protocol):
    async def calculate(self, trade_id: str) -> TradePnLSnapshot:
        ...


class TradeReportService(Protocol):
    async def generate(self, report_request_id: str) -> str:
        """Return generated Trade Report ID."""
        ...
