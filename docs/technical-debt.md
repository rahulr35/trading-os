# Technical Debt

Technical debt records **intentional implementation compromises** made to improve delivery speed or maintain simplicity.

It is **not** a product backlog or feature wishlist. Product features belong in the roadmap.

---

## Domain

### TD-001

**Title**

Investigate immutable `Evidence.payload` representation

**Status**

Deferred

**Context**

`Evidence.payload` currently uses `dict[str, Any]`, allowing mutation even though the `Evidence` object itself is immutable.

**Reason for Deferral**

The flexibility of JSON payloads currently outweighs the need for deep immutability.

**Possible Approaches**

* `Mapping[str, Any]`
* `MappingProxyType`
* Immutable JSON wrapper

---

### TD-002

**Title**

Migrate string enums to `StrEnum`

**Status**

Deferred

**Context**

The project currently uses `class X(str, Enum)`. Newer Python versions provide `StrEnum`, which better expresses intent and improves consistency.

**Reason for Deferral**

This is a consistency improvement with no functional benefit for the MVP.

**Target**

Convert all domain enums to `StrEnum` in a single repository-wide refactoring.

---

### TD-003

**Title**

Consolidate domain validation helpers

**Status**

Deferred

**Context**

The market domain currently performs relationship validation inline (for example, `high >= open` and `low <= close`). As additional domain objects are introduced, similar validation logic may be duplicated.

**Reason for Deferral**

Only `Candle` currently requires these validations. Introducing abstractions now would be premature.

**Trigger**

Introduce reusable comparison validation helpers once duplication appears.

**Potential Helpers**

* `require_greater_or_equal()`
* `require_less_or_equal()`
* `require_before()`
* `require_non_negative()`

---

## Architecture

### TD-004

**Title**

Introduce provider abstractions

**Status**

Deferred

**Context**

The MVP will initially integrate with a single provider to maximize delivery speed.

As additional market data providers or brokers are introduced (for example, Yahoo Finance, TradingView, or Zerodha), provider-specific implementations should be isolated behind common abstractions.

**Reason for Deferral**

The project currently targets a single provider. Introducing abstractions before a second implementation would be premature.

**Trigger**

Introduce provider abstractions when integrating the second market data provider or broker.
