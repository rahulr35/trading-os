"""Command-line interface entry point.

Construction of dependencies is delegated to the composition root
(:mod:`trading_os.app.bootstrap`). Each command builds its analyser with the
appropriate LLM client (deterministic/fake for read-only commands, a real
provider for analysis/explanation).
"""

import sys
from datetime import date
from uuid import UUID

from trading_os.app.bootstrap.container import Container, create_container
from trading_os.app.bootstrap.infra import bootstrap
from trading_os.app.bootstrap.providers import create_llm_client
from trading_os.config.settings import settings
from trading_os.services.fake_llm_client import FakeLLMClient


class Cli:
    """Thin command facade over the application container.

    Holds no business logic; each method wires the right dependencies for its
    command and delegates to the :class:`TradingAnalyser`.
    """

    def __init__(self, container: Container) -> None:
        self._container = container

    def health(self) -> None:
        """Check system health."""
        bootstrap()

        print("=" * 38)
        print(settings.app_name)
        print(f"Version      : {settings.version}")
        print(f"Environment  : {settings.environment}")
        print()

        print("[OK] Configuration Loaded")
        print("[OK] Logger Initialized")
        print("[OK] Database Connected")
        print()

        print("System Status : HEALTHY")
        print("=" * 38)

    def import_trades(self, from_date: str, to_date: str) -> None:
        """Import trades from the broker."""
        bootstrap()

        print("=" * 80)
        print("Importing Trades")
        print("=" * 80)

        try:
            from_dt = date.fromisoformat(from_date)
            to_dt = date.fromisoformat(to_date)
        except ValueError as e:
            print(f"Error: Invalid date format. Use YYYY-MM-DD. {e}")
            sys.exit(1)

        print(f"Date Range: {from_dt} to {to_dt}")
        print()

        analyser = self._container.create_analyser(llm_client=FakeLLMClient())

        try:
            count = analyser.import_trades(from_dt, to_dt)
            print(f"[OK] Imported {count} executions")
        except Exception as e:
            print(f"[ERROR] Import failed: {e}")
            sys.exit(1)

    def analyze_trades(self) -> None:
        """Analyze all trades and generate insights."""
        bootstrap()

        print("=" * 80)
        print("Trading Analysis")
        print("=" * 80)
        print()

        analyser = self._container.create_analyser(llm_client=create_llm_client())

        print("Loading and reconstructing trades...")
        result = analyser.analyze_all_trades()

        print(f"[OK] Analyzed {result.summary.total_trades} trades")
        print()

        print("-" * 80)
        print("Trading Summary")
        print("-" * 80)
        print(f"Total Trades        : {result.summary.total_trades}")
        print(f"Total Quantity      : {result.summary.total_quantity}")
        print(f"Most Traded Symbol  : {result.summary.most_traded_symbol or 'N/A'}")
        print(f"Avg Holding Time    : {result.summary.average_holding_minutes:.1f} minutes")
        print()

        print("-" * 80)
        print("Performance")
        print("-" * 80)
        print(f"Winning Trades : {result.performance.winning_trades}")
        print(f"Losing Trades  : {result.performance.losing_trades}")
        print(f"Win Rate       : {result.performance.win_rate:.1f}%")
        print(f"Gross Profit   : {result.performance.gross_profit:.2f}")
        print(f"Gross Loss     : {result.performance.gross_loss:.2f}")
        print(f"Net Profit     : {result.performance.net_profit:.2f}")
        print()

        print("-" * 80)
        print("AI Analysis")
        print("-" * 80)
        print(result.overall_analysis)
        print()

    def explain_trade(self, trade_id: str) -> None:
        """Explain a specific trade by ID."""
        bootstrap()

        print("=" * 80)
        print("Trade Explanation")
        print("=" * 80)
        print()

        try:
            uuid = UUID(trade_id)
        except ValueError:
            print("Error: Invalid trade ID format. Expected UUID.")
            sys.exit(1)

        analyser = self._container.create_analyser(llm_client=create_llm_client())

        result = analyser.explain_trade(uuid)

        if result is None:
            print(f"Error: Trade with ID {trade_id} not found.")
            sys.exit(1)

        trade = result.trade
        entry = trade.executions[0]
        exit_exec = trade.executions[-1]

        print("-" * 80)
        print("Trade Details")
        print("-" * 80)
        print(f"Trade ID    : {trade.id}")
        print(f"Instrument  : {trade.instrument.symbol.value}")
        print(f"Exchange    : {trade.instrument.exchange.value}")
        print(f"Side        : {trade.side.value}")
        print(f"Quantity    : {trade.quantity}")
        print()
        print(f"Entry Price : {entry.price:.2f}")
        print(f"Entry Time  : {trade.entry_time.strftime('%Y-%m-%d %H:%M:%S')}")
        print()
        print(f"Exit Price  : {exit_exec.price:.2f}")
        print(f"Exit Time   : {trade.exit_time.strftime('%Y-%m-%d %H:%M:%S')}")
        print()
        duration = trade.exit_time - trade.entry_time
        print(f"Duration    : {duration.total_seconds() / 60:.1f} minutes")
        print(f"P&L         : {result.pnl:.2f} ({'PROFIT' if result.pnl > 0 else 'LOSS'})")
        print()

        print("-" * 80)
        print("AI Explanation")
        print("-" * 80)
        print(result.explanation)
        print()

    def list_trades(self) -> None:
        """List all reconstructed trades."""
        bootstrap()

        print("=" * 80)
        print("All Trades")
        print("=" * 80)
        print()

        analyser = self._container.create_analyser(llm_client=FakeLLMClient())

        trades = analyser.get_trades()

        if len(trades) == 0:
            print("No trades found.")
            return

        print(f"Found {len(trades)} reconstructed trades:")
        print()

        for i, trade in enumerate(trades[:20], 1):  # Show first 20
            entry = trade.executions[0]
            exit_exec = trade.executions[-1]
            pnl = (exit_exec.price - entry.price) * trade.quantity
            outcome = "WIN" if pnl > 0 else "LOSS"

            print(
                f"{i:3}. {trade.instrument.symbol.value:30} | "
                f"{trade.side.value:4} {trade.quantity:4} | "
                f"P&L: {pnl:10.2f} | {outcome}"
            )

        if len(trades) > 20:
            print(f"\n... and {len(trades) - 20} more trades")

        print()
        print("Use 'explain-trade <trade-id>' to get detailed analysis of a trade")

    def reverify_trades(self) -> None:
        """Re-verify that trade reconstruction is deterministic."""
        bootstrap()

        print("=" * 80)
        print("Trade Re-verification")
        print("=" * 80)
        print()

        analyser = self._container.create_analyser(llm_client=FakeLLMClient())

        print("Replaying reconstruction on persisted executions...")
        report = analyser.reverify_trades()

        print(
            f"[OK] Verified {report.total_trades} trades from {report.total_executions} executions"
        )
        print()

        if report.all_consistent:
            print("[PASS] All trades are consistent across reconstruction passes")
            print("       Reconstruction is deterministic and reproducible.")
        else:
            print("[FAIL] Inconsistencies detected:")
            for result in report.results:
                if not result.is_consistent:
                    print(f"  Trade {result.trade_id}:")
                    for d in result.discrepancies:
                        print(f"    - {d}")
            sys.exit(1)

        print()
        if report.results:
            print("Per-trade results:")
            for result in report.results:
                status = "PASS" if result.is_consistent else "FAIL"
                print(f"  [{status}] Trade {result.trade_id}")

        print()
        print("=" * 80)


# Backwards-compatible entry points for callers/tests that invoke commands
# directly. New code should prefer ``create_container().cli().<command>()``.
def cmd_health() -> None:
    """Check system health (delegates to the composition root)."""
    create_container().cli().health()


def run() -> None:
    """Main CLI entry point."""
    import argparse

    parser = argparse.ArgumentParser(
        prog="trading-os",
        description="Evidence-driven trading intelligence system",
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # health command
    subparsers.add_parser("health", help="Check system health")

    # import-trades command
    import_parser = subparsers.add_parser("import-trades", help="Import trades from broker")
    import_parser.add_argument("from_date", help="Start date (YYYY-MM-DD)")
    import_parser.add_argument("to_date", help="End date (YYYY-MM-DD)")

    # analyze-trades command
    subparsers.add_parser("analyze-trades", help="Analyze all trades")

    # explain-trade command
    explain_parser = subparsers.add_parser("explain-trade", help="Explain a specific trade")
    explain_parser.add_argument("trade_id", help="Trade UUID")

    # list-trades command
    subparsers.add_parser("list-trades", help="List all trades")

    # reverify-trades command
    subparsers.add_parser("reverify-trades", help="Verify reconstruction determinism")

    args = parser.parse_args()

    container = create_container()
    cli = container.cli()

    if args.command == "health":
        cli.health()
    elif args.command == "import-trades":
        cli.import_trades(args.from_date, args.to_date)
    elif args.command == "analyze-trades":
        cli.analyze_trades()
    elif args.command == "explain-trade":
        cli.explain_trade(args.trade_id)
    elif args.command == "list-trades":
        cli.list_trades()
    elif args.command == "reverify-trades":
        cli.reverify_trades()
    else:
        parser.print_help()
