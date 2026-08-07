from uuid import UUID

from trading_os.domain.evidence import Evidence, Immutable
from trading_os.domain.enums import EvidenceSource, EvidenceType
from trading_os.domain.market.exchange import Exchange
from trading_os.domain.market.instrument import Instrument
from trading_os.domain.market.market_symbol import MarketSymbol
from trading_os.domain.trading.trade import Trade
from trading_os.domain.trading.trade_execution import TradeExecution
from trading_os.domain.trading.trade_side import TradeSide
from trading_os.domain.value_objects import EvidenceId, EvidenceMetadata, TradeId

from trading_os.persistence.models import EvidenceRecord, TradeExecutionModel, TradeModel
from trading_os.common.clock import ensure_utc


class EvidenceMapper:
    """Maps between domain Evidence and persistence EvidenceRecord."""

    @staticmethod
    def to_record(evidence: Evidence) -> EvidenceRecord:
        payload = evidence.payload
        if not isinstance(payload, Immutable):
            payload = Immutable(payload)
        return EvidenceRecord(
            id=str(evidence.id.value),
            source=evidence.source.value,
            evidence_type=evidence.evidence_type.value,
            captured_at=evidence.captured_at,
            created_at=evidence.metadata.created_at,
            correlation_id=(
                str(evidence.correlation_id.value) if evidence.correlation_id is not None else None
            ),
            payload=payload.to_dict(),
        )

    @staticmethod
    def from_record(record: EvidenceRecord) -> Evidence:
        # Persistence may deserialize into mutable structures internally. Before
        # constructing the domain object, the payload is converted to the
        # immutable representation so the domain never receives mutable data.
        payload = Immutable(record.payload)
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
            payload=payload,
            metadata=EvidenceMetadata(
                created_at=ensure_utc(record.created_at),
            ),
        )


class TradeMapper:
    """Maps between Trade execution and persistence Trade model."""

    @staticmethod
    def to_trade_execution_model(
        execution: TradeExecution,
    ) -> TradeExecutionModel:
        return TradeExecutionModel(
            id=execution.id.value,
            order_id=execution.order_id,
            exchange_order_id=execution.exchange_order_id,
            exchange_trade_id=execution.exchange_trade_id,
            symbol=execution.instrument.symbol.value,
            exchange=execution.instrument.exchange.value,
            side=execution.side.value,
            quantity=execution.quantity,
            price=execution.price,
            executed_at=execution.executed_at,
        )

    @staticmethod
    def from_trade_execution_model(
        model: TradeExecutionModel,
    ) -> TradeExecution:
        return TradeExecution(
            id=TradeId(model.id),
            order_id=model.order_id,
            exchange_order_id=model.exchange_order_id,
            exchange_trade_id=model.exchange_trade_id,
            instrument=Instrument(
                symbol=MarketSymbol(model.symbol),
                exchange=Exchange(model.exchange),
            ),
            side=TradeSide(model.side),
            quantity=model.quantity,
            price=model.price,
            executed_at=ensure_utc(model.executed_at),
        )

    @staticmethod
    def to_trade_model(
        trade: Trade,
    ) -> TradeModel:
        return TradeModel(
            id=trade.id,
            symbol=trade.instrument.symbol.value,
            exchange=trade.instrument.exchange.value,
            side=trade.side.value,
            quantity=trade.quantity,
            entry_time=ensure_utc(trade.entry_time),
            exit_time=ensure_utc(trade.exit_time),
        )

    @staticmethod
    def from_trade_model(
        model: TradeModel,
    ) -> Trade:
        return Trade(
            id=model.id,
            instrument=Instrument(
                symbol=MarketSymbol(model.symbol),
                exchange=Exchange(model.exchange),
            ),
            side=TradeSide(model.side),
            quantity=model.quantity,
            entry_time=ensure_utc(model.entry_time),
            exit_time=ensure_utc(model.exit_time),
            executions=(),
        )
