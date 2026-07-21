from dataclasses import replace

from tests.helpers.execution_factory import create_execution
from trading_os.domain.market.instrument import Instrument
from trading_os.domain.market.market_symbol import MarketSymbol
from trading_os.domain.market.exchange import Exchange
from trading_os.domain.trading.trade import Trade


def create_trade(symbol: str = "INFY") -> Trade:
    execution = replace(
        create_execution(),
        instrument=Instrument(
            symbol=MarketSymbol(symbol),
            exchange=Exchange.NSE_EQ,
        ),
    )

    return Trade.from_executions([execution])
