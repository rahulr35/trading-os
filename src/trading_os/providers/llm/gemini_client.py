"""
Google Gemini LLM client for Trading OS.

To use this client:
1. Install the Google Generative AI package: uv add google-generativeai
2. Set your API key in .env: GEMINI_API_KEY=your-key-here
3. Use GeminiClient instead of FakeLLMClient in your code

Example:
    from trading_os.providers.llm.gemini_client import GeminiClient

    client = GeminiClient(model="gemini-2.0-flash")  # or "gemini-2.5-flash"
    analyser = TradingAnalyser(repository=repository, llm_client=client)
"""

from typing import override
import os

import google.generativeai as genai

from trading_os.services.llm_client import LLMClient


class GeminiClient(LLMClient):
    """
    LLM client backed by Google's Gemini API.

    Requires:
        - google-generativeai package: uv add google-generativeai
        - GEMINI_API_KEY environment variable
    """

    def __init__(
        self,
        model: str = "gemini-2.0-flash",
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
                "GEMINI_API_KEY environment variable not set. "
                "Add it to your .env file."
            )

        # genai's runtime surface isn't fully described by type stubs used by Pyright.
        # Use explicit type-ignore comments where necessary to satisfy static checks.
        genai.configure(api_key=api_key)  # type: ignore[attr-defined]
        self._model = genai.GenerativeModel(model)  # type: ignore[attr-defined]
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
            # types.GenerationConfig may not be visible to static type checkers; ignore attr-defined
            generation_config = genai.types.GenerationConfig(  # type: ignore[attr-defined]
                temperature=self._temperature,
                max_output_tokens=self._max_tokens,
            )

            response = self._model.generate_content(
                prompt,
                generation_config=generation_config,
            )

            content = response.text
            return content.strip() if content else ""

        except Exception as e:
            raise RuntimeError(f"Gemini API call failed: {e}") from e