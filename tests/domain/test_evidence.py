from datetime import UTC, datetime


from trading_os.domain.enums import EvidenceSource, EvidenceType
from trading_os.domain.evidence import Evidence
from trading_os.domain.value_objects import (
    EvidenceId,
    EvidenceMetadata,
)


def test_create_evidence() -> None:
    evidence = Evidence(
        source=EvidenceSource.SYSTEM,
        evidence_type=EvidenceType.MARKET_DATA,
        captured_at=datetime.now(UTC),
        payload={"symbol": "INFY"},
    )

    assert evidence.source is EvidenceSource.SYSTEM
    assert evidence.evidence_type is EvidenceType.MARKET_DATA
    assert evidence.payload == {"symbol": "INFY"}
    assert isinstance(evidence.id, EvidenceId)
    assert isinstance(evidence.metadata, EvidenceMetadata)
    assert evidence.correlation_id is None


def test_create_evidence_with_correlation_id() -> None:
    correlation_id = EvidenceId.generate()

    evidence = Evidence(
        source=EvidenceSource.SYSTEM,
        evidence_type=EvidenceType.MARKET_DATA,
        captured_at=datetime.now(UTC),
        payload={},
        correlation_id=correlation_id,
    )

    assert evidence.correlation_id == correlation_id


def test_generated_ids_are_unique() -> None:
    first = Evidence(
        source=EvidenceSource.SYSTEM,
        evidence_type=EvidenceType.MARKET_DATA,
        captured_at=datetime.now(UTC),
        payload={},
    )

    second = Evidence(
        source=EvidenceSource.SYSTEM,
        evidence_type=EvidenceType.MARKET_DATA,
        captured_at=datetime.now(UTC),
        payload={},
    )

    assert first.id != second.id
