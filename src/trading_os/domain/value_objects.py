from dataclasses import dataclass
from typing import Any
from uuid import UUID

from trading_os.common.clock import utc_now
from trading_os.common.ids import new_uuid


@dataclass(frozen=True, slots=True)
class EvidenceId:
    value: UUID

    @classmethod
    def generate(cls) -> "EvidenceId":
        return cls(new_uuid())


@dataclass(frozen=True, slots=True)
class EvidenceMetadata:
    created_at: Any

    @classmethod
    def create(cls) -> "EvidenceMetadata":
        return cls(created_at=utc_now())