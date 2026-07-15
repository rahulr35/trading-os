from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from trading_os.domain.market.instrument import Instrument
from trading_os.domain.market._validation import (
    require_positive_decimal,
    require_timezone_aware,
)


@dataclass(frozen=True, slots=True)
class Quote:
    """Represents a market price observed at a point in time."""

    instrument: Instrument
    price: Decimal
    captured_at: datetime

    def __post_init__(self) -> None:
        require_positive_decimal(self.price, "price")
        require_timezone_aware(self.captured_at, "captured_at")
