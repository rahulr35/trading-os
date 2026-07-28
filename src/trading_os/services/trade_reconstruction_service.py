from trading_os.domain.trading.position_reconstruction import PositionReconstructor
from trading_os.domain.trading.trade import Trade
from trading_os.domain.trading.trade_execution import TradeExecution


class TradeReconstructionService:
    """
    Reconstructs completed trades from broker executions.

    Algorithm:
        1. Group executions by instrument
        2. For each instrument, match buy/sell pairs by quantity
        3. Match chronologically (first buy with first sell of matching quantity)
        4. Create trades from matched pairs

    Current limitations:
        - Only handles simple round-trip trades (1 buy + 1 sell)
        - Does not support scaling in/out
        - Does not handle position-based reconstruction

    Future enhancements:
        - Support scaling in/out
        - Position-based reconstruction
        - Handle partial fills
    """

    def reconstruct(
        self,
        executions: list[TradeExecution],
    ) -> list[Trade]:
        """
        Reconstruct trades from executions.

        Args:
            executions: List of all executions

        Returns:
            List of reconstructed trades
        """
        # Group executions by instrument
        by_instrument: dict[str, list[TradeExecution]] = {}

        for execution in executions:
            key = f"{execution.instrument.symbol.value}|{execution.instrument.exchange.value}"
            if key not in by_instrument:
                by_instrument[key] = []
            by_instrument[key].append(execution)

        # Reconstruct trades for each instrument
        trades: list[Trade] = []

        for instrument_execs in by_instrument.values():
            trades.extend(self._reconstruct_for_instrument(instrument_execs))

        return trades

    def _reconstruct_for_instrument(
        self,
        executions: list[TradeExecution],
    ) -> list[Trade]:
        """
        Reconstruct completed trades for a single instrument.

        The reconstruction works from net position changes rather than pairing
        individual buys and sells directly.
        """
        positions = PositionReconstructor.reconstruct(executions)
        return [Trade.from_position(position) for position in positions]
