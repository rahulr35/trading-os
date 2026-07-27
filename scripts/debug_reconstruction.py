"""
Debug script to understand why trades aren't being reconstructed.
"""

from collections import Counter
from trading_os.app.bootstrap import bootstrap
from trading_os.persistence.trade_repository import TradeRepository


def main():
    print("=" * 80)
    print("Trade Reconstruction Debug")
    print("=" * 80)
    print()

    bootstrap()

    repository = TradeRepository()
    executions = repository.list_executions()

    print(f"Total executions: {len(executions)}")
    print()

    if len(executions) == 0:
        print("No executions found in database.")
        return

    # Group by instrument
    by_instrument = {}
    for exec in executions:
        symbol = exec.instrument.symbol.value
        if symbol not in by_instrument:
            by_instrument[symbol] = []
        by_instrument[symbol].append(exec)

    print(f"Instruments traded: {len(by_instrument)}")
    print()

    # Analyze each instrument
    for symbol, symbol_execs in sorted(by_instrument.items(), key=lambda x: len(x[1]), reverse=True):
        print(f"Symbol: {symbol}")
        print(f"  Total executions: {len(symbol_execs)}")

        # Group by side
        buys = [e for e in symbol_execs if e.side.value == "BUY"]
        sells = [e for e in symbol_execs if e.side.value == "SELL"]

        print(f"  BUY: {len(buys)}, SELL: {len(sells)}")

        # Check quantities
        buy_quantities = Counter(e.quantity for e in buys)
        sell_quantities = Counter(e.quantity for e in sells)

        print(f"  Buy quantities: {dict(buy_quantities)}")
        print(f"  Sell quantities: {dict(sell_quantities)}")

        # Try to match pairs
        matched_pairs = 0
        for buy_exec in buys:
            for sell_exec in sells:
                if buy_exec.quantity == sell_exec.quantity and buy_exec.executed_at < sell_exec.executed_at:
                    matched_pairs += 1
                    break

        print(f"  Potential matching pairs: {matched_pairs}")
        print()

    print("-" * 80)
    print("Current reconstruction logic limitations:")
    print("  - Only handles exactly 2 executions total")
    print("  - Requires matching quantities")
    print("  - Requires same instrument")
    print()
    print("Recommendation: Enhance TradeReconstructionService to handle:")
    print("  - Multiple executions per instrument")
    print("  - Group by instrument and pair buy/sell executions")
    print("=" * 80)


if __name__ == "__main__":
    main()
