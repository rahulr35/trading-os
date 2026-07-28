from dataclasses import dataclass
from datetime import datetime
from uuid import UUID, uuid4, uuid5
import hashlib

from trading_os.domain.market.instrument import Instrument
from trading_os.domain.trading.trade_execution import TradeExecution
from trading_os.domain.trading.trade_side import TradeSide

# Namespace for generating deterministic trade IDs
TRADE_NAMESPACE = UUID('8b8e8c3e-5f7a-4b2c-9f1a-2b3c4d5e6f7a')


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
    # TODO:
    # Quantity is currently taken from the entry execution.
    # Once position-based reconstruction is implemented,
    # the reconstructed position should provide the trade quantity.
    def from_executions(
        cls,
        executions: list[TradeExecution],
    ) -> "Trade":
        if not executions:
            raise ValueError("Trade requires at least one execution.")

        entry = executions[0]
        exit = executions[-1]

        # Generate a deterministic ID based on the sorted execution IDs
        # This ensures that the same set of executions always produces the same trade ID
        execution_id_strings = sorted([str(e.id.value) for e in executions])
        combined_id = "|".join(execution_id_strings)
        # Use a fixed namespace for trade IDs (using a random UUID as namespace)
        trade_id = uuid5(TRADE_NAMESPACE, combined_id)

        return cls(
            id=trade_id,
            instrument=entry.instrument,
            side=entry.side,
            quantity=entry.quantity,
            entry_time=entry.executed_at,
            exit_time=exit.executed_at,
            executions=tuple(executions),
        )
