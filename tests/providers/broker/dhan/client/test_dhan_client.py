from datetime import date
from unittest.mock import Mock, patch

from trading_os.providers.broker.dhan.client import DhanClient


@patch("trading_os.providers.broker.dhan.client.requests.get")
def test_get_trade_history(mock_get: Mock) -> None:
    mock_response = Mock()
    mock_response.json.return_value = [{"orderId": "123"}]
    mock_response.raise_for_status.return_value = None

    mock_get.return_value = mock_response

    client = DhanClient("token")

    result = client.get_trade_history(
        from_date=date(2025, 1, 1),
        to_date=date(2025, 1, 31),
    )

    assert result == [{"orderId": "123"}]

    mock_get.assert_called_once()
