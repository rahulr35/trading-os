from trading_os.common.clock import utc_now
from trading_os.domain.enums import (
    EvidenceSource,
    EvidenceType,
)
from trading_os.services.evidence_factory import EvidenceFactory


def test_factory_creates_evidence() -> None:
    factory = EvidenceFactory()

    evidence = factory.create(
        source=EvidenceSource.DHAN,
        evidence_type=EvidenceType.CANDLE,
        captured_at=utc_now(),
        payload={
            "symbol": "NIFTY",
            "close": 25120.50,
        },
    )

    assert evidence.source is EvidenceSource.DHAN
    assert evidence.evidence_type is EvidenceType.CANDLE
    assert evidence.payload["symbol"] == "NIFTY"
