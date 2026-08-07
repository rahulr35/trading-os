"""Repository factories.

These are the single place where persistence objects are constructed, so the
composition root owns the repository lifecycle instead of the CLI.
"""

from trading_os.persistence.repository import EvidenceRepository
from trading_os.persistence.trade_repository import TradeRepository


def create_trade_repository() -> TradeRepository:
    """Construct the trade repository (executions + trade projections)."""
    return TradeRepository()


def create_evidence_repository() -> EvidenceRepository:
    """Construct the evidence repository (immutable evidence envelopes)."""
    return EvidenceRepository()
