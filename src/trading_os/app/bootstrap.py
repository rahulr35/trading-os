from trading_os.config.logging import configure_logging
from trading_os.persistence.engine import initialize_database, verify_connection


def bootstrap() -> None:
    configure_logging()
    initialize_database()
    verify_connection()
