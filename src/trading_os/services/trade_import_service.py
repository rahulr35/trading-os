from datetime import date

from trading_os.persistence.trade_repository import TradeRepository
from trading_os.providers.broker.dhan.client import DhanClient
from trading_os.providers.broker.dhan.mapper import DhanTradeMapper


class TradeImportService:
    """Imports historical trades from Dhan."""

    def __init__(
        self,
        client: DhanClient,
        repository: TradeRepository,
    ) -> None:
        self._client = client
        self._repository = repository

    def import_trade_history(
        self,
        from_date: date,
        to_date: date,
    ) -> int:
        imported = 0
        page = 0

        while True:
            records = self._client.get_trade_history(
                from_date=from_date,
                to_date=to_date,
                page=page,
            )

            if not records:
                break

            for record in records:
                execution = DhanTradeMapper.from_dict(record)
                self._repository.save_execution(execution)
                imported += 1

            page += 1

        return imported
