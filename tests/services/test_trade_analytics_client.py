from unittest.mock import MagicMock

from trading_os.domain.analytics.performance_summary import PerformanceSummary
from trading_os.services.llm_analysis_service import (
    LLMAnalysisService,
)
from trading_os.services.trade_analytics_service import TradingSummary


def test_analysis_calls_client() -> None:
    client = MagicMock()

    client.generate.return_value = "analysis"

    service = LLMAnalysisService(client)

    summary = TradingSummary(
        total_trades=10,
        symbols={},
        average_holding_minutes=10,
        most_traded_symbol="INFY",
        total_quantity=4576,
    )

    performance = PerformanceSummary(
        winning_trades=6,
        losing_trades=4,
        gross_profit=5000,
        gross_loss=3000,
        net_profit=2000,
        win_rate=60,
    )

    result = service.analyse(summary, performance)

    client.generate.assert_called_once()

    assert result == "analysis"
