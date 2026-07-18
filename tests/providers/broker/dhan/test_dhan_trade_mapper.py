from trading_os.domain.market.exchange import Exchange
from trading_os.domain.trading import TradeSide
from trading_os.providers.broker.dhan.mapper import DhanTradeMapper


def test_maps_trade_execution() -> None:
    payload = {
        "orderId": "212212307731",
        "exchangeOrderId": "76036896",
        "exchangeTradeId": "407958",
        "transactionType": "BUY",
        "exchangeSegment": "NSE_EQ",
        "tradingSymbol": "TATAMOTORS",
        "customSymbol": "Tata Motors",
        "tradedQuantity": 1,
        "tradedPrice": 390.9,
        "exchangeTime": "2022-12-30 10:00:46",
    }

    execution = DhanTradeMapper.from_dict(payload)

    assert execution.order_id == "212212307731"
    assert execution.exchange_order_id == "76036896"
    assert execution.exchange_trade_id == "407958"

    assert execution.side is TradeSide.BUY
    assert execution.quantity == 1
    assert execution.price == 390.9

    assert execution.instrument.symbol.value == "TATAMOTORS"
    assert execution.instrument.exchange is Exchange.NSE_EQ
