from dataclasses import replace
from datetime import timedelta

from tests.helpers.execution_factory import create_execution
from tests.helpers.trade_factory import create_trade
from trading_os.domain.market.market_symbol import MarketSymbol
from trading_os.domain.trading.trade_side import TradeSide
from trading_os.services.trade_analytics_service import (
    TradeAnalyticsService,
)
from trading_os.services.trade_reconstruction_service import TradeReconstructionService


def test_summary_returns_basic_statistics() -> None:
    trade1 = create_trade()
    trade2 = create_trade()
    trade3 = create_trade()
    trade3 = replace(trade3, instrument=replace(trade3.instrument, symbol=MarketSymbol("TCS")))
    trades = [trade1, trade2, trade3]

    summary = TradeAnalyticsService.summary(trades)

    assert summary.total_trades == 3
    assert summary.total_quantity == 30
    assert summary.most_traded_symbol == "INFY"
    assert summary.symbols == {
        "INFY": 2,
        "TCS": 1,
    }

    assert summary.most_traded_symbol == "INFY"
    # assert summary.average_holding_minutes == 20


def test_performance_returns_basic_statistics() -> None:
    # Winning trade
    entry1 = replace(
        create_execution(),
        quantity=10,
        price=100,
    )

    exit1 = replace(
        entry1,
        side=TradeSide.SELL,
        price=120,
        executed_at=entry1.executed_at + timedelta(minutes=10),
    )

    winning_trade = TradeReconstructionService().reconstruct([entry1, exit1])[0]

    # Losing trade
    entry2 = replace(
        create_execution(),
        quantity=10,
        price=120,
    )

    exit2 = replace(
        entry2,
        side=TradeSide.SELL,
        price=100,
        executed_at=entry2.executed_at + timedelta(minutes=5),
    )

    losing_trade = TradeReconstructionService().reconstruct([entry2, exit2])[0]

    summary = TradeAnalyticsService.performance(
        [
            winning_trade,
            losing_trade,
        ]
    )

    assert summary.winning_trades == 1
    assert summary.losing_trades == 1

    assert summary.gross_profit == 200
    assert summary.gross_loss == 200

    assert summary.net_profit == 0

    assert summary.win_rate == 50.0
