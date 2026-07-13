from dataclasses import dataclass, field
from typing import Any

from trading_os.domain.enums import EvidenceSource, EvidenceType
from trading_os.domain.value_objects import (
    EvidenceId,
    EvidenceMetadata,
)


@dataclass(frozen=True, slots=True)
class Evidence:
    """
    Immutable evidence envelope.

    Payload contains the domain-specific data.
    """

    source: EvidenceSource
    evidence_type: EvidenceType
    payload: dict[str, Any]

    id: EvidenceId = field(default_factory=EvidenceId.generate)

    metadata: EvidenceMetadata = field(
        default_factory=EvidenceMetadata.create
    )