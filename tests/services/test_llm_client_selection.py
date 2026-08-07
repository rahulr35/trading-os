from trading_os.app.bootstrap.providers import create_llm_client


def test_create_llm_client_prefers_gemini(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "dummy-key")
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("POOLSIDE_API_KEY", raising=False)

    client = create_llm_client()
    assert client.__class__.__name__ == "GeminiClient"


def test_create_llm_client_falls_back_to_openai(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.setenv("OPENAI_API_KEY", "dummy-key")
    monkeypatch.delenv("POOLSIDE_API_KEY", raising=False)

    client = create_llm_client()
    assert client.__class__.__name__ == "OpenAIClient"


def test_create_llm_client_falls_back_to_poolside(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.setenv("POOLSIDE_API_KEY", "dummy-key")

    client = create_llm_client()
    assert client.__class__.__name__ == "PoolsideClient"


def test_create_llm_client_uses_fake_when_no_keys(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("POOLSIDE_API_KEY", raising=False)

    client = create_llm_client()
    assert client.__class__.__name__ == "FakeLLMClient"
