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
