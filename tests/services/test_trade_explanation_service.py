from datetime import UTC, datetime, timedelta

from trading_os.domain.market.exchange import Exchange
from trading_os.domain.market.instrument import Instrument
from trading_os.domain.market.market_symbol import MarketSymbol
from trading_os.domain.trading import TradeExecution, TradeSide
from trading_os.services.fake_llm_client import FakeLLMClient
from trading_os.services.prompt_builder import PromptBuilder
from trading_os.services.trade_explanation_service import TradeExplanationService
from trading_os.services.trade_reconstruction_service import TradeReconstructionService


def create_execution(
    quantity: int,
    price: float,
    side: TradeSide,
    executed_at: datetime,
) -> TradeExecution:
    return TradeExecution(
        order_id="order-1",
        exchange_order_id="exchange-order-1",
        exchange_trade_id=f"trade-{quantity}",
        instrument=Instrument(
            symbol=MarketSymbol("INFY"),
            exchange=Exchange.NSE_EQ,
        ),
        side=side,
        quantity=quantity,
        price=price,
        executed_at=executed_at,
    )


def test_build_trade_explanation_prompt_for_winning_trade() -> None:
    entry_time = datetime(2026, 7, 27, 9, 30, 0, tzinfo=UTC)
    exit_time = entry_time + timedelta(minutes=15)

    entry = create_execution(
        quantity=100,
        price=1500.0,
        side=TradeSide.BUY,
        executed_at=entry_time,
    )

    exit = create_execution(
        quantity=100,
        price=1520.0,
        side=TradeSide.SELL,
        executed_at=exit_time,
    )

    trade = TradeReconstructionService().reconstruct([entry, exit])[0]

    prompt = PromptBuilder.build_trade_explanation(trade)

    assert "INFY" in prompt
    assert "100" in prompt
    assert "1500.00" in prompt
    assert "1520.00" in prompt
    assert "2000.00" in prompt  # P&L
    assert "profit" in prompt.lower()
    assert "15.00 minutes" in prompt


def test_build_trade_explanation_prompt_for_losing_trade() -> None:
    entry_time = datetime(2026, 7, 27, 10, 0, 0, tzinfo=UTC)
    exit_time = entry_time + timedelta(minutes=30)

    entry = create_execution(
        quantity=50,
        price=2000.0,
        side=TradeSide.BUY,
        executed_at=entry_time,
    )

    exit = create_execution(
        quantity=50,
        price=1980.0,
        side=TradeSide.SELL,
        executed_at=exit_time,
    )

    trade = TradeReconstructionService().reconstruct([entry, exit])[0]

    prompt = PromptBuilder.build_trade_explanation(trade)

    assert "INFY" in prompt
    assert "50" in prompt
    assert "2000.00" in prompt
    assert "1980.00" in prompt
    assert "-1000.00" in prompt  # P&L (negative)
    assert "loss" in prompt.lower()
    assert "30.00 minutes" in prompt


def test_trade_explanation_service_explains_trade() -> None:
    entry_time = datetime(2026, 7, 27, 11, 0, 0, tzinfo=UTC)
    exit_time = entry_time + timedelta(minutes=20)

    entry = create_execution(
        quantity=100,
        price=1500.0,
        side=TradeSide.BUY,
        executed_at=entry_time,
    )

    exit = create_execution(
        quantity=100,
        price=1510.0,
        side=TradeSide.SELL,
        executed_at=exit_time,
    )

    trade = TradeReconstructionService().reconstruct([entry, exit])[0]

    client = FakeLLMClient()
    service = TradeExplanationService(client)

    explanation = service.explain_trade(trade)

    assert explanation is not None
    assert "Trading Analysis" in explanation


def test_trade_explanation_service_finds_trade_by_id() -> None:
    entry_time = datetime(2026, 7, 27, 12, 0, 0, tzinfo=UTC)

    entry = create_execution(
        quantity=100,
        price=1500.0,
        side=TradeSide.BUY,
        executed_at=entry_time,
    )

    exit = create_execution(
        quantity=100,
        price=1520.0,
        side=TradeSide.SELL,
        executed_at=entry_time + timedelta(minutes=10),
    )

    trade = TradeReconstructionService().reconstruct([entry, exit])[0]
    trades = [trade]

    client = FakeLLMClient()
    service = TradeExplanationService(client)

    explanation = service.explain_trade_by_id(trade.id, trades)

    assert explanation is not None
    assert "Trading Analysis" in explanation


def test_trade_explanation_service_returns_none_for_missing_trade() -> None:
    from uuid import uuid4

    entry_time = datetime(2026, 7, 27, 13, 0, 0, tzinfo=UTC)

    entry = create_execution(
        quantity=100,
        price=1500.0,
        side=TradeSide.BUY,
        executed_at=entry_time,
    )

    exit = create_execution(
        quantity=100,
        price=1520.0,
        side=TradeSide.SELL,
        executed_at=entry_time + timedelta(minutes=10),
    )

    trade = TradeReconstructionService().reconstruct([entry, exit])[0]
    trades = [trade]

    client = FakeLLMClient()
    service = TradeExplanationService(client)

    non_existent_id = uuid4()
    explanation = service.explain_trade_by_id(non_existent_id, trades)

    assert explanation is None
