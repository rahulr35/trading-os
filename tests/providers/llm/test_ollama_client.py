from unittest.mock import MagicMock, patch

from trading_os.providers.llm.ollama_client import OllamaClient


@patch("trading_os.providers.llm.ollama_client.requests.post")
def test_generate(mock_post: MagicMock) -> None:
    response = MagicMock()

    response.json.return_value = {
        "response": "Trading analysis",
    }

    response.raise_for_status.return_value = None

    mock_post.return_value = response

    client = OllamaClient(model="llama3.2:3b")

    result = client.generate("Hello")

    assert result == "Trading analysis"
