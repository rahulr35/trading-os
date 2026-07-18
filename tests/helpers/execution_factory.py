from datetime import UTC, datetime

from trading_os.domain.market.exchange import Exchange
from trading_os.domain.market.instrument import Instrument
from trading_os.domain.market.market_symbol import MarketSymbol
from trading_os.domain.trading.trade_execution import TradeExecution
from trading_os.domain.trading.trade_side import TradeSide


def create_execution(symbol: str = "INFY") -> TradeExecution:
    return TradeExecution(
        order_id="order-1",
        exchange_order_id="exchange-order-1",
        exchange_trade_id="trade-1",
        instrument=Instrument(
            symbol=MarketSymbol(symbol),
            exchange=Exchange.NSE_EQ,
        ),
        side=TradeSide.BUY,
        quantity=10,
        price=1500.50,
        executed_at=datetime.now(UTC),
    )
