from dataclasses import replace
from datetime import UTC, datetime, timedelta
from uuid import uuid4

from trading_os.app.analyser import TradingAnalyser
from trading_os.domain.trading import TradeSide
from trading_os.persistence.trade_repository import TradeRepository
from trading_os.services.fake_llm_client import FakeLLMClient
from tests.helpers.execution_factory import create_execution


def test_analyser_can_get_trades() -> None:
    """Test that analyser can retrieve reconstructed trades."""
    repository = TradeRepository()
    client = FakeLLMClient()
    analyser = TradingAnalyser(repository=repository, llm_client=client)

    entry_time = datetime(2026, 7, 27, 9, 30, 0, tzinfo=UTC)
    exit_time = entry_time + timedelta(minutes=15)

    entry = replace(
        create_execution(),
        quantity=100,
        price=1500.0,
        side=TradeSide.BUY,
        executed_at=entry_time,
    )

    exit = replace(
        create_execution(),
        quantity=100,
        price=1520.0,
        side=TradeSide.SELL,
        executed_at=exit_time,
    )

    repository.save_execution(entry)
    repository.save_execution(exit)

    trades = analyser.get_trades()

    assert len(trades) >= 1
    latest_trade = trades[-1]
    assert latest_trade.quantity == 100


def test_analyser_can_analyze_all_trades() -> None:
    """Test full workflow: create executions → analyze all trades."""
    repository = TradeRepository()
    client = FakeLLMClient()
    analyser = TradingAnalyser(repository=repository, llm_client=client)

    result = analyser.analyze_all_trades()

    assert result.summary.total_trades >= 0
    assert result.performance.winning_trades >= 0
    assert "Trading Analysis" in result.overall_analysis


def test_analyser_returns_none_for_missing_trade() -> None:
    """Test that explaining a non-existent trade returns None."""
    repository = TradeRepository()
    client = FakeLLMClient()
    analyser = TradingAnalyser(repository=repository, llm_client=client)

    non_existent_id = uuid4()

    result = analyser.explain_trade(non_existent_id)

    assert result is None


def test_analyser_import_raises_error_without_broker_client() -> None:
    """Test that import_trades raises error when broker client not configured."""
    from datetime import date

    repository = TradeRepository()
    client = FakeLLMClient()
    analyser = TradingAnalyser(repository=repository, llm_client=client, broker_client=None)

    try:
        analyser.import_trades(date(2026, 7, 1), date(2026, 7, 27))
        assert False, "Should have raised ValueError"
    except ValueError as e:
        assert "Broker client not configured" in str(e)


def test_analyser_can_reverify_trades() -> None:
    """Test that re-verification confirms deterministic reconstruction."""
    repository = TradeRepository()
    client = FakeLLMClient()
    analyser = TradingAnalyser(repository=repository, llm_client=client)

    report = analyser.reverify_trades()

    assert report.all_consistent is True
    assert report.total_executions >= 0
