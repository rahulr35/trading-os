from dataclasses import dataclass


@dataclass(frozen=True)
class DatabaseSettings:
    url: str = "sqlite:///data/trading_os.db"


@dataclass(frozen=True)
class Settings:
    app_name: str = "Trading OS"
    version: str = "0.1.0"
    environment: str = "development"
    database: DatabaseSettings = DatabaseSettings()


settings = Settings()
