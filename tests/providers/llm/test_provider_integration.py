import os

import pytest


@pytest.mark.skipif(not os.environ.get("GEMINI_API_KEY"), reason="GEMINI_API_KEY not set")
def test_gemini_client_can_generate_content() -> None:
    from trading_os.providers.llm.gemini_client import GeminiClient

    client = GeminiClient(model=os.environ.get("GEMINI_MODEL", "gemini-2.0-flash"))

    try:
        response = client.generate("Reply with exactly: OK")
    except RuntimeError as exc:
        pytest.skip(f"Gemini provider unavailable: {exc}")

    assert isinstance(response, str)
    assert response.strip()


@pytest.mark.skipif(not os.environ.get("OPENAI_API_KEY"), reason="OPENAI_API_KEY not set")
def test_openai_client_can_generate_content() -> None:
    from trading_os.providers.llm.openai_client import OpenAIClient

    client = OpenAIClient(model=os.environ.get("OPENAI_MODEL", "gpt-4o-mini"))

    try:
        response = client.generate("Reply with exactly: OK")
    except RuntimeError as exc:
        pytest.skip(f"OpenAI provider unavailable: {exc}")

    assert isinstance(response, str)
    assert response.strip()


@pytest.mark.skipif(not os.environ.get("POOLSIDE_API_KEY"), reason="POOLSIDE_API_KEY not set")
def test_poolside_client_can_generate_content() -> None:
    from trading_os.providers.llm.poolside_client import PoolsideClient

    client = PoolsideClient(model=os.environ.get("POOLSIDE_MODEL", "poolside/laguna-s-2.1"))

    try:
        response = client.generate("Reply with exactly: OK")
    except RuntimeError as exc:
        pytest.skip(f"Poolside provider unavailable: {exc}")

    assert isinstance(response, str)
    assert response.strip()


def test_ollama_client_is_skipped_without_runtime() -> None:
    import socket

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(1)
        result = sock.connect_ex(("127.0.0.1", 11434))

    if result != 0:
        pytest.skip("Ollama not running on localhost:11434")
