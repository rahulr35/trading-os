from datetime import UTC, datetime
from trading_os.domain.trading import TradeExecution, TradeSide
from trading_os.domain.market.instrument import Instrument
from trading_os.domain.market.market_symbol import MarketSymbol
from trading_os.domain.market.exchange import Exchange
from trading_os.services.trade_reconstruction_service import TradeReconstructionService


def create_execution(
    quantity: int, price: float, executed_at: datetime, side: TradeSide
) -> TradeExecution:
    return TradeExecution(
        order_id="order-1",
        exchange_order_id="ex-1",
        exchange_trade_id="et-1",
        instrument=Instrument(symbol=MarketSymbol("INFY"), exchange=Exchange.NSE_EQ),
        side=side,
        quantity=quantity,
        price=price,
        executed_at=executed_at,
    )


def test_trade_id_determinism():
    t1 = datetime(2026, 7, 27, 9, 0, 0, tzinfo=UTC)
    t2 = datetime(2026, 7, 27, 9, 5, 0, tzinfo=UTC)

    entry = create_execution(100, 1000.0, t1, TradeSide.BUY)
    exit = create_execution(100, 1010.0, t2, TradeSide.SELL)

    service = TradeReconstructionService()

    trade_a = service.reconstruct([entry, exit])[0]
    trade_b = service.reconstruct([entry, exit])[0]

    assert trade_a.id == trade_b.id
