# Architecture

Trading OS follows Clean Architecture.

```
CLI
    ↓
Application
    ↓
Services
    ↓
Domain
    ↑
Persistence
```

The Domain contains business concepts and has no dependency on infrastructure.

Infrastructure depends on the Domain.

---

# Core Domains

## Evidence

Stores everything that happened.

Examples:

- Trades
- Orders
- Positions
- Market data
- AI observations
- News
- Screenshots

---

## Market

Represents market concepts.

Examples:

- Instrument
- Quote
- Candle
- Exchange

---

## Trading

Represents user trading activity.

Examples:

- Trade
- Order
- Position

---

## Knowledge

Derived information.

Examples:

- Statistics
- Patterns
- Performance metrics
- Historical reconstruction

Knowledge can always be reproduced from evidence.

---

## Intelligence

Consumes knowledge and produces reasoning.

Examples:

- Trade explanations
- Pattern detection
- Recommendations
- Risk analysis

The Intelligence layer never becomes the source of truth.

It reasons over structured evidence.

---

# Design Principles

- Domain first
- Infrastructure second
- Small vertical slices
- One business capability per commit
- Evidence over assumptions
- Simplicity before abstraction
- Technical debt is documented—not hidden in TODOs