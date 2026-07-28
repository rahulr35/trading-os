from trading_os.domain.trading.position_reconstruction import PositionReconstructor
from trading_os.domain.trading.trade import Trade
from trading_os.domain.trading.trade_execution import TradeExecution


class TradeReconstructor:
    """Reconstructs completed trades from chronological executions."""

    @staticmethod
    def reconstruct(
        executions: list[TradeExecution],
    ) -> list[Trade]:
        positions = PositionReconstructor.reconstruct(executions)
        return [Trade.from_position(position) for position in positions]
