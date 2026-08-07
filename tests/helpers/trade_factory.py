from dataclasses import replace
from datetime import timedelta

from tests.helpers.execution_factory import create_execution
from trading_os.domain.market.exchange import Exchange
from trading_os.domain.market.instrument import Instrument
from trading_os.domain.market.market_symbol import MarketSymbol
from trading_os.domain.trading import Trade
from trading_os.domain.trading.trade_reconstruction import TradeReconstructor
from trading_os.domain.trading.trade_side import TradeSide


def create_trade(symbol: str = "INFY") -> Trade:
    """Build a reconstructed closed trade (buy then sell) for test fixtures.

    Routes through the single production reconstruction path
    (PositionReconstructor -> Trade.from_position) instead of the deprecated
    Trade.from_executions.
    """
    entry = replace(
        create_execution(),
        instrument=Instrument(
            symbol=MarketSymbol(symbol),
            exchange=Exchange.NSE_EQ,
        ),
        side=TradeSide.BUY,
        quantity=10,
        price=1500.50,
    )

    exit_execution = replace(
        entry,
        side=TradeSide.SELL,
        executed_at=entry.executed_at + timedelta(minutes=10),
    )

    trades = TradeReconstructor.reconstruct([entry, exit_execution])
    return trades[0]
