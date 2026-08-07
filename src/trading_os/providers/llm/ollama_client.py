from typing import Any

import requests

from trading_os.config.settings import settings
from trading_os.services.llm_client import LLMClient


class OllamaClient(LLMClient):
    """LLM client backed by a local Ollama instance."""

    def __init__(
        self,
        model: str,
        *,
        base_url: str = settings.ollama_base_url,
        timeout: float = settings.ollama_timeout,
    ) -> None:
        self._model = model
        self._base_url = base_url
        self._timeout = timeout

    def generate(
        self,
        prompt: str,
    ) -> str:
        response = requests.post(
            self._base_url,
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
