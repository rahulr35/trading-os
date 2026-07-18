from datetime import date

from trading_os.persistence.trade_repository import TradeRepository
from trading_os.providers.broker.dhan.client import DhanClient
from trading_os.services.trade_import_service import TradeImportService


def import_trade_history(
    from_date: date,
    to_date: date,
) -> int:
    client = DhanClient()

    repository = TradeRepository()

    service = TradeImportService(
        client=client,
        repository=repository,
    )

    return service.import_trade_history(
        from_date=from_date,
        to_date=to_date,
    )


def verification():
    repo = TradeRepository()
    executions = repo.list_executions()
    print(len(executions))
