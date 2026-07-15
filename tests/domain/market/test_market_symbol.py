import pytest

from trading_os.domain.market.market_symbol import MarketSymbol


def test_symbol_is_normalized() -> None:
    symbol = MarketSymbol(" infy ")

    assert symbol.value == "INFY"


def test_symbols_compare_by_value() -> None:
    assert MarketSymbol("INFY") == MarketSymbol("infy")


@pytest.mark.parametrize(
    "value",
    [
        "",
        "   ",
    ],
)
def test_empty_symbol_is_rejected(value: str) -> None:
    with pytest.raises(ValueError):
        MarketSymbol(value)


def test_string_representation() -> None:
    assert str(MarketSymbol("infy")) == "INFY"
