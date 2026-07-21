from datetime import date

from trading_os.app.import_trade_history import (
    import_trade_history,
)
from trading_os.config.settings import settings


print(f"Token length: {len(settings.dhan_access_token)}")
count = import_trade_history(
    from_date=date(2024, 1, 1),
    to_date=date.today(),
)

print(f"Imported {count} executions.")
