from enum import StrEnum


class Exchange(StrEnum):
    """Supported stock exchanges."""

    NSE_EQ = "NSE_EQ"
    BSE_EQ = "BSE_EQ"
    NSE_FNO = "NSE_FNO"
    MCX = "MCX"
