"""
Configuration helper to switch between LLM providers.

This shows how to use OpenAI instead of the fake client in the CLI.
"""

# To use OpenAI in the CLI, you have two options:

# Option 1: Modify cli/main.py directly
# Replace this line:
#   from trading_os.services.fake_llm_client import FakeLLMClient
#   fake_client = FakeLLMClient()
#
# With this:
#   from trading_os.providers.llm.openai_client import OpenAIClient
#   llm_client = OpenAIClient(model="gpt-4o-mini")

# Option 2: Create a factory function (recommended)
# Add this to cli/main.py:

def create_llm_client():
    """
    Create LLM client based on configuration.

    Set LLM_PROVIDER in .env to choose provider:
    - LLM_PROVIDER=fake (default, for testing)
    - LLM_PROVIDER=openai (requires OPENAI_API_KEY)
    - LLM_PROVIDER=ollama (requires Ollama running)
    """
    import os

    provider = os.environ.get("LLM_PROVIDER", "fake").lower()

    if provider == "openai":
        from trading_os.providers.llm.openai_client import OpenAIClient
        model = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
        return OpenAIClient(model=model)

    elif provider == "ollama":
        from trading_os.providers.llm.ollama_client import OllamaClient
        model = os.environ.get("OLLAMA_MODEL", "llama3.2:1b")
        return OllamaClient(model=model)

    else:  # fake (default)
        from trading_os.services.fake_llm_client import FakeLLMClient
        return FakeLLMClient()


# Then replace all instances of FakeLLMClient() with create_llm_client()

# Your .env file should contain:
# LLM_PROVIDER=openai
# OPENAI_API_KEY=sk-...
# OPENAI_MODEL=gpt-4o-mini  # or gpt-4o for better quality
