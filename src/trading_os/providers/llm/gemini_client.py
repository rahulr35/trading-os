"""
Google Gemini LLM client for Trading OS.

To use this client:
1. Install the Google GenAI package: uv add google-genai
2. Set your API key in .env: GEMINI_API_KEY=your-key-here
3. Use GeminiClient instead of FakeLLMClient in your code

Example:
    from trading_os.providers.llm.gemini_client import GeminiClient

    client = GeminiClient(model="gemini-2.0-flash")  # or "gemini-2.5-flash"
    analyser = TradingAnalyser(repository=repository, llm_client=client)
"""

import os
from typing import override

from google import genai
from google.genai import types

from trading_os.config.settings import settings
from trading_os.services.llm_client import LLMClient


class GeminiClient(LLMClient):
    """
    LLM client backed by Google's Gemini API.

    Requires:
        - google-genai package: uv add google-genai
        - GEMINI_API_KEY environment variable
    """

    def __init__(
        self,
        model: str = settings.gemini_model,
        temperature: float = 0.7,
        max_tokens: int = 2000,
    ) -> None:
        """
        Initialize Gemini client.

        Args:
            model: Gemini model to use (gemini-2.0-flash, gemini-2.5-flash, etc.)
            temperature: Sampling temperature (0.0-2.0)
            max_tokens: Maximum tokens in response
        """
        api_key = os.environ.get("GEMINI_API_KEY")
        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY environment variable not set. Add it to your .env file."
            )

        self._client = genai.Client(api_key=api_key)
        self._model = model
        self._temperature = temperature
        self._max_tokens = max_tokens

    @override
    def generate(self, prompt: str) -> str:
        """
        Generate a response using Gemini's API.

        Args:
            prompt: The prompt to send to the model

        Returns:
            The generated text response
        """
        try:
            response = self._client.models.generate_content(
                model=self._model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=self._temperature,
                    max_output_tokens=self._max_tokens,
                ),
            )

            content = getattr(response, "text", None)
            return content.strip() if content else ""

        except Exception as e:
            raise RuntimeError(f"Gemini API call failed: {e}") from e
