import os
from dotenv import load_dotenv
from dataclasses import dataclass


# Explicitly load the .env file at the top of the settings file
load_dotenv()


@dataclass(frozen=True)
class DatabaseSettings:
    url: str = "sqlite:///data/trading_os.db"


@dataclass(frozen=True)
class Settings:
    app_name: str = "Trading OS"
    version: str = "0.1.0"
    environment: str = "development"
    database: DatabaseSettings = DatabaseSettings()
    dhan_client_id: str = os.environ.get("DHAN_CLIENT_ID", "")
    dhan_access_token: str = os.environ.get("DHAN_ACCESS_TOKEN", "")


settings = Settings()
