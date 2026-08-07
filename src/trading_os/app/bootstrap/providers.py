"""Provider factories.

External adapters (broker + LLM) are constructed here so the CLI never imports
a concrete provider directly. LLM provider classes are imported lazily so the
optional ``google-genai`` / ``openai`` packages are only required for the
providers that are actually selected.
"""

import os

from trading_os.config.settings import settings
from trading_os.providers.broker.dhan.client import DhanClient
from trading_os.services.fake_llm_client import FakeLLMClient
from trading_os.services.llm_client import LLMClient


def create_broker_client() -> DhanClient:
    """Construct the configured broker client."""
    return DhanClient()


def create_llm_client() -> LLMClient:
    """Select the best available LLM provider.

    Preference order: Gemini -> OpenAI -> Poolside -> Fake (for testing).

    Default model names come from application configuration; an explicit
    ``*_MODEL`` environment variable overrides the configured default.
    """
    if os.environ.get("GEMINI_API_KEY"):
        from trading_os.providers.llm.gemini_client import GeminiClient

        return GeminiClient(
            model=os.environ.get("GEMINI_MODEL") or settings.gemini_model,
        )

    if os.environ.get("OPENAI_API_KEY"):
        from trading_os.providers.llm.openai_client import OpenAIClient

        return OpenAIClient(
            model=os.environ.get("OPENAI_MODEL") or settings.openai_model,
        )

    if os.environ.get("POOLSIDE_API_KEY"):
        from trading_os.providers.llm.poolside_client import PoolsideClient

        return PoolsideClient(
            model=os.environ.get("POOLSIDE_MODEL") or settings.poolside_model,
        )

    return FakeLLMClient()
