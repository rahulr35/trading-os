from dataclasses import dataclass
from datetime import datetime
from uuid import UUID, uuid4

from trading_os.domain.market.instrument import Instrument
from trading_os.domain.trading.trade_execution import TradeExecution
from trading_os.domain.trading.trade_side import TradeSide


@dataclass(frozen=True, slots=True)
class Trade:
    """
    Represents a reconstructed trade.

    A Trade is composed of one or more executions.
    """

    id: UUID

    instrument: Instrument
    side: TradeSide

    quantity: int
    """
    Net position quantity represented by this reconstructed trade.
    This is not the sum of execution quantities.
    """

    entry_time: datetime
    exit_time: datetime

    executions: tuple[TradeExecution, ...]

    @classmethod
    # TODO:
    # Quantity is currently taken from the entry execution.
    # Once position-based reconstruction is implemented,
    # the reconstructed position should provide the trade quantity.
    def from_executions(
        cls,
        executions: list[TradeExecution],
    ) -> "Trade":
        if not executions:
            raise ValueError("Trade requires at least one execution.")

        entry = executions[0]
        exit = executions[-1]

        return cls(
            id=uuid4(),
            instrument=entry.instrument,
            side=entry.side,
            quantity=entry.quantity,
            entry_time=entry.executed_at,
            exit_time=exit.executed_at,
            executions=tuple(executions),
        )
