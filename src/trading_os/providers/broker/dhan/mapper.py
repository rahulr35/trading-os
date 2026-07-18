from datetime import datetime
from typing import Any

from trading_os.common.clock import ensure_utc
from trading_os.domain.market.exchange import Exchange
from trading_os.domain.market.instrument import Instrument
from trading_os.domain.market.market_symbol import MarketSymbol
from trading_os.domain.trading import TradeExecution, TradeSide


class DhanTradeMapper:
    """Maps Dhan Trade History responses to domain objects."""

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TradeExecution:
        return TradeExecution(
            order_id=data["orderId"],
            exchange_order_id=data["exchangeOrderId"],
            exchange_trade_id=data["exchangeTradeId"],
            instrument=Instrument(
                symbol=MarketSymbol(cls._symbol(data)),
                exchange=cls._exchange(data["exchangeSegment"]),
            ),
            side=cls._side(data["transactionType"]),
            quantity=data["tradedQuantity"],
            price=data["tradedPrice"],
            executed_at=cls._datetime(data["exchangeTime"]),
        )

    @staticmethod
    def _symbol(data: dict[str, Any]) -> str:
        """
        Prefer the exchange trading symbol.
        Fall back to Dhan's custom symbol if necessary.
        """
        return data.get("tradingSymbol") or data["customSymbol"]

    @staticmethod
    def _side(value: str) -> TradeSide:
        return TradeSide(value)

    @staticmethod
    def _exchange(value: str) -> Exchange:
        mapping = {
            "NSE_EQ": Exchange.NSE_EQ,
            "BSE_EQ": Exchange.BSE_EQ,
            "NSE_FNO": Exchange.NSE_FNO,
            "MCX": Exchange.MCX,
        }

        try:
            return mapping[value]
        except KeyError as exc:
            raise ValueError(f"Unsupported exchange segment: {value}") from exc

    @staticmethod
    def _datetime(value: str) -> datetime:
        return ensure_utc(datetime.fromisoformat(value))
