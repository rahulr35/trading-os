from collections import Counter, defaultdict
from typing import TypeAlias

from trading_os.domain.trading.trade_execution import TradeExecution
from trading_os.persistence.trade_repository import TradeRepository

ExecutionGroups: TypeAlias = defaultdict[str, list[TradeExecution]]


def main() -> None:
    repository = TradeRepository()
    executions = repository.list_executions()

    print("=" * 80)
    print("Trading OS - Execution Inspector")
    print("=" * 80)

    print(f"Total Executions : {len(executions)}")

    # ------------------------------------------------------------------
    # Order Analysis
    # ------------------------------------------------------------------

    orders: ExecutionGroups = defaultdict(list)
    exchange_orders: ExecutionGroups = defaultdict(list)
    symbols: ExecutionGroups = defaultdict(list)

    for execution in executions:
        orders[execution.order_id].append(execution)
        exchange_orders[execution.exchange_order_id].append(execution)
        symbols[execution.instrument.symbol.value].append(execution)
    
    
    print(f"Unique Order IDs          : {len(orders)}")
    print(f"Unique Exchange Order IDs : {len(exchange_orders)}")

    partial_orders = {
        order_id: values
        for order_id, values in orders.items()
        if len(values) > 1
    }
    print(f"Orders with multiple executions : {len(partial_orders)}")

    if partial_orders:
        max_partial = max(len(v) for v in partial_orders.values())
        print(f"Largest partial fill            : {max_partial} executions")

    # ------------------------------------------------------------------
    # Market Distribution
    # ------------------------------------------------------------------

    print("\nMarket Distribution")
    print("-" * 80)

    market_counts = Counter(
        execution.instrument.exchange.value
        for execution in executions
    )

    for market, count in market_counts.items():
        print(f"{market:<15} {count}")

    # ------------------------------------------------------------------
    # Side Distribution
    # ------------------------------------------------------------------

    print("\nSide Distribution")
    print("-" * 80)

    side_counts = Counter(
        execution.side.value
        for execution in executions
    )

    for side, count in side_counts.items():
        print(f"{side:<10} {count}")

    # ------------------------------------------------------------------
    # Top Symbols
    # ------------------------------------------------------------------

    print("\nTop Symbols")
    print("-" * 80)

    symbol_counts = Counter(
        execution.instrument.symbol.value
        for execution in executions
    )

    for symbol, count in symbol_counts.most_common(20):
        print(f"{symbol:<30} {count}")

    # ------------------------------------------------------------------
    # Timeline
    # ------------------------------------------------------------------

    executions = sorted(
        executions,
        key=lambda execution: execution.executed_at,
    )

    print("\nTimeline")
    print("-" * 80)

    print(f"First Execution : {executions[0].executed_at}")
    print(f"Last Execution  : {executions[-1].executed_at}")

    # ------------------------------------------------------------------
    # Sample Orders
    # ------------------------------------------------------------------

    print("\nSample Orders")
    print("-" * 80)

    for order_id, values in list(orders.items())[:10]:
        print(f"\nOrder : {order_id}")

        for execution in sorted(
            values,
            key=lambda execution: execution.executed_at,
        ):
            print(
                f"  "
                f"{execution.executed_at} | "
                f"{execution.side.value:<4} | "
                f"{execution.quantity:<5} | "
                f"{execution.price:<10} | "
                f"{execution.instrument.symbol.value}"
            )

    print("\nExecution Counts per Order")
    print("-" * 80)

    distribution = Counter(
        len(values)
        for values in orders.values()
    )

    for executions_per_order, count in sorted(distribution.items()):
        print(
            f"{executions_per_order} execution(s) : {count} orders"
        )

    print("\nLast 100 Executions")
    print("-" * 80)

    for execution in executions[-100:]:
        print(
            f"{execution.executed_at} | "
            f"{execution.side.value:<4} | "
            f"{execution.quantity:<5} | "
            f"{execution.price:<10} | "
            f"{execution.instrument.symbol.value}"
        )


if __name__ == "__main__":
    main()