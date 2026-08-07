import pytest

from trading_os.common.clock import utc_now
from trading_os.domain.enums import (
    EvidenceSource,
    EvidenceType,
)
from trading_os.domain.evidence import Immutable, ImmutableSequence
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


def test_repository_round_trip_preserves_immutable_payload() -> None:
    repository = EvidenceRepository()
    factory = EvidenceFactory()

    nested_payload = {
        "symbol": "NIFTY",
        "close": 25120.50,
        "legs": [{"side": "BUY", "qty": 10}, {"side": "SELL", "qty": 5}],
    }

    evidence = factory.create(
        source=EvidenceSource.DHAN,
        evidence_type=EvidenceType.CANDLE,
        captured_at=utc_now(),
        payload=nested_payload,
    )
    repository.save(evidence)

    loaded = repository.get(evidence.id)

    # The payload survives the round-trip as an immutable value object.
    assert isinstance(loaded.payload, Immutable)
    assert isinstance(loaded.payload["legs"], ImmutableSequence)
    assert loaded == evidence

    # ... and it still resists mutation after being loaded from the database.
    with pytest.raises(TypeError):
        loaded.payload["close"] = 0
