from datetime import datetime
from typing import Any

from trading_os.domain.evidence import Evidence
from trading_os.domain.enums import EvidenceSource, EvidenceType
from trading_os.domain.value_objects import EvidenceId


class EvidenceFactory:
    """Factory responsible for creating valid Evidence objects."""

    def create(
        self,
        *,
        source: EvidenceSource,
        evidence_type: EvidenceType,
        captured_at: datetime,
        payload: dict[str, Any],
        correlation_id: EvidenceId | None = None,
    ) -> Evidence:
        return Evidence(
            source=source,
            evidence_type=evidence_type,
            captured_at=captured_at,
            payload=payload,
            correlation_id=correlation_id,
        )
