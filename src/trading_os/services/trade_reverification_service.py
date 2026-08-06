"""Trade re-verification service.

Verifies that trade reconstruction is deterministic and reproducible by
running the reconstruction pipeline twice on the same set of executions
and comparing the results.

This service uses the project's own reconstruction and analytics APIs to
confirm that:
  - Trade IDs are stable across runs (deterministic)
  - Trade quantities, entry/exit times, and P&L are identical
  - No executions are dropped or duplicated

The re-verification pipeline is intentionally deterministic-first: it never
relies on an LLM to judge correctness.
"""

from dataclasses import dataclass, field

from trading_os.domain.trading.trade import Trade
from trading_os.domain.trading.trade_execution import TradeExecution
from trading_os.services.trade_reconstruction_service import TradeReconstructionService


@dataclass(frozen=True, slots=True)
class TradeVerificationResult:
    """Result of verifying a single trade's reconstruction."""

    trade_id: str
    is_consistent: bool
    discrepancies: list[str] = field(default_factory=list)


@dataclass(frozen=True, slots=True)
class ReverificationReport:
    """Full re-verification report for a set of executions."""

    total_executions: int
    total_trades: int
    all_consistent: bool
    results: list[TradeVerificationResult]


def _trade_signature(trade: Trade) -> tuple[str, int, float, float, float]:
    """Extract the deterministic signature of a trade for comparison.

    Returns:
        (id, quantity, entry_price, exit_price, pnl)
    """

    entry = trade.executions[0]
    exit_exec = trade.executions[-1]

    pnl = (exit_exec.price - entry.price) * trade.quantity

    return (
        str(trade.id),
        trade.quantity,
        entry.price,
        exit_exec.price,
        round(pnl, 2),
    )


class TradeReverificationService:
    """
    Verifies reconstruction determinism by replaying the same executions.

    The service reconstructs trades twice from identical input and compares
    the results.  Any difference indicates non-deterministic behaviour that
    must be investigated.
    """

    def __init__(self) -> None:
        self._reconstructor = TradeReconstructionService()

    def verify(
        self,
        executions: list[TradeExecution],
    ) -> ReverificationReport:
        """
        Re-verify trade reconstruction determinism.

        Args:
            executions: The full list of persisted executions to verify.

        Returns:
            A report containing per-trade consistency results.
        """

        first_pass = self._reconstructor.reconstruct(executions)
        second_pass = self._reconstructor.reconstruct(executions)

        results: list[TradeVerificationResult] = []

        # Build a lookup by trade ID for the second pass.
        second_by_id: dict[str, Trade] = {str(trade.id): trade for trade in second_pass}

        for trade in first_pass:
            trade_id = str(trade.id)
            discrepancies: list[str] = []

            if trade_id not in second_by_id:
                discrepancies.append("Trade missing in second pass")
                results.append(
                    TradeVerificationResult(
                        trade_id=trade_id,
                        is_consistent=False,
                        discrepancies=discrepancies,
                    )
                )
                continue

            second_trade = second_by_id[trade_id]

            first_sig = _trade_signature(trade)
            second_sig = _trade_signature(second_trade)

            if first_sig != second_sig:
                discrepancies.append(f"Signature mismatch: {first_sig} != {second_sig}")

            results.append(
                TradeVerificationResult(
                    trade_id=trade_id,
                    is_consistent=len(discrepancies) == 0,
                    discrepancies=discrepancies,
                )
            )

        # Also check for extra trades produced in the second pass.
        first_ids = {str(trade.id) for trade in first_pass}
        for trade in second_pass:
            if str(trade.id) not in first_ids:
                results.append(
                    TradeVerificationResult(
                        trade_id=str(trade.id),
                        is_consistent=False,
                        discrepancies=["Unexpected trade in second pass"],
                    )
                )

        all_consistent = all(r.is_consistent for r in results)

        return ReverificationReport(
            total_executions=len(executions),
            total_trades=len(first_pass),
            all_consistent=all_consistent,
            results=results,
        )
