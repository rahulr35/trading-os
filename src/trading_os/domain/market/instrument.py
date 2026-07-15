from dataclasses import dataclass

from trading_os.domain.market.exchange import Exchange
from trading_os.domain.market.market_symbol import MarketSymbol


@dataclass(frozen=True, slots=True)
class Instrument:
    """Represents a tradable financial instrument."""

    symbol: MarketSymbol
    exchange: Exchange
