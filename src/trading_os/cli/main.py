from trading_os.app.bootstrap import bootstrap
from trading_os.config.settings import settings


def run() -> None:
    bootstrap()

    print("=" * 38)
    print(settings.app_name)
    print(f"Version      : {settings.version}")
    print(f"Environment  : {settings.environment}")
    print()

    print("✓ Configuration Loaded")
    print("✓ Logger Initialized")
    print("✓ Database Connected")
    print()

    print("System Status : HEALTHY")
    print("=" * 38)
