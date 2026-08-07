"""Service factories.

Every application service is constructed here, keeping the object graph in one
place. Services with no external dependencies are simple to build; services
that need an adapter receive it from the caller (see
:func:`trading_os.app.bootstrap.container.Container.create_analyser`).
"""

from trading_os.services.llm_analysis_service import LLMAnalysisService
from trading_os.services.llm_client import LLMClient
from trading_os.services.trade_analytics_service import TradeAnalyticsService
from trading_os.services.trade_explanation_service import TradeExplanationService
from trading_os.services.trade_import_service import TradeImportService
from trading_os.services.trade_reconstruction_service import TradeReconstructionService
from trading_os.services.trade_reverification_service import TradeReverificationService
from trading_os.persistence.trade_repository import TradeRepository
from trading_os.providers.broker.dhan.client import DhanClient


def create_reconstruction_service() -> TradeReconstructionService:
    """Construct the trade reconstruction service."""
    return TradeReconstructionService()


def create_analytics_service() -> TradeAnalyticsService:
    """Construct the trade analytics service."""
    return TradeAnalyticsService()


def create_llm_analysis_service(llm_client: LLMClient) -> LLMAnalysisService:
    """Construct the LLM analysis service bound to the given client."""
    return LLMAnalysisService(llm_client)


def create_trade_explanation_service(llm_client: LLMClient) -> TradeExplanationService:
    """Construct the trade explanation service bound to the given client."""
    return TradeExplanationService(llm_client)


def create_reverification_service() -> TradeReverificationService:
    """Construct the trade re-verification service."""
    return TradeReverificationService()


def create_trade_import_service(
    client: DhanClient,
    repository: TradeRepository,
) -> TradeImportService:
    """Construct the trade import service bound to the given broker/repository."""
    return TradeImportService(client=client, repository=repository)
