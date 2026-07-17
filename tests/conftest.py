import pytest

from trading_os.persistence.base import Base
from trading_os.persistence.engine import get_engine


@pytest.fixture(autouse=True)
def initialize_test_database() -> None:
    engine = get_engine()

    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

