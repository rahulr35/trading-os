from trading_os.domain.trading.trade import Trade
from trading_os.domain.trading.trade_execution import TradeExecution
from trading_os.domain.trading.trade_side import TradeSide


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
        Reconstruct trades for a single instrument.

        Matches buy/sell pairs chronologically by quantity.
        """
        # Sort by execution time
        sorted_execs = sorted(executions, key=lambda e: e.executed_at)

        # Separate buys and sells
        buys = [e for e in sorted_execs if e.side == TradeSide.BUY]
        sells = [e for e in sorted_execs if e.side == TradeSide.SELL]

        # Track which executions have been matched
        used_buys: set[int] = set()
        used_sells: set[int] = set()

        trades: list[Trade] = []

        # Match each buy with the earliest chronologically matching sell
        for buy_idx, buy_exec in enumerate(buys):
            if buy_idx in used_buys:
                continue

            # Find the first unused sell with matching quantity that comes after this buy
            for sell_idx, sell_exec in enumerate(sells):
                if sell_idx in used_sells:
                    continue

                # Must be chronologically after the buy
                if sell_exec.executed_at <= buy_exec.executed_at:
                    continue

                # Must have matching quantity
                if sell_exec.quantity != buy_exec.quantity:
                    continue

                # Found a match!
                trade = Trade.from_executions([buy_exec, sell_exec])
                trades.append(trade)

                used_buys.add(buy_idx)
                used_sells.add(sell_idx)
                break

        return trades
