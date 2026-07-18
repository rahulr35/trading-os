from unittest.mock import MagicMock

from trading_os.services.llm_analysis_service import (
    LLMAnalysisService,
)
from trading_os.services.trade_analytics_service import TradingSummary


def test_analysis_calls_client() -> None:
    client = MagicMock()

    client.generate.return_value = "analysis"

    service = LLMAnalysisService(client)

    summary = TradingSummary(
        total_trades=5,
        symbols={},
        average_holding_minutes=10,
        most_traded_symbol="INFY",
        total_quantity=4576,
    )

    result = service.analyse(summary)

    client.generate.assert_called_once()

    assert result == "analysis"
