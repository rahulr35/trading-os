from trading_os.domain.analytics.performance_summary import PerformanceSummary
from trading_os.services.trade_analytics_service import TradingSummary


class PromptBuilder:
    @staticmethod
    def build(
        summary: TradingSummary,
        performance: PerformanceSummary,
    ) -> str:
        return f"""
Trading Summary

Total Trades: {summary.total_trades}
Total Quantity: {summary.total_quantity}
Most Traded Symbol: {summary.most_traded_symbol}
Average Holding Time: {summary.average_holding_minutes:.2f} minutes

Performance

Winning Trades: {performance.winning_trades}
Losing Trades: {performance.losing_trades}
Win Rate: {performance.win_rate:.2f}%
Gross Profit: {performance.gross_profit:.2f}
Gross Loss: {performance.gross_loss:.2f}
Net Profit: {performance.net_profit:.2f}

Please analyze this trader's behaviour.

Identify:
- Strengths
- Weaknesses
- Risk management issues
- Possible improvements
""".strip()
