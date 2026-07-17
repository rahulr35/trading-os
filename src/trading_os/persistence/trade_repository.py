from sqlalchemy import select
from sqlalchemy.orm import Session

from trading_os.persistence.engine import get_engine
from trading_os.persistence.mapper import TradeMapper
from trading_os.persistence.models import (
    TradeExecutionModel,
    TradeModel,
)
from trading_os.domain.trading.trade import Trade
from trading_os.domain.trading.trade_execution import TradeExecution


class TradeRepository:
    """Persists and retrieves trading domain objects."""

    def save_execution(
        self,
        execution: TradeExecution,
    ) -> None:
        with Session(get_engine()) as session:
            session.add(TradeMapper.to_trade_execution_model(execution))
            session.commit()

    def list_executions(self) -> list[TradeExecution]:
        with Session(get_engine()) as session:
            models = session.scalars(select(TradeExecutionModel)).all()

        return [TradeMapper.from_trade_execution_model(model) for model in models]

    def save_trade(
        self,
        trade: Trade,
    ) -> None:
        with Session(get_engine()) as session:
            session.add(TradeMapper.to_trade_model(trade))
            session.commit()

    def list_trades(self) -> list[Trade]:
        with Session(get_engine()) as session:
            models = session.scalars(select(TradeModel)).all()

        return [TradeMapper.from_trade_model(model) for model in models]
