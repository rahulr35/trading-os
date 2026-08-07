from datetime import datetime

from trading_os.domain.market.instrument import Instrument
from trading_os.domain.trading.position import Position
from trading_os.domain.trading.trade_execution import TradeExecution
from trading_os.domain.trading.trade_side import TradeSide


class PositionReconstructor:
    """Reconstructs completed positions from chronological executions."""

    @staticmethod
    def reconstruct(executions: list[TradeExecution]) -> list[Position]:
        if not executions:
            return []

        ordered_executions = sorted(executions, key=lambda execution: execution.executed_at)

        positions: list[Position] = []

        current_quantity = 0
        current_entries: list[TradeExecution] = []
        current_executions: list[TradeExecution] = []
        current_side: TradeSide | None = None
        current_instrument: Instrument | None = None
        entry_time: datetime | None = None

        for execution in ordered_executions:
            if current_quantity == 0:
                if execution.side == TradeSide.BUY:
                    current_quantity = execution.quantity
                    current_entries = [execution]
                    current_executions = [execution]
                    current_side = execution.side
                    current_instrument = execution.instrument
                    entry_time = execution.executed_at
                continue

            if execution.side == TradeSide.BUY:
                current_quantity += execution.quantity
                current_entries.append(execution)
                current_executions.append(execution)
                continue

            if execution.side == TradeSide.SELL:
                if execution.quantity <= 0:
                    continue

                closed_quantity = min(execution.quantity, current_quantity)
                current_quantity -= closed_quantity

                assert current_instrument is not None
                assert current_side is not None
                assert entry_time is not None

                positions.append(
                    Position(
                        instrument=current_instrument,
                        side=current_side,
                        quantity=closed_quantity,
                        entry_time=entry_time,
                        exit_time=execution.executed_at,
                        entry_executions=tuple(current_entries),
                        exit_executions=(execution,),
                        executions=tuple(current_executions + [execution]),
                    )
                )

                if current_quantity > 0:
                    current_executions = list(current_entries)
                    continue

                current_quantity = 0
                current_entries = []
                current_executions = []
                current_side = None
                current_instrument = None
                entry_time = None

        return positions
