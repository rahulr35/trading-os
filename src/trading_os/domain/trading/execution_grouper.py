

from collections import defaultdict

from trading_os.domain.market.instrument import Instrument
from trading_os.domain.trading.trade_execution import TradeExecution


class ExecutionGrouper:

    @staticmethod
    def group_by_instrument(
        executions: list[TradeExecution],
    ) -> dict[Instrument, list[TradeExecution]]:

        grouped: dict[Instrument, list[TradeExecution]] = defaultdict(list)

        for execution in executions:
            grouped[execution.instrument].append(execution)

        for values in grouped.values():
            values.sort(
                key=lambda execution: execution.executed_at,
            )

        return dict(grouped)