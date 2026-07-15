from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class MarketSymbol:
    """Represents a canonical market symbol."""

    value: str

    def __post_init__(self) -> None:
        symbol = self.value.strip().upper()

        if not symbol:
            raise ValueError("Market symbol cannot be empty.")

        object.__setattr__(self, "value", symbol)

    def __str__(self) -> str:
        return self.value
