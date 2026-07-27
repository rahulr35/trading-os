"""
Test script to verify the MVP implementation with real Ollama LLM.

This script will:
1. Load existing trades from database
2. Use the real Ollama client to generate explanations
3. Display the results
"""

from trading_os.app.analyser import TradingAnalyser
from trading_os.app.bootstrap import bootstrap
from trading_os.persistence.trade_repository import TradeRepository
from trading_os.providers.llm.ollama_client import OllamaClient


def main():
    print("=" * 80)
    print("Trading OS - MVP Verification with Ollama")
    print("=" * 80)
    print()

    # Initialize database
    print("Initializing database...")
    bootstrap()
    print("[OK] Database initialized")
    print()

    # Set up the analyser with real Ollama client
    repository = TradeRepository()
    ollama_client = OllamaClient(model="qwen2.5-coder:7b")  # Using your available model
    analyser = TradingAnalyser(repository=repository, llm_client=ollama_client)

    # Get reconstructed trades
    print("Loading trades from database...")
    trades = analyser.get_trades()
    print(f"[OK] Found {len(trades)} reconstructed trades")
    print()

    if len(trades) == 0:
        print("No trades found in database. Please import some trades first.")
        return

    # Test 1: Explain first trade
    print("-" * 80)
    print("TEST 1: Explaining first trade with Ollama")
    print("-" * 80)
    first_trade = trades[0]
    print(f"Trade ID: {first_trade.id}")
    print(f"Instrument: {first_trade.instrument.symbol.value}")
    print(f"Side: {first_trade.side.value}")
    print(f"Quantity: {first_trade.quantity}")
    print(f"Entry Time: {first_trade.entry_time}")
    print(f"Exit Time: {first_trade.exit_time}")
    print()

    print("Generating explanation with Ollama (this may take a while)...")
    result = analyser.explain_trade(first_trade.id)

    if result:
        print()
        print("Trade Explanation:")
        print("-" * 80)
        print(result.explanation)
        print()
        print(f"P&L: {result.pnl:.2f}")
    else:
        print("Failed to generate explanation")

    print()
    print("-" * 80)
    print("TEST 2: Overall portfolio analysis")
    print("-" * 80)
    print("Generating overall analysis with Ollama...")

    analysis_result = analyser.analyze_all_trades()

    print()
    print("Trading Summary:")
    print(f"  Total Trades: {analysis_result.summary.total_trades}")
    print(f"  Total Quantity: {analysis_result.summary.total_quantity}")
    print(f"  Most Traded Symbol: {analysis_result.summary.most_traded_symbol}")
    print(f"  Average Holding Time: {analysis_result.summary.average_holding_minutes:.2f} minutes")
    print()
    print("Performance:")
    print(f"  Winning Trades: {analysis_result.performance.winning_trades}")
    print(f"  Losing Trades: {analysis_result.performance.losing_trades}")
    print(f"  Win Rate: {analysis_result.performance.win_rate:.2f}%")
    print(f"  Net Profit: {analysis_result.performance.net_profit:.2f}")
    print()
    print("AI Analysis:")
    print("-" * 80)
    print(analysis_result.overall_analysis)
    print()
    print("=" * 80)
    print("Verification Complete!")
    print("=" * 80)


if __name__ == "__main__":
    main()
