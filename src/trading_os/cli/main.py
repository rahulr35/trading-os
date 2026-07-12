from trading_os.config.logging import configure_logging
from trading_os.config.settings import settings


def run() -> None:
    configure_logging()

    print("=" * 38)
    print(settings.app_name)
    print(f"Version      : {settings.version}")
    print(f"Environment  : {settings.environment}")
    print()
    print("✓ Configuration Loaded")
    print("✓ Logger Initialized")
    print()
    print("Ready.")
    print("=" * 38)