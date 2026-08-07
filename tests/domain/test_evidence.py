from datetime import UTC, datetime
from json import dumps, loads

import pytest

from trading_os.domain.enums import EvidenceSource, EvidenceType
from trading_os.domain.evidence import Evidence, Immutable, ImmutableSequence
from trading_os.domain.value_objects import (
    EvidenceId,
    EvidenceMetadata,
)


# --------------------------------------------------------------------------- #
# Construction & basic behaviour
# --------------------------------------------------------------------------- #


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


# --------------------------------------------------------------------------- #
# Payload immutability
# --------------------------------------------------------------------------- #


def test_payload_is_immutable() -> None:
    evidence = Evidence(
        source=EvidenceSource.SYSTEM,
        evidence_type=EvidenceType.MARKET_DATA,
        captured_at=datetime.now(UTC),
        payload={"symbol": "INFY", "price": 150.0},
    )

    assert isinstance(evidence.payload, Immutable)

    with pytest.raises(TypeError):
        evidence.payload["price"] = 100

    with pytest.raises(TypeError):
        del evidence.payload["symbol"]


def test_nested_payload_mutation_fails() -> None:
    evidence = Evidence(
        source=EvidenceSource.SYSTEM,
        evidence_type=EvidenceType.MARKET_DATA,
        captured_at=datetime.now(UTC),
        payload={
            "symbol": "NIFTY",
            "close": 25120.50,
            "nested": {"price": 100, "currency": "INR"},
            "tags": ["live", "verified"],
        },
    )

    assert isinstance(evidence.payload, Immutable)

    # Top-level mutation is rejected.
    with pytest.raises(TypeError):
        evidence.payload["price"] = 100

    # Nested mapping mutation is rejected.
    with pytest.raises(TypeError):
        evidence.payload["nested"]["price"] = 999

    # Nested sequence mutation is rejected.
    with pytest.raises(TypeError):
        evidence.payload["tags"][0] = "deleted"

    with pytest.raises(TypeError):
        evidence.payload["tags"].append("more")

    with pytest.raises(TypeError):
        del evidence.payload["nested"]["currency"]


def test_original_mutable_input_is_left_untouched_after_construction() -> None:
    """Evidence must not share a reference with the caller's mutable dict."""
    source_payload = {"symbol": "INFY", "nested": {"price": 1}}

    evidence = Evidence(
        source=EvidenceSource.SYSTEM,
        evidence_type=EvidenceType.MARKET_DATA,
        captured_at=datetime.now(UTC),
        payload=source_payload,
    )

    source_payload["symbol"] = "MUTATED"
    source_payload["nested"]["price"] = 2

    assert evidence.payload == {"symbol": "INFY", "nested": {"price": 1}}


# --------------------------------------------------------------------------- #
# Payload equality
# --------------------------------------------------------------------------- #


def test_payload_equality_with_plain_dict() -> None:
    evidence = Evidence(
        source=EvidenceSource.SYSTEM,
        evidence_type=EvidenceType.MARKET_DATA,
        captured_at=datetime.now(UTC),
        payload={"symbol": "INFY", "close": 150.0},
    )

    assert evidence.payload == {"symbol": "INFY", "close": 150.0}
    assert evidence.payload != {"symbol": "INFY", "close": 151.0}


def test_payload_equality_with_nested_structures() -> None:
    raw = {
        "symbol": "NIFTY",
        "close": 25120.50,
        "legs": [{"side": "BUY", "qty": 10}, {"side": "SELL", "qty": 5}],
    }

    evidence = Evidence(
        source=EvidenceSource.SYSTEM,
        evidence_type=EvidenceType.MARKET_DATA,
        captured_at=datetime.now(UTC),
        payload=raw,
    )

    assert evidence.payload == raw
    # Equality with a structurally identical but freshly built plain dict.
    assert evidence.payload == {
        "symbol": "NIFTY",
        "close": 25120.50,
        "legs": [{"side": "BUY", "qty": 10}, {"side": "SELL", "qty": 5}],
    }


def test_payload_equality_is_order_independent() -> None:
    evidence = Evidence(
        source=EvidenceSource.SYSTEM,
        evidence_type=EvidenceType.MARKET_DATA,
        captured_at=datetime.now(UTC),
        payload={"b": 2, "a": 1},
    )

    assert isinstance(evidence.payload, Immutable)
    assert evidence.payload == {"a": 1, "b": 2}
    assert hash(evidence.payload) == hash(Immutable({"a": 1, "b": 2}))


# --------------------------------------------------------------------------- #
# Hash safety
# --------------------------------------------------------------------------- #


def test_payload_is_hashable_and_consistent() -> None:
    payload = {"symbol": "INFY", "close": 150.0}

    evidence = Evidence(
        source=EvidenceSource.SYSTEM,
        evidence_type=EvidenceType.MARKET_DATA,
        captured_at=datetime.now(UTC),
        payload=payload,
    )

    assert isinstance(evidence.payload, Immutable)
    assert hash(evidence.payload) == hash(Immutable(payload))
    assert hash(evidence.payload) == hash(Immutable({"close": 150.0, "symbol": "INFY"}))


def test_evidence_is_hashable() -> None:
    evidence = Evidence(
        source=EvidenceSource.SYSTEM,
        evidence_type=EvidenceType.MARKET_DATA,
        captured_at=datetime.now(UTC),
        payload={"symbol": "INFY"},
    )

    assert isinstance(hash(evidence), int)


def test_immutable_sequence_is_hashable() -> None:
    seq = ImmutableSequence([1, {"x": 2}, [3, 4]])

    assert hash(seq) == hash(ImmutableSequence([1, {"x": 2}, [3, 4]]))


# --------------------------------------------------------------------------- #
# Serialization round-trip
# --------------------------------------------------------------------------- #


def test_payload_to_dict_round_trip() -> None:
    raw = {
        "symbol": "NIFTY",
        "close": 25120.50,
        "legs": [{"side": "BUY", "qty": 10}, {"side": "SELL", "qty": 5}],
        "meta": {"exchange": "NSE", "verified": True},
    }

    evidence = Evidence(
        source=EvidenceSource.SYSTEM,
        evidence_type=EvidenceType.MARKET_DATA,
        captured_at=datetime.now(UTC),
        payload=raw,
    )

    # to_dict yields a plain structure that survives a JSON round-trip.
    assert isinstance(evidence.payload, Immutable)
    round_tripped = loads(dumps(evidence.payload.to_dict()))

    assert round_tripped == raw
    # And freezing the round-tripped value reproduces an equal immutable payload.
    assert Immutable(round_tripped) == evidence.payload


def test_immutable_sequence_to_list_round_trip() -> None:
    seq = ImmutableSequence([1, {"x": 2}, [3, 4]])

    assert seq.to_list() == [1, {"x": 2}, [3, 4]]
