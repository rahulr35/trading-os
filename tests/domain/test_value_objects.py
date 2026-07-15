from datetime import UTC

from trading_os.domain.value_objects import (
    EvidenceId,
    EvidenceMetadata,
)


def test_generate_evidence_id() -> None:
    evidence_id = EvidenceId.generate()

    assert isinstance(evidence_id, EvidenceId)
    assert evidence_id.value.version == 7


def test_generated_evidence_ids_are_unique() -> None:
    first = EvidenceId.generate()
    second = EvidenceId.generate()

    assert first != second


def test_create_metadata() -> None:
    metadata = EvidenceMetadata.create()

    assert metadata.created_at.tzinfo is UTC


def test_metadata_is_timezone_aware() -> None:
    metadata = EvidenceMetadata.create()

    assert metadata.created_at.utcoffset() is not None
