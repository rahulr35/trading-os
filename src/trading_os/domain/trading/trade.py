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

    entry_time: datetime
    exit_time: datetime

    executions: tuple[TradeExecution, ...]

    @classmethod
    def from_executions(
        cls,
        executions: list[TradeExecution],
    ) -> "Trade":
        if not executions:
            raise ValueError("Trade requires at least one execution.")

        first = executions[0]
        last = executions[-1]

        return cls(
            id=uuid4(),
            instrument=first.instrument,
            side=first.side,
            quantity=sum(e.quantity for e in executions),
            entry_time=first.executed_at,
            exit_time=last.executed_at,
            executions=tuple(executions),
        )
