"""
Poolside AI LLM client for Trading OS.

Poolside provides an OpenAI-compatible API. This client uses the official
OpenAI SDK with a custom base URL to connect to the Poolside Platform.

To use this client:
1. The `openai` package is already a dependency of trading-os
2. Set your API key in .env: POOLSIDE_API_KEY=your-key-here
3. Use PoolsideClient instead of FakeLLMClient in your code

Example:
    from trading_os.providers.llm.poolside_client import PoolsideClient

    client = PoolsideClient(model="poolside/laguna-s-2.1")
    analyser = TradingAnalyser(repository=repository, llm_client=client)
"""

import os
from typing import override

from trading_os.config.settings import settings
from trading_os.services.llm_client import LLMClient


class PoolsideClient(LLMClient):
    """
    LLM client backed by the Poolside AI API.

    Poolside's API is OpenAI-compatible, so the official OpenAI SDK is used
    with a custom base URL. The default model is ``poolside/laguna-s-2.1``.

    Requires:
        - openai package: uv add openai
        - POOLSIDE_API_KEY environment variable
    """

    def __init__(
        self,
        model: str = settings.poolside_model,
        *,
        base_url: str = settings.poolside_base_url,
        temperature: float = 0.7,
        max_tokens: int = 2000,
    ) -> None:
        """
        Initialize Poolside client.

        Args:
            model: Poolside model to use (poolside/laguna-s-2.1, etc.)
            base_url: Poolside inference endpoint.
            temperature: Sampling temperature (0.0-2.0)
            max_tokens: Maximum tokens in response
        """
        try:
            from openai import OpenAI
        except ImportError as exc:  # pragma: no cover
            raise ImportError("OpenAI package not installed. Install with: uv add openai") from exc

        api_key = os.environ.get("POOLSIDE_API_KEY")
        if not api_key:
            raise ValueError(
                "POOLSIDE_API_KEY environment variable not set. Add it to your .env file."
            )

        self._client = OpenAI(
            api_key=api_key,
            base_url=base_url,
        )
        self._model = model
        self._temperature = temperature
        self._max_tokens = max_tokens

    @override
    def generate(self, prompt: str) -> str:
        """
        Generate a response using the Poolside AI API.

        Args:
            prompt: The prompt to send to the model

        Returns:
            The generated text response
        """
        try:
            response = self._client.chat.completions.create(
                model=self._model,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a trading analysis expert. "
                            "Provide clear, actionable insights about trading performance. "
                            "Be specific and reference the data provided."
                        ),
                    },
                    {"role": "user", "content": prompt},
                ],
                temperature=self._temperature,
                max_tokens=self._max_tokens,
            )

            content = response.choices[0].message.content
            return content.strip() if content else ""

        except Exception as e:
            raise RuntimeError(f"Poolside API call failed: {e}") from e
