from pathlib import Path

from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

from trading_os.config.settings import settings
from trading_os.persistence.base import Base

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

_engine: Engine = create_engine(settings.database.url, echo=False)


def get_engine() -> Engine:
    return _engine


def verify_connection() -> None:
    with _engine.connect() as connection:
        connection.execute(text("SELECT 1"))


def initialize_database() -> None:
    Base.metadata.create_all(get_engine())
