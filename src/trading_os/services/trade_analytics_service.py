from collections import Counter
from dataclasses import dataclass
from datetime import timedelta

from trading_os.domain.trading.trade import Trade


@dataclass(frozen=True, slots=True)
class TradingSummary:
    total_trades: int

    symbols: dict[str, int]
    most_traded_symbol: str | None

    total_quantity: int

    average_holding_minutes: float


class TradeAnalyticsService:
    """Computes basic trading statistics."""

    @staticmethod
    def summary(
        trades: list[Trade],
    ) -> TradingSummary:

        if not trades:
            return TradingSummary(
                total_trades=0,
                symbols={},
                most_traded_symbol=None,
                total_quantity=0,
                average_holding_minutes=0.0,
            )

        symbol_counts = Counter(trade.instrument.symbol.value for trade in trades)

        total_duration = sum(
            (trade.exit_time - trade.entry_time for trade in trades),
            start=timedelta(),
        )

        average_minutes = total_duration.total_seconds() / 60 / len(trades)

        total_quantity = sum(trade.quantity for trade in trades)

        most_traded_symbol = (
            max(
                symbol_counts,
                key=lambda symbol: symbol_counts[symbol],
            )
            if symbol_counts
            else None
        )

        return TradingSummary(
            total_trades=len(trades),
            symbols=dict(symbol_counts),
            most_traded_symbol=most_traded_symbol,
            total_quantity=total_quantity,
            average_holding_minutes=average_minutes,
        )
