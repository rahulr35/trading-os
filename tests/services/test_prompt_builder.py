from trading_os.services.prompt_builder import PromptBuilder
from trading_os.services.trade_analytics_service import TradingSummary


def test_build_prompt() -> None:
    summary = TradingSummary(
        total_trades=12,
        symbols={
            "INFY": 7,
            "TCS": 5,
        },
        average_holding_minutes=18.5,
        most_traded_symbol="INFY",
        total_quantity=345,
    )

    prompt = PromptBuilder.build(summary)

    assert "Total Trades: 12" in prompt
    assert "INFY" in prompt
    assert "18.50" in prompt
