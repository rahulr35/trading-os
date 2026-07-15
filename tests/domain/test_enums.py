from trading_os.domain.enums import (
    EvidenceSource,
    EvidenceType,
)


def test_evidence_source_values() -> None:
    assert EvidenceSource.DHAN.value == "dhan"
    assert EvidenceSource.NSE.value == "nse"
    assert EvidenceSource.TRADINGVIEW.value == "tradingview"
    assert EvidenceSource.MANUAL.value == "manual"
    assert EvidenceSource.SYSTEM.value == "system"
    assert EvidenceSource.AI.value == "ai"


def test_evidence_type_values() -> None:
    assert EvidenceType.CANDLE.value == "candle"
    assert EvidenceType.TICK.value == "tick"
    assert EvidenceType.ORDER.value == "order"
    assert EvidenceType.POSITION.value == "position"
    assert EvidenceType.SCREENSHOT.value == "screenshot"
    assert EvidenceType.NEWS.value == "news"
    assert EvidenceType.ECONOMIC_EVENT.value == "economic_event"


def test_evidence_source_lookup() -> None:
    assert EvidenceSource("dhan") is EvidenceSource.DHAN
    assert EvidenceSource("system") is EvidenceSource.SYSTEM


def test_evidence_type_lookup() -> None:
    assert EvidenceType("candle") is EvidenceType.CANDLE
    assert EvidenceType("news") is EvidenceType.NEWS
