from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, NoReturn

from trading_os.domain.enums import EvidenceSource, EvidenceType
from trading_os.domain.value_objects import (
    EvidenceId,
    EvidenceMetadata,
)


# --------------------------------------------------------------------------- #
# Immutable payload
# --------------------------------------------------------------------------- #
#
# The Evidence contract states that evidence is immutable. A frozen dataclass
# only freezes the envelope; a plain ``dict`` payload can still be mutated.
# To make the payload genuinely immutable we recursively wrap every mapping in
# :class:`Immutable` and every sequence in :class:`ImmutableSequence`.
#
# Both types are:
#
# * read-only      - any mutation raises ``TypeError``;
# * hash-safe      - content-based ``__hash__`` so payloads (and the
#                   ``Evidence`` that contains them) can be hashed;
# * JSON friendly  - :meth:`Immutable.to_dict` / :meth:`ImmutableSequence.to_list`
#                   yield plain structures the persistence layer can serialise;
# * transparent    - they implement the standard ``Mapping`` / ``Sequence``
#                   protocols, compare equal to plain ``dict`` / ``list``
#                   values, and support indexing, iteration and ``len()``.
#
# The persistence layer may deserialize into plain mutable structures; the
# mapping back into ``Immutable`` happens strictly inside the domain via
# ``Evidence.__post_init__`` and the evidence mapper.


def _freeze(value: Any) -> Any:
    """Recursively wrap mutable containers in their immutable counterparts."""
    if isinstance(value, (Immutable, ImmutableSequence)):
        return value
    if isinstance(value, Mapping):
        return Immutable(value)
    if isinstance(value, (list, tuple)):
        return ImmutableSequence(value)
    return value


def _to_mutable(value: Any) -> Any:
    """Recursively convert immutable containers (and nested mappings) back
    into plain ``dict`` / ``list`` values."""
    if isinstance(value, Immutable):
        return {key: _to_mutable(val) for key, val in value.items()}
    if isinstance(value, ImmutableSequence):
        return [_to_mutable(val) for val in value]
    if isinstance(value, Mapping):
        return {key: _to_mutable(val) for key, val in value.items()}
    if isinstance(value, list):
        return [_to_mutable(val) for val in value]
    return value


def _to_hashable(value: Any) -> Any:
    """Recursively convert an already-frozen value into a hashable form."""
    if isinstance(value, Immutable):
        return frozenset((key, _to_hashable(val)) for key, val in value.items())
    if isinstance(value, ImmutableSequence):
        return tuple(_to_hashable(val) for val in value)
    return value


class Immutable(Mapping[str, Any]):
    """
    Recursively immutable, hashable mapping.

    Acts as a read-only, deeply-frozen replacement for ``dict``. Nested
    mappings and sequences are converted to :class:`Immutable` and
    :class:`ImmutableSequence` at construction time, so the whole structure
    becomes read-only.
    """

    __slots__ = ("_data",)

    def __init__(self, data: Mapping[str, Any] | None = None) -> None:
        source: Mapping[str, Any] = data if data is not None else {}
        object.__setattr__(self, "_data", {key: _freeze(val) for key, val in source.items()})

    def __getitem__(self, key: str) -> Any:
        return self._data[key]

    def __iter__(self) -> Iterator[str]:
        return iter(self._data)

    def __len__(self) -> int:
        return len(self._data)

    # -- mutation is not supported ----------------------------------------- #

    def __setitem__(self, key: str, value: Any) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    def __delitem__(self, key: str) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    def __setattr__(self, name: str, value: Any) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    def __delattr__(self, name: str) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    def update(self, *args: Any, **kwargs: Any) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    def setdefault(self, key: str, default: Any = None) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    def pop(self, *args: Any, **kwargs: Any) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    def popitem(self) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    def clear(self) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    # -- interchange ------------------------------------------------------- #

    def to_dict(self) -> dict[str, Any]:
        """Return a plain, mutable ``dict`` representation (recursive)."""
        return _to_mutable(self)

    # -- equality & hashing ----------------------------------------------- #

    def __eq__(self, other: object) -> bool:
        if isinstance(other, (Immutable, Mapping)):
            return _to_mutable(self) == _to_mutable(other)
        return NotImplemented

    def __hash__(self) -> int:
        return hash(_to_hashable(self))

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self._data!r})"


class ImmutableSequence(Sequence[Any]):
    """
    Recursively immutable, hashable sequence.

    Acts as a read-only, deeply-frozen replacement for ``list`` / ``tuple``.
    """

    __slots__ = ("_data",)

    def __init__(self, data: Sequence[Any] | None = None) -> None:
        source: Sequence[Any] = data if data is not None else []
        object.__setattr__(self, "_data", [_freeze(val) for val in source])

    def __getitem__(self, index: int | slice) -> Any:
        if isinstance(index, slice):
            return ImmutableSequence(self._data[index])
        return self._data[index]

    def __iter__(self) -> Iterator[Any]:
        return iter(self._data)

    def __len__(self) -> int:
        return len(self._data)

    # -- mutation is not supported ----------------------------------------- #

    def __setitem__(self, index: int | slice, value: Any) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    def __delitem__(self, index: int | slice) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    def __setattr__(self, name: str, value: Any) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    def __delattr__(self, name: str) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    def append(self, *args: Any, **kwargs: Any) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    def extend(self, *args: Any, **kwargs: Any) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    def insert(self, *args: Any, **kwargs: Any) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    def remove(self, *args: Any, **kwargs: Any) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    def pop(self, *args: Any, **kwargs: Any) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    def clear(self) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    def sort(self, *args: Any, **kwargs: Any) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    def reverse(self, *args: Any, **kwargs: Any) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    def __iadd__(self, other: Any) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    def __imul__(self, other: Any) -> NoReturn:
        raise TypeError(f"{type(self).__name__} is immutable")

    # -- interchange ------------------------------------------------------- #

    def to_list(self) -> list[Any]:
        """Return a plain, mutable ``list`` representation (recursive)."""
        return _to_mutable(self)

    # -- equality & hashing ----------------------------------------------- #

    def __eq__(self, other: object) -> bool:
        if isinstance(other, ImmutableSequence):
            return _to_mutable(self) == _to_mutable(other)
        if isinstance(other, Sequence) and not isinstance(other, (str, bytes, bytearray, Mapping)):
            return _to_mutable(self) == _to_mutable(other)
        return NotImplemented

    def __hash__(self) -> int:
        return hash(_to_hashable(self))

    def __repr__(self) -> str:
        return f"{type(self).__name__}({list(self._data)!r})"


@dataclass(frozen=True, slots=True)
class Evidence:
    """
    Immutable evidence envelope.

    Payload contains the domain-specific data.

    The payload is recursively normalised into an immutable, hashable
    :class:`Immutable` mapping, so neither the envelope nor its contents can be
    mutated after construction.
    """

    source: EvidenceSource
    evidence_type: EvidenceType

    captured_at: datetime

    payload: Mapping[str, Any]

    correlation_id: EvidenceId | None = None

    id: EvidenceId = field(default_factory=EvidenceId.generate)

    metadata: EvidenceMetadata = field(default_factory=EvidenceMetadata.create)

    def __post_init__(self) -> None:
        # Guarantee the domain never holds a mutable payload: any mapping
        # supplied at construction is frozen into an Immutable representation.
        payload = self.payload
        if not isinstance(payload, Immutable):
            object.__setattr__(self, "payload", Immutable(payload))
