"""Manual Trade Management contracts.

Architecture-stage code only.
"""

from datetime import datetime
from decimal import Decimal
from enum import Enum
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class TradeState(str, Enum):
    DRAFT = "DRAFT"
    CONFIRMING = "CONFIRMING"
    CONFIRMED_AWAITING_ENTRY = "CONFIRMED_AWAITING_ENTRY"
    OPEN = "OPEN"
    PARTIALLY_CLOSED = "PARTIALLY_CLOSED"
    CLOSED = "CLOSED"
    CANCELLED = "CANCELLED"
    REJECTED = "REJECTED"
    VOIDED_BY_CORRECTION = "VOIDED_BY_CORRECTION"
    ARCHIVED = "ARCHIVED"


class FillType(str, Enum):
    ENTRY = "ENTRY"
    EXIT = "EXIT"


class FillSource(str, Enum):
    MANUAL = "MANUAL"
    BROKER_READ_ONLY = "BROKER_READ_ONLY"
    IMPORT = "IMPORT"
    CORRECTION = "CORRECTION"


class TradeFill(StrictModel):
    fill_id: str
    trade_id: str
    fill_type: FillType
    quantity: int = Field(ge=1)
    price: Decimal = Field(gt=0)
    fill_time: datetime
    source: FillSource
    external_reference: str | None = None
    requested_or_reference_price: Decimal | None = None
    slippage_cost: Decimal = Field(default=Decimal("0"), ge=0)
    commission: Decimal = Field(default=Decimal("0"), ge=0)
    exchange_fees: Decimal = Field(default=Decimal("0"), ge=0)
    clearing_fees: Decimal = Field(default=Decimal("0"), ge=0)
    platform_fees: Decimal = Field(default=Decimal("0"), ge=0)
    other_fees: Decimal = Field(default=Decimal("0"), ge=0)
    exit_reason: str | None = None
    target_label: str | None = None
    notes: str | None = None
    idempotency_key: str
    created_at: datetime

    @model_validator(mode="after")
    def validate_exit_metadata(self) -> "TradeFill":
        if self.fill_type == FillType.EXIT and not self.exit_reason:
            raise ValueError("EXIT fill requires exit_reason")
        if self.fill_type == FillType.ENTRY and self.exit_reason is not None:
            raise ValueError("ENTRY fill cannot have exit_reason")
        return self

    @property
    def recorded_costs(self) -> Decimal:
        return (
            self.commission
            + self.exchange_fees
            + self.clearing_fees
            + self.platform_fees
            + self.other_fees
        )


class TradeLifecycleSnapshot(StrictModel):
    trade_id: str
    state: TradeState
    version: int = Field(ge=1)
    entered_quantity: int = Field(ge=0)
    exited_quantity: int = Field(ge=0)
    open_quantity: int = Field(ge=0)
    opened_at: datetime | None = None
    closed_at: datetime | None = None
    close_reason: str | None = None
    updated_at: datetime

    @model_validator(mode="after")
    def validate_quantities_and_state(self) -> "TradeLifecycleSnapshot":
        if self.open_quantity != self.entered_quantity - self.exited_quantity:
            raise ValueError("open quantity must equal entered minus exited")
        if self.exited_quantity > self.entered_quantity:
            raise ValueError("exited quantity cannot exceed entered quantity")
        if self.state == TradeState.CONFIRMED_AWAITING_ENTRY:
            if self.entered_quantity != 0:
                raise ValueError("awaiting-entry Trade cannot have entry quantity")
        if self.state == TradeState.OPEN:
            if self.entered_quantity <= 0 or self.open_quantity <= 0:
                raise ValueError("OPEN Trade requires positive open quantity")
            if self.exited_quantity != 0:
                raise ValueError("OPEN state cannot include exits")
        if self.state == TradeState.PARTIALLY_CLOSED:
            if not (0 < self.open_quantity < self.entered_quantity):
                raise ValueError("PARTIALLY_CLOSED requires partial remaining quantity")
        if self.state == TradeState.CLOSED:
            if self.entered_quantity <= 0 or self.open_quantity != 0:
                raise ValueError("CLOSED requires entered quantity and zero open quantity")
            if self.closed_at is None:
                raise ValueError("CLOSED requires closed_at")
        return self


class TradeRecord(StrictModel):
    trade_id: str
    signal_id: str
    signal_version_at_confirmation: int = Field(ge=1)
    account_id: str
    account_type: Literal["FUNDED", "BROKER"]
    instrument: Literal["NQ", "GC"]
    contract_id: str
    direction: Literal["LONG", "SHORT"]
    trade_state: TradeState
    trade_version: int = Field(ge=1)
    confirmation_id: str
    confirmation_time: datetime
    strategy_id: str
    strategy_version: str
    genome_id: str | None = None
    rule_profile_id: str
    rule_profile_version: str
    risk_policy_id: str
    risk_policy_version: str
    position_proposal_id: str
    intended_entry: Decimal
    intended_stop: Decimal
    intended_tp1: Decimal
    intended_tp2: Decimal | None = None
    intended_contracts: int = Field(ge=1)
    entered_quantity: int = Field(ge=0)
    exited_quantity: int = Field(ge=0)
    open_quantity: int = Field(ge=0)
    average_entry_price: Decimal | None = None
    average_exit_price: Decimal | None = None
    realized_gross_pnl: Decimal
    unrealized_gross_pnl: Decimal
    total_costs: Decimal = Field(ge=0)
    realized_net_pnl: Decimal
    estimated_net_liquidation_pnl: Decimal
    currency: Literal["USD"] = "USD"
    pnl_methodology_version: str
    created_at: datetime
    updated_at: datetime

    @model_validator(mode="after")
    def validate_trade(self) -> "TradeRecord":
        if self.open_quantity != self.entered_quantity - self.exited_quantity:
            raise ValueError("open quantity mismatch")
        if self.exited_quantity > self.entered_quantity:
            raise ValueError("exit quantity exceeds entry quantity")
        if self.entered_quantity == 0 and self.average_entry_price is not None:
            raise ValueError("no entry fills means average entry must be null")
        if self.entered_quantity > 0 and self.average_entry_price is None:
            raise ValueError("entry fills require average entry")
        if self.trade_state == TradeState.CLOSED and self.open_quantity != 0:
            raise ValueError("closed Trade must have zero open quantity")
        return self


class TradePnLSnapshot(StrictModel):
    pnl_snapshot_id: str
    trade_id: str
    trade_version: int = Field(ge=1)
    fill_set_checksum: str
    instrument_registry_version: str
    pnl_methodology_version: str
    entered_quantity: int = Field(ge=0)
    exited_quantity: int = Field(ge=0)
    open_quantity: int = Field(ge=0)
    average_entry_price: Decimal | None = None
    average_exit_price: Decimal | None = None
    mark_price: Decimal | None = None
    mark_price_source: str | None = None
    mark_price_timestamp: datetime | None = None
    realized_gross_pnl: Decimal
    unrealized_gross_pnl: Decimal
    recorded_costs: Decimal = Field(ge=0)
    estimated_future_exit_costs: Decimal = Field(ge=0)
    realized_net_pnl: Decimal
    estimated_net_liquidation_pnl: Decimal
    currency: Literal["USD"] = "USD"
    warnings: list[str] = Field(default_factory=list)
    created_at: datetime

    @model_validator(mode="after")
    def validate_quantities(self) -> "TradePnLSnapshot":
        if self.open_quantity != self.entered_quantity - self.exited_quantity:
            raise ValueError("PnL snapshot quantity mismatch")
        return self
