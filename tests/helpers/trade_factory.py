from tests.helpers.execution_factory import create_execution
from trading_os.domain.trading.trade import Trade


def create_trade(symbol: str = "INFY") -> Trade:
    execution = create_execution(symbol)
    return Trade.from_executions([execution])
