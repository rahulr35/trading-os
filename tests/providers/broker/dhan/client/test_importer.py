from datetime import UTC, date, datetime
from unittest.mock import Mock, patch

from trading_os.domain.market.exchange import Exchange
from trading_os.domain.market.instrument import Instrument
from trading_os.domain.market.market_symbol import MarketSymbol
from trading_os.domain.trading import TradeExecution, TradeSide
from trading_os.services.trading.trade_history_importer import (
    TradeHistoryImporter,
)


def test_import_history() -> None:
    execution = TradeExecution(
        order_id="1",
        exchange_order_id="2",
        exchange_trade_id="3",
        instrument=Instrument(
            symbol=MarketSymbol("INFY"),
            exchange=Exchange.NSE_EQ,
        ),
        side=TradeSide.BUY,
        quantity=10,
        price=100.0,
        executed_at=datetime.now(UTC),
    )

    client = Mock()
    client.get_trade_history.return_value = []

    importer = TradeHistoryImporter(client)

    with patch(
        "trading_os.providers.broker.dhan.mapper.DhanTradeMapper.from_dict",
        return_value=execution,
    ):
        client.get_trade_history.return_value = [{}]

        result = importer.import_history(
            from_date=date(2025, 1, 1),
            to_date=date(2025, 1, 31),
        )

    assert result == [execution]
