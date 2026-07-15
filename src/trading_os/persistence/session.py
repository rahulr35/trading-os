from sqlalchemy.orm import Session, sessionmaker

from trading_os.persistence.engine import get_engine

SessionFactory = sessionmaker(
    bind=get_engine(),
    autoflush=False,
    autocommit=False,
)


def get_session() -> Session:
    """Create and return a new database session."""
    return SessionFactory()
