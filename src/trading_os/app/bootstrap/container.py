"""Composition root.

Holds the single application object graph and builds ``TradingAnalyser``
instances wired with real (or test-selected) dependencies. Entry points should
do::

    container = create_container()
    cli = container.cli()

and then dispatch commands through ``cli``.
"""

from dataclasses import dataclass
from typing import TYPE_CHECKING

from trading_os.app.analyser import TradingAnalyser
from trading_os.app.bootstrap.providers import create_broker_client
from trading_os.app.bootstrap.repositories import (
    create_evidence_repository,
    create_trade_repository,
)
from trading_os.app.bootstrap.services import (
    create_analytics_service,
    create_llm_analysis_service,
    create_reconstruction_service,
    create_reverification_service,
    create_trade_explanation_service,
)
from trading_os.persistence.repository import EvidenceRepository
from trading_os.persistence.trade_repository import TradeRepository
from trading_os.providers.broker.dhan.client import DhanClient
from trading_os.services.llm_client import LLMClient

if TYPE_CHECKING:
    from trading_os.cli.main import Cli


@dataclass
class Container:
    """Holds shared, long-lived dependencies for an application run."""

    trade_repository: TradeRepository
    evidence_repository: EvidenceRepository
    broker_client: DhanClient

    def create_analyser(self, *, llm_client: LLMClient) -> TradingAnalyser:
        """Build a ``TradingAnalyser`` wired through the composition root.

        The analyser receives fully-constructed services so it no longer
        constructs them internally.
        """
        return TradingAnalyser(
            repository=self.trade_repository,
            llm_client=llm_client,
            broker_client=self.broker_client,
            reconstruction_service=create_reconstruction_service(),
            analytics_service=create_analytics_service(),
            llm_analysis_service=create_llm_analysis_service(llm_client),
            trade_explanation_service=create_trade_explanation_service(llm_client),
            reverification_service=create_reverification_service(),
        )

    def cli(self) -> "Cli":
        """Return the CLI facade backed by this container.

        Imported lazily to avoid a circular import with ``trading_os.cli.main``.
        """
        from trading_os.cli.main import Cli

        return Cli(self)


def create_container() -> Container:
    """Construct the default application wiring for the current environment."""
    return Container(
        trade_repository=create_trade_repository(),
        evidence_repository=create_evidence_repository(),
        broker_client=create_broker_client(),
    )
