from datetime import UTC, datetime
from trading_os.domain.trading import Trade, TradeExecution, TradeSide, Trade
from trading_os.domain.market.instrument import Instrument
from trading_os.domain.market.market_symbol import MarketSymbol
from trading_os.domain.market.exchange import Exchange


def create_execution(quantity: int, price: float, executed_at: datetime, side: TradeSide) -> TradeExecution:
    return TradeExecution(
        order_id="order-1",
        exchange_order_id="ex-1",
        exchange_trade_id="et-1",
        instrument=Instrument(symbol=MarketSymbol("INFY"), exchange=Exchange.NSE_EQ),
        side=side,
        quantity=quantity,
        price=price,
        executed_at=executed_at,
    )


def test_trade_id_determinism():
    t1 = datetime(2026, 7, 27, 9, 0, 0, tzinfo=UTC)
    t2 = datetime(2026, 7, 27, 9, 5, 0, tzinfo=UTC)

    entry = create_execution(100, 1000.0, t1, TradeSide.BUY)
    exit = create_execution(100, 1010.0, t2, TradeSide.SELL)

    trade_a = Trade.from_executions([entry, exit])
    trade_b = Trade.from_executions([entry, exit])

    assert trade_a.id == trade_b.id
