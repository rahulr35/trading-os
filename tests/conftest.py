import pytest

from trading_os.persistence.engine import initialize_database


@pytest.fixture(scope="session", autouse=True)
def initialize_test_database() -> None:
    initialize_database()
