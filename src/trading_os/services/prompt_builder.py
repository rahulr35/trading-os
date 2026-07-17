from trading_os.services.trade_analytics_service import TradingSummary


class PromptBuilder:
    """Builds prompts for trade analysis."""

    @staticmethod
    def build(
        summary: TradingSummary,
    ) -> str:
        return f"""
You are an experienced trading coach.

Analyse the following trading statistics.

Only use the supplied information.
Do not invent facts.
Do not speculate.

Trading Summary

Total Trades: {summary.total_trades}

Average Holding Time:
{summary.average_holding_minutes:.2f} minutes

Symbols Traded:
{summary.symbols}

Provide:

1. Overall assessment
2. Behavioural observations
3. Recurring mistakes
4. Three concrete improvements
""".strip()
