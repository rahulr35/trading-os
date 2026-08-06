"""Import trade history from Dhan broker into the local database."""

from datetime import date

from trading_os.app.analyser import TradingAnalyser
from trading_os.app.bootstrap import bootstrap
from trading_os.config.settings import settings
from trading_os.persistence.trade_repository import TradeRepository
from trading_os.providers.broker.dhan.client import DhanClient
from trading_os.services.fake_llm_client import FakeLLMClient

bootstrap()

print(f"Token length: {len(settings.dhan_access_token)}")

repository = TradeRepository()
broker_client = DhanClient()
analyser = TradingAnalyser(
    repository=repository,
    llm_client=FakeLLMClient(),
    broker_client=broker_client,
)

count = analyser.import_trades(
    from_date=date(2024, 1, 1),
    to_date=date.today(),
)

print(f"Imported {count} executions.")
