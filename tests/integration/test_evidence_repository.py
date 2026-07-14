from trading_os.common.clock import utc_now
from trading_os.domain.enums import (
    EvidenceSource,
    EvidenceType,
)
from trading_os.persistence.repository import (
    EvidenceRepository,
)
from trading_os.services.evidence_factory import EvidenceFactory


def test_save_and_load_evidence() -> None:
    repository = EvidenceRepository()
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
    repository.save(evidence)
    
    loaded = repository.get(evidence.id)

    print("Original captured_at :", repr(evidence.captured_at))
    print("Loaded captured_at   :", repr(loaded.captured_at))

    print("Original created_at  :", repr(evidence.metadata.created_at))
    print("Loaded created_at    :", repr(loaded.metadata.created_at))

    assert loaded == evidence