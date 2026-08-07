from dataclasses import dataclass
from datetime import datetime
from typing import TYPE_CHECKING
from uuid import UUID, uuid5
import warnings

from trading_os.domain.market.instrument import Instrument
from trading_os.domain.trading.trade_execution import TradeExecution
from trading_os.domain.trading.trade_side import TradeSide

if TYPE_CHECKING:
    from trading_os.domain.trading.position import Position

# Namespace for generating deterministic trade IDs
TRADE_NAMESPACE = UUID("8b8e8c3e-5f7a-4b2c-9f1a-2b3c4d5e6f7a")


@dataclass(frozen=True, slots=True)
class Trade:
    """
    Represents a reconstructed trade.

    A Trade is composed of one or more executions.
    """

    id: UUID

    instrument: Instrument
    side: TradeSide

    quantity: int
    """
    Net position quantity represented by this reconstructed trade.
    This is not the sum of execution quantities.
    """

    entry_time: datetime
    exit_time: datetime

    executions: tuple[TradeExecution, ...]

    @classmethod
    def from_executions(
        cls,
        executions: list[TradeExecution],
    ) -> "Trade":
        """
        Reconstruct a single Trade from executions.

        .. deprecated::
            This is the legacy single-trade reconstruction path. Trading OS now
            reconstructs trades exclusively via position-based reconstruction:
            Evidence (executions) → ``PositionReconstructor`` → ``Position`` →
            ``Trade.from_position``. Use ``TradeReconstructionService`` (or
            ``TradeReconstructor``) instead. This method is retained only for
            backwards compatibility and legacy test coverage.
        """
        warnings.warn(
            "Trade.from_executions is deprecated. Reconstruct via "
            "PositionReconstructor -> Trade.from_position instead.",
            DeprecationWarning,
            stacklevel=2,
        )
        if not executions:
            raise ValueError("Trade requires at least one execution.")

        ordered_executions = sorted(executions, key=lambda execution: execution.executed_at)
        entry = ordered_executions[0]

        running_quantity = 0
        max_quantity = 0
        for execution in ordered_executions:
            if execution.side == TradeSide.BUY:
                running_quantity += execution.quantity
            else:
                running_quantity -= execution.quantity

            max_quantity = max(max_quantity, running_quantity)

        buy_executions = [
            execution for execution in ordered_executions if execution.side == TradeSide.BUY
        ]
        sell_executions = [
            execution for execution in ordered_executions if execution.side == TradeSide.SELL
        ]

        entry_time = buy_executions[0].executed_at if buy_executions else entry.executed_at
        exit_time = (
            sell_executions[-1].executed_at
            if sell_executions
            else ordered_executions[-1].executed_at
        )

        # Generate a deterministic ID based on the sorted execution IDs
        # This ensures that the same set of executions always produces the same trade ID
        execution_id_strings = sorted([str(execution.id.value) for execution in ordered_executions])
        combined_id = "|".join(execution_id_strings)
        trade_id = uuid5(TRADE_NAMESPACE, combined_id)

        quantity = (
            max_quantity
            if max_quantity > 0
            else abs(running_quantity)
            if running_quantity != 0
            else entry.quantity
        )

        return cls(
            id=trade_id,
            instrument=entry.instrument,
            side=entry.side,
            quantity=quantity,
            entry_time=entry_time,
            exit_time=exit_time,
            executions=tuple(ordered_executions),
        )

    @classmethod
    def from_position(cls, position: "Position") -> "Trade":
        execution_id_strings = sorted(
            [str(execution.id.value) for execution in position.executions]
        )
        combined_id = "|".join(execution_id_strings)
        trade_id = uuid5(TRADE_NAMESPACE, combined_id)

        return cls(
            id=trade_id,
            instrument=position.instrument,
            side=position.side,
            quantity=position.quantity,
            entry_time=position.entry_time,
            exit_time=position.exit_time,
            executions=position.executions,
        )
