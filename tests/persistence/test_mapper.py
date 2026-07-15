from trading_os.common.clock import utc_now
from trading_os.domain.evidence import Evidence
from trading_os.domain.enums import (
    EvidenceSource,
    EvidenceType,
)
from trading_os.persistence.mapper import EvidenceMapper


def test_mapper_round_trip() -> None:
    evidence = Evidence(
        source=EvidenceSource.DHAN,
        evidence_type=EvidenceType.CANDLE,
        captured_at=utc_now(),
        payload={
            "symbol": "NIFTY",
            "close": 25120.50,
        },
    )

    record = EvidenceMapper.to_record(evidence)

    restored = EvidenceMapper.from_record(record)

    assert restored == evidence
