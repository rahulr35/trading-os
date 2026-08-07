from trading_os.common.clock import utc_now
from trading_os.domain.evidence import Evidence, Immutable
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


def test_mapper_round_trip_nested_payload() -> None:
    nested_payload = {
        "symbol": "NIFTY",
        "close": 25120.50,
        "legs": [{"side": "BUY", "qty": 10}, {"side": "SELL", "qty": 5}],
        "meta": {"exchange": "NSE", "verified": True},
    }

    evidence = Evidence(
        source=EvidenceSource.DHAN,
        evidence_type=EvidenceType.CANDLE,
        captured_at=utc_now(),
        payload=nested_payload,
    )

    record = EvidenceMapper.to_record(evidence)

    # Persistence stores a plain (JSON-serialisable) structure.
    assert record.payload == nested_payload
    assert isinstance(record.payload, dict)

    restored = EvidenceMapper.from_record(record)

    # The domain object never receives a mutable payload.
    assert isinstance(restored.payload, Immutable)
    assert restored == evidence


def test_mapper_from_record_yields_immutable_payload() -> None:
    evidence = Evidence(
        source=EvidenceSource.DHAN,
        evidence_type=EvidenceType.CANDLE,
        captured_at=utc_now(),
        payload={"symbol": "INFY", "nested": {"price": 100}},
    )

    restored = EvidenceMapper.from_record(EvidenceMapper.to_record(evidence))

    assert isinstance(restored.payload, Immutable)
    assert isinstance(restored.payload["nested"], Immutable)
