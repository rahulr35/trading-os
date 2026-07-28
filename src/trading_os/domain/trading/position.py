from dataclasses import dataclass
from datetime import datetime

from trading_os.domain.market.instrument import Instrument
from trading_os.domain.trading.trade_execution import TradeExecution
from trading_os.domain.trading.trade_side import TradeSide


@dataclass(frozen=True, slots=True)
class Position:
    """
    Represents a completed long position reconstructed from broker executions.

    A Position is the primary business entity for the next reconstruction phase.
    It is derived from executions and can later be projected into trades.
    """

    instrument: Instrument
    side: TradeSide
    quantity: int
    entry_time: datetime
    exit_time: datetime
    entry_executions: tuple[TradeExecution, ...]
    exit_executions: tuple[TradeExecution, ...]
    executions: tuple[TradeExecution, ...]
