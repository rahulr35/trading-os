from datetime import UTC, datetime, timedelta

from trading_os.domain.market.exchange import Exchange
from trading_os.domain.market.instrument import Instrument
from trading_os.domain.market.market_symbol import MarketSymbol
from trading_os.domain.trading.position_reconstruction import PositionReconstructor
from trading_os.domain.trading.trade_execution import TradeExecution
from trading_os.domain.trading.trade_side import TradeSide


def create_execution(quantity: int, executed_at: datetime, side: TradeSide) -> TradeExecution:
    return TradeExecution(
        order_id="order-1",
        exchange_order_id="exchange-order-1",
        exchange_trade_id=f"{quantity}-{side.value}",
        instrument=Instrument(symbol=MarketSymbol("INFY"), exchange=Exchange.NSE_EQ),
        side=side,
        quantity=quantity,
        price=100.0,
        executed_at=executed_at,
    )


def test_reconstructs_completed_position_from_multiple_entries_and_a_close() -> None:
    entry = create_execution(100, datetime(2026, 7, 28, 9, 0, 0, tzinfo=UTC), TradeSide.BUY)
    scale_in = create_execution(50, entry.executed_at + timedelta(minutes=5), TradeSide.BUY)
    exit = create_execution(150, entry.executed_at + timedelta(minutes=10), TradeSide.SELL)

    positions = PositionReconstructor.reconstruct([entry, scale_in, exit])

    assert len(positions) == 1

    position = positions[0]
    assert position.quantity == 150
    assert position.entry_time == entry.executed_at
    assert position.exit_time == exit.executed_at
    assert len(position.executions) == 3


def test_reconstructs_partial_exit_as_a_completed_position_and_keeps_the_remainder_open() -> None:
    entry = create_execution(100, datetime(2026, 7, 28, 9, 0, 0, tzinfo=UTC), TradeSide.BUY)
    partial_exit = create_execution(40, entry.executed_at + timedelta(minutes=5), TradeSide.SELL)
    later_close = create_execution(60, entry.executed_at + timedelta(minutes=10), TradeSide.SELL)

    positions = PositionReconstructor.reconstruct([entry, partial_exit, later_close])

    assert len(positions) == 2

    first_position, second_position = positions
    assert first_position.quantity == 40
    assert first_position.exit_time == partial_exit.executed_at
    assert second_position.quantity == 60
    assert second_position.exit_time == later_close.executed_at


def test_reconstructs_reopen_as_a_new_position_after_a_full_close() -> None:
    first_entry = create_execution(100, datetime(2026, 7, 28, 9, 0, 0, tzinfo=UTC), TradeSide.BUY)
    first_exit = create_execution(
        100, first_entry.executed_at + timedelta(minutes=5), TradeSide.SELL
    )
    second_entry = create_execution(
        100, first_exit.executed_at + timedelta(minutes=5), TradeSide.BUY
    )
    second_exit = create_execution(
        100, second_entry.executed_at + timedelta(minutes=10), TradeSide.SELL
    )

    positions = PositionReconstructor.reconstruct(
        [first_entry, first_exit, second_entry, second_exit]
    )

    assert len(positions) == 2
    assert [position.quantity for position in positions] == [100, 100]
