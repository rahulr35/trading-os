from trading_os.domain.analytics.performance_summary import PerformanceSummary
from trading_os.domain.trading.trade import Trade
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

    @staticmethod
    def build_trade_explanation(trade: Trade) -> str:
        """
        Build a prompt to explain why a specific trade succeeded or failed.
        """
        entry_execution = trade.executions[0]
        exit_execution = trade.executions[-1]

        pnl = (exit_execution.price - entry_execution.price) * trade.quantity
        outcome = "profit" if pnl > 0 else "loss" if pnl < 0 else "breakeven"

        holding_duration = trade.exit_time - trade.entry_time
        holding_minutes = holding_duration.total_seconds() / 60

        execution_details = "\n".join(
            f"  - {i + 1}. {exec.side.value} {exec.quantity} @ {exec.price:.2f} at {exec.executed_at.strftime('%Y-%m-%d %H:%M:%S')}"
            for i, exec in enumerate(trade.executions)
        )

        return f"""
Analyze this trade and explain why it resulted in a {outcome}.

Trade Details:
- Instrument: {trade.instrument.symbol.value}
- Side: {trade.side.value}
- Quantity: {trade.quantity}
- Entry Time: {trade.entry_time.strftime("%Y-%m-%d %H:%M:%S")}
- Exit Time: {trade.exit_time.strftime("%Y-%m-%d %H:%M:%S")}
- Holding Duration: {holding_minutes:.2f} minutes

Price Action:
- Entry Price: {entry_execution.price:.2f}
- Exit Price: {exit_execution.price:.2f}
- Price Change: {exit_execution.price - entry_execution.price:.2f}
- P&L: {pnl:.2f}

Execution Evidence:
{execution_details}

Question: Why did this trade result in a {outcome}? What factors likely contributed to this outcome?

Please provide:
1. Analysis of the trade outcome
2. Possible market factors that influenced the result
3. What the trader did right or wrong
4. Lessons to learn from this trade
""".strip()
