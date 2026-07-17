from datetime import date

from trading_os.domain.trading import TradeExecution
from trading_os.providers.broker.dhan.client import DhanClient
from trading_os.providers.broker.dhan.mapper import DhanTradeMapper


class TradeHistoryImporter:
    """Imports historical trade executions from Dhan."""

    def __init__(self, client: DhanClient) -> None:
        self._client = client

    def import_history(
        self,
        from_date: date,
        to_date: date,
    ) -> list[TradeExecution]:
        payload = self._client.get_trade_history(
            from_date=from_date,
            to_date=to_date,
        )

        return [DhanTradeMapper.from_dict(item) for item in payload]
