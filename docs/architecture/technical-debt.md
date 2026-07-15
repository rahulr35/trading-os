# Technical Debt

## Domain

### TD-001
Title: Make Evidence payload immutable

Status: Deferred

Context:
Evidence.payload currently uses `dict[str, Any]`, which allows mutation even though the Evidence object itself is frozen.

Reason for deferral:
The flexibility of JSON payloads currently outweighs the need for deep immutability.

Possible approaches:
- Mapping[str, Any]
- MappingProxyType
- Immutable JSON wrapper

---

### TD-002
Title: Migrate string enums to StrEnum

Status: Deferred

Context:
Sprint 1 uses `class X(str, Enum)`.
Sprint 2 introduces `StrEnum`.

Reason for deferral:
Pure consistency improvement with no functional benefit today.

Target:
Convert all domain enums to `StrEnum` in a single refactoring commit.

### TD-003

**Title**
Consolidate domain validation helpers

**Status**
Deferred

**Context**
The market domain currently performs relationship validation inline (e.g., high >= open, low <= close). As additional domain objects are introduced, these validations may be duplicated.

**Potential Solution**
Introduce reusable validation helpers in `domain.market._validation`, for example:

- `require_greater_or_equal()`
- `require_less_or_equal()`
- `require_before()`
- `require_non_negative()`

**Reason for Deferral**
Only `Candle` currently requires these validations. Introducing abstractions now would be premature.