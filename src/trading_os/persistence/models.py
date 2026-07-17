from datetime import datetime
from sqlalchemy import DateTime, JSON, Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from trading_os.persistence.base import Base

from typing import Any
from uuid import UUID


class EvidenceRecord(Base):
    __tablename__ = "evidence"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)

    source: Mapped[str] = mapped_column(String(32), nullable=False)

    evidence_type: Mapped[str] = mapped_column(String(32), nullable=False)

    captured_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )

    correlation_id: Mapped[str | None] = mapped_column(
        String(36),
        nullable=True,
    )

    payload: Mapped[dict[str, Any]] = mapped_column(
        JSON,
        nullable=False,
    )


class TradeExecutionModel(Base):
    __tablename__ = "trade_executions"

    id: Mapped[UUID] = mapped_column(primary_key=True)

    order_id: Mapped[str] = mapped_column(String, nullable=False)
    exchange_order_id: Mapped[str] = mapped_column(String, nullable=False)
    exchange_trade_id: Mapped[str] = mapped_column(String, nullable=False)

    symbol: Mapped[str] = mapped_column(String, nullable=False)
    exchange: Mapped[str] = mapped_column(String, nullable=False)
    side: Mapped[str] = mapped_column(String, nullable=False)

    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    price: Mapped[float] = mapped_column(Float, nullable=False)

    executed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )


class TradeModel(Base):
    __tablename__ = "trades"

    id: Mapped[UUID] = mapped_column(primary_key=True)

    symbol: Mapped[str] = mapped_column(String, nullable=False)
    exchange: Mapped[str] = mapped_column(String, nullable=False)
    side: Mapped[str] = mapped_column(String, nullable=False)

    quantity: Mapped[int] = mapped_column(Integer, nullable=False)

    entry_time: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )

    exit_time: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )
