from trading_os.domain.trading.trade import Trade
from trading_os.domain.trading.trade_execution import TradeExecution
from trading_os.persistence.trade_repository import TradeRepository

from datetime import UTC, datetime

from trading_os.domain.market.exchange import Exchange
from trading_os.domain.market.instrument import Instrument
from trading_os.domain.market.market_symbol import MarketSymbol
from trading_os.domain.trading.trade_execution import TradeExecution
from trading_os.domain.trading.trade_side import TradeSide


def create_execution() -> TradeExecution:
    return TradeExecution(
        order_id="order-1",
        exchange_order_id="exchange-order-1",
        exchange_trade_id="trade-1",
        instrument=Instrument(
            symbol=MarketSymbol("INFY"),
            exchange=Exchange.NSE,
        ),
        side=TradeSide.BUY,
        quantity=10,
        price=1500.50,
        executed_at=datetime.now(UTC),
    )

def create_trade() -> Trade:
    execution = create_execution()
    return Trade.from_executions([execution])


def test_save_and_load_trade_execution() -> None:
    repositary = TradeRepository()
    execution = create_execution()
    repositary.save_execution(execution)

    executions = repositary.list_executions()

    assert len(executions) == 1
    assert executions[0] == execution


def test_save_and_load_trade() -> None:
    repository = TradeRepository()
    trade = create_trade()
    repository.save_trade(trade)

    trades = repository.list_trades()

    assert len(trades) == 1

    loaded = trades[0]

    assert loaded.instrument == trade.instrument
    assert loaded.side == trade.side
    assert loaded.quantity == trade.quantity
    assert loaded.entry_time == trade.entry_time
    assert loaded.exit_time == trade.exit_time
