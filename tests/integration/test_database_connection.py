from sqlalchemy import text

from trading_os.persistence.engine import get_engine


def test_database_connection() -> None:
    engine = get_engine()

    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))

        assert result.scalar() == 1
