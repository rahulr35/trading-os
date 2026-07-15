from trading_os.domain.market.exchange import Exchange


def test_exchange_values() -> None:
    assert Exchange.NSE.value == "NSE"
    assert Exchange.BSE.value == "BSE"


def test_exchange_lookup() -> None:
    assert Exchange("NSE") is Exchange.NSE
    assert Exchange("BSE") is Exchange.BSE
