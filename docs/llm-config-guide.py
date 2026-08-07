"""
Configuration helper to switch between LLM providers.

The CLI's `create_llm_client()` in `src/trading_os/cli/main.py` implements
the actual provider selection logic with the following priority:

1. Gemini  — when GEMINI_API_KEY is set
2. OpenAI  — when OPENAI_API_KEY is set
3. FakeLLMClient — fallback for testing and development

To use a real LLM provider:

- **Gemini**: Install `google-genai`, set `GEMINI_API_KEY` in `.env`
  Model: `gemini-2.0-flash` (configurable via `GEMINI_MODEL`)
  Command: `trading-os analyze-trades` or `trading-os explain-trade <id>`

- **OpenAI**: Install `openai`, set `OPENAI_API_KEY` in `.env`
  Model: `gpt-4o-mini` (configurable via `OPENAI_MODEL`)
  Command: `trading-os analyze-trades` or `trading-os explain-trade <id>`

- **Ollama** (local): Start Ollama, then use `OllamaClient` directly:
  ```python
  from trading_os.providers.llm.ollama_client import OllamaClient
  client = OllamaClient(model="llama3.2:3b")
  analyser = TradingAnalyser(repository=repository, llm_client=client)
  ```

Your `.env` file should contain:
    GEMINI_API_KEY=your-key-here
    GEMINI_MODEL=gemini-2.0-flash

OR

    OPENAI_API_KEY=sk-your-key-here
    OPENAI_MODEL=gpt-4o-mini
"""
