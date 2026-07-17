from dataclasses import dataclass, field
from datetime import datetime

from trading_os.domain.market.instrument import Instrument
from trading_os.domain.trading.trade_side import TradeSide
from trading_os.domain.value_objects import TradeId


@dataclass(frozen=True, slots=True)
class TradeExecution:
    """
    Represents a single execution (fill) received from a broker.

    A TradeExecution is an immutable fact.

    Multiple executions may later be reconstructed into a completed Trade.
    """

    order_id: str
    exchange_order_id: str
    exchange_trade_id: str

    instrument: Instrument

    side: TradeSide

    quantity: int
    price: float

    executed_at: datetime
    id: TradeId = field(default_factory=TradeId.generate)
