from trading_os.config.logging import configure_logging
from trading_os.persistence.engine import verify_connection


def bootstrap() -> None:
    configure_logging()
    verify_connection()