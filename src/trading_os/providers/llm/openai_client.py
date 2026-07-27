"""
OpenAI LLM client for Trading OS.

To use this client:
1. Install the OpenAI Python package: uv add openai
2. Set your API key in .env: OPENAI_API_KEY=your-key-here
3. Use OpenAIClient instead of FakeLLMClient in your code

Example:
    from trading_os.providers.llm.openai_client import OpenAIClient

    client = OpenAIClient(model="gpt-4o-mini")  # or "gpt-4o" for better quality
    analyser = TradingAnalyser(repository=repository, llm_client=client)
"""

import os
from typing import Any

from trading_os.services.llm_client import LLMClient


class OpenAIClient(LLMClient):
    """
    LLM client backed by OpenAI's API.

    Requires:
        - openai package: uv add openai
        - OPENAI_API_KEY environment variable
    """

    def __init__(
        self,
        model: str = "gpt-4o-mini",
        temperature: float = 0.7,
        max_tokens: int = 2000,
    ) -> None:
        """
        Initialize OpenAI client.

        Args:
            model: OpenAI model to use (gpt-4o-mini, gpt-4o, gpt-4-turbo, etc.)
            temperature: Sampling temperature (0.0-2.0)
            max_tokens: Maximum tokens in response
        """
        try:
            from openai import OpenAI
        except ImportError as exc:
            raise ImportError(
                "OpenAI package not installed. Install with: uv add openai"
            ) from exc

        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            raise ValueError(
                "OPENAI_API_KEY environment variable not set. "
                "Add it to your .env file."
            )

        self._client = OpenAI(api_key=api_key)
        self._model = model
        self._temperature = temperature
        self._max_tokens = max_tokens

    def generate(self, prompt: str) -> str:
        """
        Generate a response using OpenAI's API.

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
            raise RuntimeError(f"OpenAI API call failed: {e}") from e
