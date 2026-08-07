"""Infrastructure bootstrap (logging + database).

This is the runtime initialisation step performed before any command runs. It is
kept separate from object-graph construction so that entry points can call it
explicitly without pulling in the whole composition root.
"""

from trading_os.config.logging import configure_logging
from trading_os.persistence.engine import initialize_database, verify_connection


def bootstrap() -> None:
    """Initialise logging and the database connection."""
    configure_logging()
    initialize_database()
    verify_connection()
