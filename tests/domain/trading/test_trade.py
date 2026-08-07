from dataclasses import replace
from datetime import UTC, datetime, timedelta

import pytest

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
    """Legacy compatibility: Trade.from_executions is deprecated but retained."""
    entry = execution(quantity=10)

    exit = replace(
        entry,
        side=TradeSide.SELL,
        executed_at=entry.executed_at + timedelta(minutes=10),
    )

    with pytest.deprecated_call():
        trade = Trade.from_executions([entry, exit])

    assert trade.quantity == 10
    assert trade.entry_time == entry.executed_at
    assert trade.exit_time == exit.executed_at
    assert trade.executions == (entry, exit)
