from trading_os.domain.analytics.performance_summary import PerformanceSummary
from trading_os.services.prompt_builder import PromptBuilder
from trading_os.services.trade_analytics_service import TradingSummary


def test_build_prompt() -> None:
    summary = TradingSummary(
        total_trades=10,
        total_quantity=100,
        symbols={"INFY": 5},
        most_traded_symbol="INFY",
        average_holding_minutes=15,
    )

    performance = PerformanceSummary(
        winning_trades=6,
        losing_trades=4,
        gross_profit=5000,
        gross_loss=3000,
        net_profit=2000,
        win_rate=60,
    )

    prompt = PromptBuilder.build(summary, performance)

    assert "Trading Summary" in prompt
    assert "Performance" in prompt
    assert "INFY" in prompt
    assert "60.00%" in prompt
    assert "2000.00" in prompt
