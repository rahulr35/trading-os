from enum import Enum


class EvidenceSource(str, Enum):
    DHAN = "dhan"
    NSE = "nse"
    TRADINGVIEW = "tradingview"
    MANUAL = "manual"
    SYSTEM = "system"
    AI = "ai"


class EvidenceType(str, Enum):
    CANDLE = "candle"
    TICK = "tick"
    ORDER = "order"
    POSITION = "position"
    SCREENSHOT = "screenshot"
    NEWS = "news"
    ECONOMIC_EVENT = "economic_event"
    MARKET_DATA = "market_data"
