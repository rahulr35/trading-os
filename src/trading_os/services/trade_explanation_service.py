from uuid import UUID

from trading_os.domain.trading.trade import Trade
from trading_os.services.llm_analysis_service import LLMClient
from trading_os.services.prompt_builder import PromptBuilder


class TradeExplanationService:
    """
    Service that explains individual trades using LLM analysis.

    Orchestrates: load trade → build context → generate prompt → get LLM analysis
    """

    def __init__(self, client: LLMClient) -> None:
        self._client = client

    def explain_trade(self, trade: Trade) -> str:
        """
        Generate an explanation for why a trade succeeded or failed.

        Args:
            trade: The trade to explain

        Returns:
            LLM-generated explanation of the trade outcome
        """
        prompt = PromptBuilder.build_trade_explanation(trade)
        return self._client.generate(prompt)

    def explain_trade_by_id(
        self,
        trade_id: UUID,
        trades: list[Trade]
    ) -> str | None:
        """
        Find a trade by ID and explain it.

        Args:
            trade_id: The UUID of the trade to explain
            trades: List of available trades

        Returns:
            Explanation if trade found, None otherwise
        """
        trade = next((t for t in trades if t.id == trade_id), None)

        if trade is None:
            return None

        return self.explain_trade(trade)
