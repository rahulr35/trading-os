from typing import Any

import requests

from trading_os.services.llm_analysis_service import LLMClient


class OllamaClient(LLMClient):
    """LLM client backed by a local Ollama instance."""

    BASE_URL = "http://localhost:11434/api/generate"

    def __init__(
        self,
        model: str,
        timeout: float = 120.0,
    ) -> None:
        self._model = model
        self._timeout = timeout

    def generate(
        self,
        prompt: str,
    ) -> str:
        response = requests.post(
            self.BASE_URL,
            json={
                "model": self._model,
                "prompt": prompt,
                "stream": False,
            },
            timeout=self._timeout,
        )

        response.raise_for_status()

        data: dict[str, Any] = response.json()

        return str(data["response"]).strip()
