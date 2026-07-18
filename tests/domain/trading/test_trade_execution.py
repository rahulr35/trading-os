from datetime import UTC, datetime

from trading_os.domain.market.exchange import Exchange
from trading_os.domain.market.instrument import Instrument
from trading_os.domain.market.market_symbol import MarketSymbol
from trading_os.domain.trading import TradeExecution, TradeSide


def create_instrument() -> Instrument:
    return Instrument(
        symbol=MarketSymbol("INFY"),
        exchange=Exchange.NSE_EQ,
    )


def test_create_trade_execution() -> None:
    execution = TradeExecution(
        order_id="123",
        exchange_order_id="456",
        exchange_trade_id="789",
        instrument=create_instrument(),
        side=TradeSide.BUY,
        quantity=10,
        price=1500.50,
        executed_at=datetime.now(UTC),
    )

    assert execution.side is TradeSide.BUY
    assert execution.quantity == 10
    assert execution.price == 1500.50
