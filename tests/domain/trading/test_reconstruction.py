# from datetime import UTC, datetime, timedelta

# from trading_os.domain.market.exchange import Exchange
# from trading_os.domain.market.instrument import Instrument
# from trading_os.domain.market.market_symbol import MarketSymbol
# from trading_os.domain.trading import (
#     TradeExecution,
#     TradeReconstructor,
#     TradeSide,
# )


# def execution(
#     *,
#     symbol: str,
#     side: TradeSide,
#     minutes: int,
#     quantity: int,
# ) -> TradeExecution:
#     return TradeExecution(
#         order_id=str(minutes),
#         exchange_order_id=str(minutes),
#         exchange_trade_id=str(minutes),
#         instrument=Instrument(
#             symbol=MarketSymbol(symbol),
#             exchange=Exchange.NSE_EQ,
#         ),
#         side=side,
#         quantity=quantity,
#         price=100.0,
#         executed_at=datetime(2025, 1, 1, tzinfo=UTC) + timedelta(minutes=minutes),
#     )


# def test_empty_execution_list() -> None:
#     assert TradeReconstructor.reconstruct([]) == []


# def test_single_trade() -> None:
#     executions = [
#         execution(
#             symbol="INFY",
#             side=TradeSide.BUY,
#             minutes=0,
#             quantity=10,
#         ),
#         execution(
#             symbol="INFY",
#             side=TradeSide.BUY,
#             minutes=5,
#             quantity=20,
#         ),
#     ]

#     trades = TradeReconstructor.reconstruct(executions)

#     assert len(trades) == 1
#     assert trades[0].quantity == 30


# def test_multiple_trades() -> None:
#     executions = [
#         execution(
#             symbol="INFY",
#             side=TradeSide.BUY,
#             minutes=0,
#             quantity=10,
#         ),
#         execution(
#             symbol="INFY",
#             side=TradeSide.BUY,
#             minutes=5,
#             quantity=20,
#         ),
#         execution(
#             symbol="RELIANCE",
#             side=TradeSide.BUY,
#             minutes=10,
#             quantity=5,
#         ),
#     ]

#     trades = TradeReconstructor.reconstruct(executions)

#     assert len(trades) == 2

#     assert trades[0].quantity == 30
#     assert trades[1].quantity == 5


# def test_sorts_before_reconstruction() -> None:
#     executions = [
#         execution(
#             symbol="INFY",
#             side=TradeSide.BUY,
#             minutes=10,
#             quantity=10,
#         ),
#         execution(
#             symbol="INFY",
#             side=TradeSide.BUY,
#             minutes=0,
#             quantity=20,
#         ),
#     ]

#     trades = TradeReconstructor.reconstruct(executions)

#     assert len(trades) == 1
#     assert trades[0].quantity == 30
