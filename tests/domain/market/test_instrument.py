from trading_os.domain.market.exchange import Exchange
from trading_os.domain.market.instrument import Instrument
from trading_os.domain.market.market_symbol import MarketSymbol


def test_create_instrument() -> None:
    instrument = Instrument(
        symbol=MarketSymbol("INFY"),
        exchange=Exchange.NSE_EQ,
    )

    assert instrument.symbol == MarketSymbol("INFY")
    assert instrument.exchange is Exchange.NSE_EQ


def test_instruments_compare_by_value() -> None:
    first = Instrument(
        symbol=MarketSymbol("INFY"),
        exchange=Exchange.NSE_EQ,
    )

    second = Instrument(
        symbol=MarketSymbol("infy"),
        exchange=Exchange.NSE_EQ,
    )

    assert first == second
