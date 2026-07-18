from datetime import date
from unittest.mock import MagicMock

from tests.helpers.dhan_trade_factory import create_dhan_trade
from trading_os.persistence.trade_repository import TradeRepository
from trading_os.services.trade_import_service import TradeImportService


def test_import_trade_history() -> None:
    repository = TradeRepository()

    client = MagicMock()

    trade_1 = create_dhan_trade()

    trade_2 = create_dhan_trade(
        order_id="order-2",
        exchange_order_id="exchange-order-2",
        exchange_trade_id="exchange-trade-2",
        side="SELL",
    )

    trade_3 = create_dhan_trade(
        order_id="order-3",
        exchange_order_id="exchange-order-3",
        exchange_trade_id="exchange-trade-3",
        symbol="TCS",
    )

    client.get_trade_history.side_effect = [
        [trade_1, trade_2],
        [trade_3],
        [],
    ]

    service = TradeImportService(
        client=client,
        repository=repository,
    )

    imported = service.import_trade_history(
        from_date=date(2025, 1, 1),
        to_date=date(2025, 1, 31),
    )

    assert imported == 3

    executions = repository.list_executions()

    assert len(executions) == 3

    assert executions[0].order_id == "order-1"
    assert executions[1].order_id == "order-2"
    assert executions[2].order_id == "order-3"
    assert executions[2].instrument.symbol.value == "TCS"
