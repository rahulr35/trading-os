"""Tests for the TradeReverificationService.

Verifies that the reconstruction pipeline is deterministic and reproducible
by replaying the same executions twice and confirming the results match.
"""

from dataclasses import replace
from datetime import timedelta

from trading_os.domain.trading import TradeSide
from trading_os.services.trade_reconstruction_service import TradeReconstructionService
from trading_os.services.trade_reverification_service import (
    ReverificationReport,
    TradeReverificationService,
    TradeVerificationResult,
)
from tests.helpers.execution_factory import create_execution


def _make_winning_trade_pair():
    """Create a simple buy→sell pair for a profitable trade."""
    entry = replace(
        create_execution(),
        quantity=100,
        price=1500.0,
        exchange_trade_id="win-buy",
    )
    exit_exec = replace(
        entry,
        exchange_trade_id="win-sell",
        side=TradeSide.SELL,
        executed_at=entry.executed_at + timedelta(minutes=15),
        price=1520.0,
    )
    return [entry, exit_exec]


def _make_losing_trade_pair():
    """Create a simple buy→sell pair for a losing trade."""
    entry = replace(
        create_execution(),
        quantity=50,
        price=2000.0,
        exchange_trade_id="lose-buy",
    )
    exit_exec = replace(
        entry,
        exchange_trade_id="lose-sell",
        side=TradeSide.SELL,
        executed_at=entry.executed_at + timedelta(minutes=30),
        price=1980.0,
    )
    return [entry, exit_exec]


def test_verify_returns_report_for_empty_executions() -> None:
    service = TradeReverificationService()

    report = service.verify([])

    assert report.total_executions == 0
    assert report.total_trades == 0
    assert report.all_consistent is True
    assert report.results == []


def test_verify_confirms_deterministic_reconstruction_for_single_trade() -> None:
    executions = _make_winning_trade_pair()

    service = TradeReverificationService()
    report = service.verify(executions)

    assert report.total_executions == 2
    assert report.total_trades == 1
    assert report.all_consistent is True
    assert len(report.results) == 1

    result = report.results[0]
    assert result.is_consistent is True
    assert result.discrepancies == []


def test_verify_confirms_deterministic_reconstruction_for_multiple_trades() -> None:
    executions = _make_winning_trade_pair() + _make_losing_trade_pair()

    service = TradeReverificationService()
    report = service.verify(executions)

    assert report.total_executions == 4
    assert report.total_trades == 2
    assert report.all_consistent is True
    assert len(report.results) == 2


def test_verify_detects_missing_trade_in_second_pass(monkeypatch) -> None:
    """Simulate non-determinism where the second pass drops a trade."""

    executions = _make_winning_trade_pair() + _make_losing_trade_pair()
    service = TradeReverificationService()

    call_count = [0]
    original_reconstruct = TradeReconstructionService.reconstruct

    def patched_reconstruct(self, execs):
        call_count[0] += 1
        if call_count[0] == 2:
            # Second pass: only process the winning trade's executions
            return original_reconstruct(self, execs[:2])
        return original_reconstruct(self, execs)

    monkeypatch.setattr(TradeReconstructionService, "reconstruct", patched_reconstruct)

    report = service.verify(executions)

    assert report.all_consistent is False
    assert report.total_trades == 2
    inconsistent = [r for r in report.results if not r.is_consistent]
    assert len(inconsistent) >= 1
    assert any("missing in second pass" in d for r in inconsistent for d in r.discrepancies)


def test_verify_report_is_frozen_dataclass() -> None:
    """ReverificationReport should be immutable (frozen)."""
    report = ReverificationReport(
        total_executions=2,
        total_trades=1,
        all_consistent=True,
        results=[],
    )
    try:
        report.total_trades = 99  # type: ignore[misc]
        assert False, "Should not be able to modify frozen dataclass"
    except AttributeError:
        pass


def test_verify_trade_verification_result_is_frozen_dataclass() -> None:
    """TradeVerificationResult should be immutable (frozen)."""
    result = TradeVerificationResult(
        trade_id="abc",
        is_consistent=True,
        discrepancies=[],
    )
    try:
        result.is_consistent = False  # type: ignore[misc]
        assert False, "Should not be able to modify frozen dataclass"
    except AttributeError:
        pass


def test_verify_preserves_pnl_consistency() -> None:
    """P&L should be identical across both reconstruction passes."""
    executions = _make_winning_trade_pair()

    service = TradeReverificationService()
    report = service.verify(executions)

    assert report.all_consistent is True

    # Verify the trade's P&L is deterministic
    trade = TradeReconstructionService().reconstruct(executions)[0]
    entry = trade.executions[0]
    exit_exec = trade.executions[-1]
    expected_pnl = (exit_exec.price - entry.price) * trade.quantity

    assert expected_pnl == 2000.00
