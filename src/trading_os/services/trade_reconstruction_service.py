from trading_os.domain.trading.trade import Trade
from trading_os.domain.trading.trade_execution import TradeExecution
from trading_os.domain.trading.trade_side import TradeSide


class TradeReconstructionService:
    """
    Reconstructs completed trades from broker executions.

    Current implementation:
        - Empty scaffold.

    Future versions:
        - Group executions by symbol.
        - Reconstruct completed trades.
        - Support scaling in/out.
        - Later evolve to position-based reconstruction.
    """

    def reconstruct(
        self,
        executions: list[TradeExecution],
    ) -> list[Trade]:

        if len(executions) != 2:
            return []

        entry_execution, exit_execution = sorted(
            executions,
            key=lambda execution: execution.executed_at,
        )

        if entry_execution.side != TradeSide.BUY:
            return []

        if exit_execution.side != TradeSide.SELL:
            return []

        if entry_execution.instrument != exit_execution.instrument:
            return []

        if entry_execution.quantity != exit_execution.quantity:
            return []

        return [Trade.from_executions([entry_execution, exit_execution])]
