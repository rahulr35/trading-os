from tests.helpers.execution_factory import create_execution
from tests.helpers.trade_factory import create_trade
from trading_os.persistence.trade_repository import TradeRepository


def test_save_and_load_trade_execution() -> None:
    repositary = TradeRepository()
    execution = create_execution()
    repositary.save_execution(execution)

    executions = repositary.list_executions()

    assert len(executions) == 1
    assert executions[0] == execution


def test_save_and_load_trade() -> None:
    repository = TradeRepository()
    trade = create_trade()
    repository.save_trade(trade)

    trades = repository.list_trades()

    assert len(trades) == 1

    loaded = trades[0]

    assert loaded.instrument == trade.instrument
    assert loaded.side == trade.side
    assert loaded.quantity == trade.quantity
    assert loaded.entry_time == trade.entry_time
    assert loaded.exit_time == trade.exit_time
