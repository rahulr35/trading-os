from uuid import UUID

from trading_os.domain.evidence import Evidence
from trading_os.domain.enums import EvidenceSource, EvidenceType
from trading_os.domain.value_objects import (
    EvidenceId,
    EvidenceMetadata,
)
# from datetime import UTC
from trading_os.persistence.models import EvidenceRecord
from trading_os.common.clock import ensure_utc


class EvidenceMapper:
    """Maps between domain Evidence and persistence EvidenceRecord."""

    @staticmethod
    def to_record(evidence: Evidence) -> EvidenceRecord:
        return EvidenceRecord(
            id=str(evidence.id.value),
            source=evidence.source.value,
            evidence_type=evidence.evidence_type.value,
            captured_at=evidence.captured_at,
            created_at=evidence.metadata.created_at,
            correlation_id=(
                str(evidence.correlation_id.value)
                if evidence.correlation_id is not None
                else None
            ),
            payload=evidence.payload,
        )

    @staticmethod
    def from_record(record: EvidenceRecord) -> Evidence:
        return Evidence(
            id=EvidenceId(UUID(record.id)),
            source=EvidenceSource(record.source),
            evidence_type=EvidenceType(record.evidence_type),
            captured_at=ensure_utc(record.captured_at),
            correlation_id=(
                EvidenceId(UUID(record.correlation_id))
                if record.correlation_id is not None
                else None
            ),
            payload=record.payload,
            metadata=EvidenceMetadata(
                created_at=ensure_utc(record.created_at),
            ),
        )