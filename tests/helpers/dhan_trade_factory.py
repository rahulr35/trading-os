from typing import Any

JsonDict = dict[str, Any]


def create_dhan_trade(
    *,
    order_id: str = "order-1",
    exchange_order_id: str = "exchange-order-1",
    exchange_trade_id: str = "exchange-trade-1",
    symbol: str = "INFY",
    side: str = "BUY",
    quantity: int = 10,
    price: float = 1500.0,
    exchange_time: str = "2025-01-01 09:15:00",
) -> JsonDict:
    return {
        "orderId": order_id,
        "exchangeOrderId": exchange_order_id,
        "exchangeTradeId": exchange_trade_id,
        "transactionType": side,
        "exchangeSegment": "NSE_EQ",
        "productType": "INTRADAY",
        "orderType": "MARKET",
        "tradingSymbol": symbol,
        "customSymbol": symbol,
        "securityId": "12345",
        "tradedQuantity": quantity,
        "tradedPrice": price,
        "exchangeTime": exchange_time,
    }
