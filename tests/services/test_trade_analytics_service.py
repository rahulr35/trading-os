from tests.persistence.test_trade_repositary import create_trade
from trading_os.services.trade_analytics_service import (
    TradeAnalyticsService,
)


def test_summary_returns_basic_statistics() -> None:
    trades = [
        create_trade(symbol="INFY"),
        create_trade(symbol="INFY"),
        create_trade(symbol="TCS"),
    ]

    summary = TradeAnalyticsService.summary(trades)

    assert summary.total_trades == 3
    assert summary.symbols == {
        "INFY": 2,
        "TCS": 1,
    }
