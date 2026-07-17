from datetime import date
from unittest.mock import MagicMock

from trading_os.services.trade_import_service import TradeImportService


def test_import_trade_history_imports_all_records() -> None:
    client = MagicMock()
    repository = MagicMock()

    client.get_trade_history.side_effect = [
        [
            {
                "orderId": "1",
                "exchangeOrderId": "11",
                "exchangeTradeId": "111",
                "exchangeSegment": "NSE_EQ",
                "transactionType": "BUY",
                "tradedQuantity": 10,
                "tradedPrice": 100.0,
                "exchangeTime": "2026-01-01 10:00:00",
                "customSymbol": "INFY",
            },
            {
                "orderId": "2",
                "exchangeOrderId": "22",
                "exchangeTradeId": "222",
                "exchangeSegment": "NSE_EQ",
                "transactionType": "SELL",
                "tradedQuantity": 5,
                "tradedPrice": 110.0,
                "exchangeTime": "2026-01-01 11:00:00",
                "customSymbol": "TCS",
            },
        ],
        [],
    ]

    service = TradeImportService(client, repository)

    imported = service.import_trade_history(
        date(2026, 1, 1),
        date(2026, 1, 1),
    )

    assert imported == 2
    assert repository.save_execution.call_count == 2


def test_import_trade_history_returns_zero_when_no_records() -> None:
    client = MagicMock()
    repository = MagicMock()

    client.get_trade_history.return_value = []

    service = TradeImportService(client, repository)

    imported = service.import_trade_history(
        date(2026, 1, 1),
        date(2026, 1, 1),
    )

    assert imported == 0
    repository.save_execution.assert_not_called()
