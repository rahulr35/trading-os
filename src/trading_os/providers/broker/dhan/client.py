from datetime import date
from typing import Any

import requests

from trading_os.config.settings import settings

JsonDict = dict[str, Any]


class DhanClient:
    """Thin client for the Dhan REST API."""

    BASE_URL = "https://api.dhan.co/v2"  # TODO(TD-005): Move to application configuration.

    def __init__(self, timeout: int = 30) -> None:
        self._timeout = timeout

    @property
    def _headers(self) -> dict[str, str]:
        return {
            "Accept": "application/json",
            "access-token": settings.dhan_access_token,
            "client-id": settings.dhan_client_id,
        }

    def get_trade_history(
        self,
        from_date: date,
        to_date: date,
        page: int = 0,
    ) -> list[JsonDict]:
        response = requests.get(
            (f"{self.BASE_URL}/trades/{from_date.isoformat()}/{to_date.isoformat()}/{page}"),
            headers=self._headers,
            timeout=self._timeout,
        )

        # response.raise_for_status()
        if not response.ok:
            print(response.status_code)
            print(response.text)
            response.raise_for_status()

        data: list[JsonDict] = response.json()

        return data
