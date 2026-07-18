from datetime import UTC, datetime, timedelta
from decimal import Decimal

import pytest

from trading_os.domain.market.candle import Candle
from trading_os.domain.market.exchange import Exchange
from trading_os.domain.market.instrument import Instrument
from trading_os.domain.market.market_symbol import MarketSymbol


@pytest.fixture
def instrument() -> Instrument:
    return Instrument(
        symbol=MarketSymbol("INFY"),
        exchange=Exchange.NSE_EQ,
    )


def test_create_candle(instrument: Instrument) -> None:
    start = datetime.now(UTC)

    candle = Candle(
        instrument=instrument,
        open=Decimal("100"),
        high=Decimal("110"),
        low=Decimal("95"),
        close=Decimal("105"),
        volume=1200,
        start_time=start,
        end_time=start + timedelta(minutes=1),
    )

    assert candle.close == Decimal("105")
    assert candle.volume == 1200


def test_reject_invalid_high(instrument: Instrument) -> None:
    start = datetime.now(UTC)

    with pytest.raises(ValueError, match="high"):
        Candle(
            instrument=instrument,
            open=Decimal("100"),
            high=Decimal("99"),
            low=Decimal("95"),
            close=Decimal("98"),
            volume=1,
            start_time=start,
            end_time=start + timedelta(minutes=1),
        )


def test_reject_negative_volume(instrument: Instrument) -> None:
    start = datetime.now(UTC)

    with pytest.raises(ValueError, match="volume"):
        Candle(
            instrument=instrument,
            open=Decimal("100"),
            high=Decimal("110"),
            low=Decimal("95"),
            close=Decimal("105"),
            volume=-1,
            start_time=start,
            end_time=start + timedelta(minutes=1),
        )


def test_reject_invalid_time_range(instrument: Instrument) -> None:
    start = datetime.now(UTC)

    with pytest.raises(ValueError, match="start_time"):
        Candle(
            instrument=instrument,
            open=Decimal("100"),
            high=Decimal("110"),
            low=Decimal("95"),
            close=Decimal("105"),
            volume=10,
            start_time=start,
            end_time=start,
        )


def test_reject_naive_datetime(instrument: Instrument) -> None:
    with pytest.raises(ValueError, match="start_time"):
        Candle(
            instrument=instrument,
            open=Decimal("100"),
            high=Decimal("110"),
            low=Decimal("95"),
            close=Decimal("105"),
            volume=10,
            start_time=datetime.now(),
            end_time=datetime.now(UTC),
        )
