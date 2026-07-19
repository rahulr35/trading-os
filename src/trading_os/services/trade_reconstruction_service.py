from trading_os.domain.trading.trade import Trade
from trading_os.domain.trading.trade_execution import TradeExecution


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
        return []
