from sqlalchemy import select
from sqlalchemy.orm import Session

from trading_os.domain.evidence import Evidence
from trading_os.domain.value_objects import EvidenceId
from trading_os.persistence.engine import get_engine
from trading_os.persistence.mapper import EvidenceMapper
from trading_os.persistence.models import EvidenceRecord


class EvidenceNotFoundError(Exception):
    """Raised when an Evidence record cannot be found."""


class EvidenceRepository:
    """Repository for persisting and retrieving Evidence."""

    def save(self, evidence: Evidence) -> None:
        print(f"Repository DB: {get_engine().url}")
        record = EvidenceMapper.to_record(evidence)

        with Session(get_engine()) as session:
            session.add(record)
            session.commit()

    def get(self, evidence_id: EvidenceId) -> Evidence:
        with Session(get_engine()) as session:
            stmt = select(EvidenceRecord).where(
                EvidenceRecord.id == str(evidence_id.value)
            )

            record = session.scalar(stmt)

            if record is None:
                raise EvidenceNotFoundError(
                    f"Evidence '{evidence_id.value}' not found."
                )

            return EvidenceMapper.from_record(record)

    def list(self) -> list[Evidence]:
        with Session(get_engine()) as session:
            stmt = select(EvidenceRecord)

            records = session.scalars(stmt).all()

            return [
                EvidenceMapper.from_record(record)
                for record in records
            ]