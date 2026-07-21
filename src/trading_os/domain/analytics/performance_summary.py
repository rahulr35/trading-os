from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class PerformanceSummary:
    winning_trades: int
    losing_trades: int
    gross_profit: float
    gross_loss: float
    net_profit: float
    win_rate: float
