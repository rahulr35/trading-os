from trading_os.services.llm_client import LLMClient


class FakeLLMClient(LLMClient):
    def analyze(
        self,
        prompt: str,
    ) -> str:
        return (
            "Trading Analysis\n\n"
            "This is a placeholder response.\n"
            "Ollama integration will replace this implementation."
        )
