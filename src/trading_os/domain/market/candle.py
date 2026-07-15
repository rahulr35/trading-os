from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from trading_os.domain.market.instrument import Instrument
from trading_os.domain.market._validation import (
    require_positive_decimal,
    require_timezone_aware,
)


@dataclass(frozen=True, slots=True)
class Candle:
    instrument: Instrument

    open: Decimal
    high: Decimal
    low: Decimal
    close: Decimal

    volume: int

    start_time: datetime
    end_time: datetime

    def __post_init__(self) -> None:
        for name, value in (
            ("open", self.open),
            ("high", self.high),
            ("low", self.low),
            ("close", self.close),
        ):
            require_positive_decimal(value, name)

        require_timezone_aware(self.start_time, "start_time")
        require_timezone_aware(self.end_time, "end_time")

        if self.volume < 0:
            raise ValueError("volume must be non-negative.")

        if self.start_time >= self.end_time:
            raise ValueError("start_time must be before end_time.")

        if self.high < self.open:
            raise ValueError("high must be >= open.")

        if self.high < self.close:
            raise ValueError("high must be >= close.")

        if self.high < self.low:
            raise ValueError("high must be >= low.")

        if self.low > self.open:
            raise ValueError("low must be <= open.")

        if self.low > self.close:
            raise ValueError("low must be <= close.")
