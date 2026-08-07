from dataclasses import dataclass
from datetime import date
from uuid import UUID

from trading_os.domain.analytics.performance_summary import PerformanceSummary
from trading_os.domain.trading.trade import Trade
from trading_os.persistence.trade_repository import TradeRepository
from trading_os.providers.broker.dhan.client import DhanClient
from trading_os.services.llm_analysis_service import LLMAnalysisService
from trading_os.services.llm_client import LLMClient
from trading_os.services.trade_analytics_service import (
    TradeAnalyticsService,
    TradingSummary,
)
from trading_os.services.trade_explanation_service import TradeExplanationService
from trading_os.services.trade_import_service import TradeImportService
from trading_os.services.trade_reconstruction_service import TradeReconstructionService
from trading_os.services.trade_reverification_service import (
    ReverificationReport,
    TradeReverificationService,
)


@dataclass(frozen=True)
class TradeAnalysisResult:
    """Complete analysis of all trades."""

    summary: TradingSummary
    performance: PerformanceSummary
    overall_analysis: str
    trades: list[Trade]


@dataclass(frozen=True)
class IndividualTradeResult:
    """Analysis of a specific trade."""

    trade: Trade
    explanation: str
    pnl: float


class TradingAnalyser:
    """
    Application orchestrator for the Trading OS.

    Coordinates all services to provide high-level trading analysis workflows:
    - Import trades from broker
    - Reconstruct trades from executions
    - Calculate analytics
    - Generate AI explanations

    Services are accepted as constructor arguments (dependency inversion) so
    that construction can be centralised in the composition root
    (``trading_os.app.bootstrap``). Defaults are provided for backwards
    compatibility with callers that do not inject them.
    """

    def __init__(
        self,
        repository: TradeRepository,
        llm_client: LLMClient,
        broker_client: DhanClient | None = None,
        *,
        reconstruction_service: TradeReconstructionService | None = None,
        analytics_service: TradeAnalyticsService | None = None,
        llm_analysis_service: LLMAnalysisService | None = None,
        trade_explanation_service: TradeExplanationService | None = None,
        reverification_service: TradeReverificationService | None = None,
    ) -> None:
        self._repository = repository
        self._broker_client = broker_client
        self._reconstruction_service = reconstruction_service or TradeReconstructionService()
        self._analytics_service = analytics_service or TradeAnalyticsService()
        self._llm_analysis_service = llm_analysis_service or LLMAnalysisService(llm_client)
        self._trade_explanation_service = trade_explanation_service or TradeExplanationService(
            llm_client
        )
        self._reverification_service = reverification_service or TradeReverificationService()

    def import_trades(
        self,
        from_date: date,
        to_date: date,
    ) -> int:
        """
        Import trade history from broker.

        Args:
            from_date: Start date for import
            to_date: End date for import

        Returns:
            Number of executions imported

        Raises:
            ValueError: If broker client is not configured
        """
        if self._broker_client is None:
            raise ValueError("Broker client not configured")

        import_service = TradeImportService(
            client=self._broker_client,
            repository=self._repository,
        )

        return import_service.import_trade_history(
            from_date=from_date,
            to_date=to_date,
        )

    def analyze_all_trades(self) -> TradeAnalysisResult:
        """
        Analyze all trades in the database.

        Workflow:
        1. Load executions from database
        2. Reconstruct trades
        3. Calculate analytics
        4. Generate LLM analysis

        Returns:
            Complete analysis with summary, performance, and AI insights
        """
        executions = self._repository.list_executions()

        trades = self._reconstruction_service.reconstruct(executions)

        summary = self._analytics_service.summary(trades)
        performance = self._analytics_service.performance(trades)

        overall_analysis = self._llm_analysis_service.analyse(summary, performance)

        return TradeAnalysisResult(
            summary=summary,
            performance=performance,
            overall_analysis=overall_analysis,
            trades=trades,
        )

    def explain_trade(self, trade_id: UUID) -> IndividualTradeResult | None:
        """
        Explain a specific trade by ID.

        Args:
            trade_id: UUID of the trade to explain

        Returns:
            Trade analysis with explanation, or None if trade not found
        """
        trades = self.get_trades()

        trade = next((t for t in trades if t.id == trade_id), None)

        if trade is None:
            return None

        explanation = self._trade_explanation_service.explain_trade(trade)

        entry_execution = trade.executions[0]
        exit_execution = trade.executions[-1]
        pnl = (exit_execution.price - entry_execution.price) * trade.quantity

        return IndividualTradeResult(
            trade=trade,
            explanation=explanation,
            pnl=pnl,
        )

    def explain_all_trades(self) -> list[IndividualTradeResult]:
        """
        Generate explanations for all reconstructed trades.

        Returns:
            List of trade analyses with explanations
        """
        executions = self._repository.list_executions()
        trades = self._reconstruction_service.reconstruct(executions)

        results: list[IndividualTradeResult] = []

        for trade in trades:
            explanation = self._trade_explanation_service.explain_trade(trade)

            entry_execution = trade.executions[0]
            exit_execution = trade.executions[-1]
            pnl = (exit_execution.price - entry_execution.price) * trade.quantity

            results.append(
                IndividualTradeResult(
                    trade=trade,
                    explanation=explanation,
                    pnl=pnl,
                )
            )

        return results

    def get_trades(self) -> list[Trade]:
        """
        Get all reconstructed trades.

        Returns:
            List of all trades
        """
        executions = self._repository.list_executions()
        return self._reconstruction_service.reconstruct(executions)

    def reverify_trades(self) -> ReverificationReport:
        """
        Verify reconstruction determinism by replaying executions.

        Runs the reconstruction pipeline twice on the same persisted
        executions and compares trade IDs, quantities, prices, and P&L.

        Returns:
            A report indicating whether all trades are consistent across runs.
        """
        executions = self._repository.list_executions()
        return self._reverification_service.verify(executions)
