from datetime import timedelta
from dataclasses import replace

from tests.helpers.execution_factory import create_execution
from trading_os.domain.market.exchange import Exchange
from trading_os.domain.market.instrument import Instrument
from trading_os.domain.market.market_symbol import MarketSymbol
from trading_os.domain.trading.execution_grouper import ExecutionGrouper


def test_groups_executions_by_instrument() -> None:
    infy_buy = create_execution()

    infy_sell = replace(
        infy_buy,
        exchange_trade_id="trade-2",
    )

    tcs_buy = replace(
        create_execution(),
        instrument=Instrument(
            symbol=MarketSymbol("TCS"),
            exchange=Exchange.NSE_EQ,
        ),
    )

    grouped = ExecutionGrouper().group_by_instrument(
        [
            infy_buy,
            infy_sell,
            tcs_buy,
        ]
    )

    assert len(grouped) == 2

    assert len(grouped[infy_buy.instrument]) == 2
    assert len(grouped[tcs_buy.instrument]) == 1


def test_groups_are_sorted_by_execution_time() -> None:
    first = create_execution()

    second = replace(
        first,
        exchange_trade_id="trade-2",
        executed_at=first.executed_at + timedelta(minutes=5),
    )

    third = replace(
        first,
        exchange_trade_id="trade-3",
        executed_at=first.executed_at + timedelta(minutes=2),
    )

    grouped = ExecutionGrouper().group_by_instrument(
        [
            second,
            first,
            third,
        ]
    )

    executions = grouped[first.instrument]

    assert executions == [
        first,
        third,
        second,
    ]
