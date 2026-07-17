from trading_os.domain.trading import TradeSide


def test_trade_side_values() -> None:
    assert TradeSide.BUY.value == "BUY"
    assert TradeSide.SELL.value == "SELL"
