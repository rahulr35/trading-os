from trading_os.domain.trading.trade import Trade
from trading_os.domain.trading.trade_execution import TradeExecution


class TradeReconstructor:
    """Reconstructs trades from chronological executions."""

    @staticmethod
    def reconstruct(
        executions: list[TradeExecution],
    ) -> list[Trade]:
        if not executions:
            return []

        executions = sorted(
            executions,
            key=lambda execution: execution.executed_at,
        )

        trades: list[Trade] = []

        current: list[TradeExecution] = [
            executions[0],
        ]

        for execution in executions[1:]:
            previous = current[-1]

            if execution.instrument == previous.instrument and execution.side == previous.side:
                current.append(execution)
                continue

            trades.append(
                Trade.from_executions(current),
            )

            current = [execution]

        trades.append(
            Trade.from_executions(current),
        )

        return trades    
