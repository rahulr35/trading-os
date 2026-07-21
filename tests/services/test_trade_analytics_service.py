from dataclasses import replace

from tests.helpers.trade_factory import create_trade
from trading_os.domain.market.market_symbol import MarketSymbol
from trading_os.services.trade_analytics_service import (
    TradeAnalyticsService,
)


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
