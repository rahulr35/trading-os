from trading_os.services.fake_llm_client import FakeLLMClient


def test_returns_placeholder_analysis() -> None:
    client = FakeLLMClient()

    result = client.generate("Hello")

    assert "placeholder" in result.lower()
