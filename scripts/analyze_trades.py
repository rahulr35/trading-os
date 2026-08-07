from trading_os.persistence.trade_repository import TradeRepository
from trading_os.services.fake_llm_client import FakeLLMClient
from trading_os.services.prompt_builder import PromptBuilder
from trading_os.services.trade_analytics_service import TradeAnalyticsService
from trading_os.services.trade_reconstruction_service import TradeReconstructionService


def main():
    repository = TradeRepository()
    executions = repository.list_executions()

    trades = TradeReconstructionService().reconstruct(executions)

    summary = TradeAnalyticsService.summary(trades)
    performance = TradeAnalyticsService.performance(trades)

    prompt = PromptBuilder.build(summary, performance)
    analysis = FakeLLMClient().generate(prompt)

    print("=" * 80)
    print("Trading OS Analysis")
    print("=" * 80)
    print(analysis)


if __name__ == "__main__":
    main()
