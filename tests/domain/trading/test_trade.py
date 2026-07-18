from datetime import UTC, datetime

from trading_os.domain.market.exchange import Exchange
from trading_os.domain.market.instrument import Instrument
from trading_os.domain.market.market_symbol import MarketSymbol
from trading_os.domain.trading import TradeExecution, TradeSide, Trade


def execution(quantity: int) -> TradeExecution:
    return TradeExecution(
        order_id="1",
        exchange_order_id="2",
        exchange_trade_id=str(quantity),
        instrument=Instrument(
            symbol=MarketSymbol("INFY"),
            exchange=Exchange.NSE_EQ,
        ),
        side=TradeSide.BUY,
        quantity=quantity,
        price=100.0,
        executed_at=datetime.now(UTC),
    )


def test_create_trade_from_executions() -> None:
    trade = Trade.from_executions(
        [
            execution(10),
            execution(20),
        ]
    )

    assert trade.quantity == 30
    assert len(trade.executions) == 2
    assert trade.instrument.symbol.value == "INFY"
