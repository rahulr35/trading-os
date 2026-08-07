from dataclasses import replace
from datetime import timedelta

from tests.helpers.execution_factory import create_execution
from trading_os.domain.trading.trade_side import TradeSide
from trading_os.services.trade_reconstruction_service import TradeReconstructionService


def test_empty_execution_list_returns_empty_trade_list() -> None:
    service = TradeReconstructionService()
    trades = service.reconstruct([])
    assert trades == []


def test_reconstruct_single_completed_trade() -> None:
    entry = replace(create_execution(), quantity=100)

    exit = replace(
        entry, side=TradeSide.SELL, executed_at=entry.executed_at + timedelta(minutes=10)
    )

    service = TradeReconstructionService()

    trades = service.reconstruct([entry, exit])

    assert len(trades) == 1

    trade = trades[0]

    assert trade.instrument == entry.instrument
    assert trade.entry_time == entry.executed_at
    assert trade.exit_time == exit.executed_at


def test_reconstructs_position_with_multiple_entries() -> None:
    entry = replace(create_execution(), quantity=100)
    scale_in = replace(entry, quantity=50, executed_at=entry.executed_at + timedelta(minutes=5))
    exit = replace(
        entry,
        side=TradeSide.SELL,
        quantity=150,
        executed_at=entry.executed_at + timedelta(minutes=10),
    )

    service = TradeReconstructionService()

    trades = service.reconstruct([entry, scale_in, exit])

    assert len(trades) == 1

    trade = trades[0]

    assert trade.quantity == 150
    assert trade.entry_time == entry.executed_at
    assert trade.exit_time == exit.executed_at
    assert len(trade.executions) == 3


def test_reconstructs_partial_exit_and_later_close() -> None:
    entry = replace(create_execution(), quantity=100)
    partial_exit = replace(
        entry,
        side=TradeSide.SELL,
        quantity=40,
        executed_at=entry.executed_at + timedelta(minutes=5),
    )
    later_close = replace(
        entry,
        side=TradeSide.SELL,
        quantity=60,
        executed_at=entry.executed_at + timedelta(minutes=10),
    )

    service = TradeReconstructionService()

    trades = service.reconstruct([entry, partial_exit, later_close])

    assert len(trades) == 2
    assert [trade.quantity for trade in trades] == [40, 60]
    assert [trade.exit_time for trade in trades] == [
        partial_exit.executed_at,
        later_close.executed_at,
    ]
