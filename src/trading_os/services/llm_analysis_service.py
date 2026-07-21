from typing import Protocol

from trading_os.domain.analytics.performance_summary import PerformanceSummary
from trading_os.services.prompt_builder import PromptBuilder
from trading_os.services.trade_analytics_service import TradingSummary


class LLMClient(Protocol):
    def generate(
        self,
        prompt: str,
    ) -> str: ...


class LLMAnalysisService:
    def __init__(
        self,
        client: LLMClient,
    ) -> None:
        self._client = client

    def analyse(self, summary: TradingSummary, performance: PerformanceSummary) -> str:
        prompt = PromptBuilder.build(summary, performance)
        return self._client.generate(prompt)
