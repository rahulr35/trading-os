import os
import sys
from datetime import date
from uuid import UUID

from trading_os.app.analyser import TradingAnalyser
from trading_os.app.bootstrap import bootstrap
from trading_os.config.settings import settings
from trading_os.persistence.trade_repository import TradeRepository
from trading_os.providers.broker.dhan.client import DhanClient
from trading_os.services.fake_llm_client import FakeLLMClient
from trading_os.services.llm_client import LLMClient


def create_llm_client() -> LLMClient:
    """Select the best available LLM provider.

    Preference order: Gemini -> OpenAI -> Poolside -> Fake (for testing).
    """
    if os.environ.get("GEMINI_API_KEY"):
        from trading_os.providers.llm.gemini_client import GeminiClient

        return GeminiClient(model=os.environ.get("GEMINI_MODEL", "gemini-2.0-flash"))

    if os.environ.get("OPENAI_API_KEY"):
        from trading_os.providers.llm.openai_client import OpenAIClient

        return OpenAIClient(model=os.environ.get("OPENAI_MODEL", "gpt-4o-mini"))

    if os.environ.get("POOLSIDE_API_KEY"):
        from trading_os.providers.llm.poolside_client import PoolsideClient

        return PoolsideClient(model=os.environ.get("POOLSIDE_MODEL", "poolside/laguna-s-2.1"))

    return FakeLLMClient()


def cmd_health() -> None:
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


def cmd_import_trades(from_date: str, to_date: str) -> None:
    """Import trades from broker."""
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

    repository = TradeRepository()
    broker_client = DhanClient()
    fake_client = FakeLLMClient()

    analyser = TradingAnalyser(
        repository=repository,
        llm_client=fake_client,
        broker_client=broker_client,
    )

    try:
        count = analyser.import_trades(from_dt, to_dt)
        print(f"[OK] Imported {count} executions")
    except Exception as e:
        print(f"[ERROR] Import failed: {e}")
        sys.exit(1)


def cmd_analyze_trades() -> None:
    """Analyze all trades and generate insights."""
    bootstrap()

    print("=" * 80)
    print("Trading Analysis")
    print("=" * 80)
    print()

    repository = TradeRepository()
    llm_client = create_llm_client()

    analyser = TradingAnalyser(repository=repository, llm_client=llm_client)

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


def cmd_explain_trade(trade_id: str) -> None:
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

    repository = TradeRepository()
    llm_client = create_llm_client()

    analyser = TradingAnalyser(repository=repository, llm_client=llm_client)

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


def cmd_list_trades() -> None:
    """List all reconstructed trades."""
    bootstrap()

    print("=" * 80)
    print("All Trades")
    print("=" * 80)
    print()

    repository = TradeRepository()
    fake_client = FakeLLMClient()

    analyser = TradingAnalyser(repository=repository, llm_client=fake_client)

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


def cmd_reverify_trades() -> None:
    """Re-verify that trade reconstruction is deterministic."""
    bootstrap()

    print("=" * 80)
    print("Trade Re-verification")
    print("=" * 80)
    print()

    repository = TradeRepository()
    fake_client = FakeLLMClient()
    analyser = TradingAnalyser(repository=repository, llm_client=fake_client)

    print("Replaying reconstruction on persisted executions...")
    report = analyser.reverify_trades()

    print(f"[OK] Verified {report.total_trades} trades from {report.total_executions} executions")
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

    if args.command == "health":
        cmd_health()
    elif args.command == "import-trades":
        cmd_import_trades(args.from_date, args.to_date)
    elif args.command == "analyze-trades":
        cmd_analyze_trades()
    elif args.command == "explain-trade":
        cmd_explain_trade(args.trade_id)
    elif args.command == "list-trades":
        cmd_list_trades()
    elif args.command == "reverify-trades":
        cmd_reverify_trades()
    else:
        parser.print_help()
