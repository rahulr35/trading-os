from datetime import UTC, datetime
from decimal import Decimal

import pytest

from trading_os.domain.market.exchange import Exchange
from trading_os.domain.market.instrument import Instrument
from trading_os.domain.market.market_symbol import MarketSymbol
from trading_os.domain.market.quote import Quote


@pytest.fixture
def instrument() -> Instrument:
    return Instrument(
        symbol=MarketSymbol("INFY"),
        exchange=Exchange.NSE_EQ,
    )


def test_create_quote(instrument: Instrument) -> None:
    quote = Quote(
        instrument=instrument,
        price=Decimal("1945.35"),
        captured_at=datetime.now(UTC),
    )

    assert quote.instrument == instrument
    assert quote.price == Decimal("1945.35")


def test_reject_zero_price(instrument: Instrument) -> None:
    with pytest.raises(ValueError, match="price"):
        Quote(
            instrument=instrument,
            price=Decimal("0"),
            captured_at=datetime.now(UTC),
        )


def test_reject_negative_price(instrument: Instrument) -> None:
    with pytest.raises(ValueError, match="price"):
        Quote(
            instrument=instrument,
            price=Decimal("-10"),
            captured_at=datetime.now(UTC),
        )


def test_reject_naive_datetime(instrument: Instrument) -> None:
    with pytest.raises(ValueError, match="captured_at"):
        Quote(
            instrument=instrument,
            price=Decimal("100"),
            captured_at=datetime.now(),
        )
