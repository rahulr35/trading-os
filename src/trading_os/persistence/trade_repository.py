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
    """Persists and retrieves trading domain objects.

    Persisted ``Trade`` rows are a **lossy projection**: they store summary
    fields (symbol, side, quantity, entry/exit time) but no executions or
    prices. They are a display cache only and are **not** a source of truth.

    The authoritative reconstruction path is evidence (executions) ->
    ``PositionReconstructor`` -> ``Trade.from_position`` (see
    ``TradeReconstructionService``). Never reconstruct analysis from a persisted
    ``Trade``; always replay executions.
    """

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
        """Persist a trade projection.

        This is a lossy write (no executions/prices are stored) and exists only
        for cached listings. The production write path persists executions via
        ``save_execution``; trades are reconstructed from those executions.
        """
        with Session(get_engine()) as session:
            session.add(TradeMapper.to_trade_model(trade))
            session.commit()

    def list_trades(self) -> list[Trade]:
        """Load persisted trade projections.

        Each returned ``Trade`` has ``executions=()``. This is intentionally a
        lossy projection for display; it is not sufficient to reproduce the
        analytical context. For full trades, reconstruct from executions via
        ``TradeReconstructionService``.
        """
        with Session(get_engine()) as session:
            models = session.scalars(select(TradeModel)).all()

        return [TradeMapper.from_trade_model(model) for model in models]
