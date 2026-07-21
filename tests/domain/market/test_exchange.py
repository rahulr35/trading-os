from trading_os.domain.market.exchange import Exchange


def test_exchange_values() -> None:
    assert Exchange.NSE_EQ.value == "NSE_EQ"
    assert Exchange.BSE_EQ.value == "BSE_EQ"
    assert Exchange.NSE_FNO.value == "NSE_FNO"


def test_exchange_lookup() -> None:
    assert Exchange("NSE_EQ") is Exchange.NSE_EQ
    assert Exchange("BSE_EQ") is Exchange.BSE_EQ
    assert Exchange("NSE_FNO") is Exchange.NSE_FNO
