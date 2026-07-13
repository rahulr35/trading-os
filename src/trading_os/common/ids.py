from uuid import UUID

try:
    from uuid6 import uuid7
except ImportError as exc:
    raise ImportError(
        "uuid6 package is required for UUIDv7 support."
    ) from exc


def new_uuid() -> UUID:
    """
    Generate a new UUIDv7.
    """
    return uuid7()