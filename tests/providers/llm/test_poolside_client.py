import os
from unittest.mock import MagicMock, patch

import pytest

_POOLSIDE_KEY = os.environ.get("POOLSIDE_API_KEY")


@pytest.mark.skipif(not _POOLSIDE_KEY, reason="POOLSIDE_API_KEY not set")
def test_poolside_client_can_generate_content() -> None:
    """Integration test: verify Poolside API produces a non-empty response."""
    from trading_os.providers.llm.poolside_client import PoolsideClient

    client = PoolsideClient(model=os.environ.get("POOLSIDE_MODEL", "poolside/laguna-s-2.1"))

    try:
        response = client.generate("Reply with exactly: OK")
    except RuntimeError as exc:
        pytest.skip(f"Poolside provider unavailable: {exc}")

    assert isinstance(response, str)
    assert response.strip()


def test_poolside_client_missing_api_key_raises_error(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test that missing POOLSIDE_API_KEY raises ValueError."""
    monkeypatch.delenv("POOLSIDE_API_KEY", raising=False)

    from trading_os.providers.llm.poolside_client import PoolsideClient

    try:
        PoolsideClient()
        assert False, "Should have raised ValueError"
    except ValueError as e:
        assert "POOLSIDE_API_KEY" in str(e)


def test_poolside_client_uses_correct_base_url_and_model(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test that the OpenAI SDK is instantiated with the Poolside base URL and correct model."""
    monkeypatch.setenv("POOLSIDE_API_KEY", "dummy-key")

    with patch("openai.OpenAI") as mock_openai:
        mock_instance = MagicMock()
        mock_response = MagicMock()
        mock_response.choices[0].message.content = "  Trading analysis  "
        mock_instance.chat.completions.create.return_value = mock_response
        mock_openai.return_value = mock_instance

        from trading_os.providers.llm.poolside_client import PoolsideClient

        client = PoolsideClient(model="poolside/laguna-s-2.1")
        result = client.generate("Analyze my INFY trade")

    assert result == "Trading analysis"
    mock_openai.assert_called_once()
    assert mock_openai.call_args.kwargs["base_url"] == "https://inference.poolside.ai/v1"
    assert mock_openai.call_args.kwargs["api_key"] == "dummy-key"

    create_call = mock_instance.chat.completions.create.call_args
    assert create_call.kwargs["model"] == "poolside/laguna-s-2.1"


def test_poolside_client_generate_empty_response(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test that generate returns empty string when content is None."""
    monkeypatch.setenv("POOLSIDE_API_KEY", "dummy-key")

    with patch("openai.OpenAI") as mock_openai:
        mock_instance = MagicMock()
        mock_response = MagicMock()
        mock_response.choices[0].message.content = None
        mock_instance.chat.completions.create.return_value = mock_response
        mock_openai.return_value = mock_instance

        from trading_os.providers.llm.poolside_client import PoolsideClient

        client = PoolsideClient()
        result = client.generate("Hello")

    assert result == ""
