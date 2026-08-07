# Architecture

Trading OS follows a layered architecture inspired by Clean Architecture.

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

The Domain contains the business model and has no dependency on infrastructure.

Infrastructure depends on the Domain.

Business rules always point inward.

---

# Architectural Flow

Trading OS transforms raw trading activity into actionable intelligence through a deterministic pipeline.

```
Broker Executions
        │
        ▼
Persistence
        │
        ▼
Evidence
        │
        ▼
PositionReconstructor → Trade
        │
        ▼
Knowledge & Analytics
        │
        ▼
Prompt Builder
        │
        ▼
LLM
        │
        ▼
Trading Intelligence
```

The system always reconstructs facts before asking an AI to interpret them.

---

# Core Domains

## Evidence

Evidence represents everything that happened.

Examples:

* Trades
* Orders
* Positions
* Market data
* AI observations
* News
* Screenshots

Evidence is immutable.

Evidence is the source of truth.

Everything else can be reconstructed from evidence.

---

## Market

Represents market concepts.

Examples:

* Instrument
* Quote
* Candle
* Exchange

The Market domain describes the external market without making trading decisions.

---

## Trading

Represents user trading activity.

Examples:

* TradeExecution
* Trade
* Position

The Trading domain models what the trader actually did.

Trade reconstruction transforms executions into completed trades via position
reconstruction. The single, canonical path is:

```text
Executions (Evidence)
        │
        ▼
PositionReconstructor
        │
        ▼
Position
        │
        ▼
Trade (from_position)
```

`PositionReconstructor` is the only reconstruction engine. `Trade.from_executions()`
is deprecated legacy (retained for backwards compatibility only); production
routes through `PositionReconstructor` → `Trade.from_position`.

---

## Knowledge

Knowledge represents deterministic information derived from evidence.

Examples:

* Trading statistics
* Performance metrics
* Holding times
* Historical reconstruction
* Trading patterns

Knowledge can always be regenerated from evidence.

---

## Intelligence

The Intelligence layer consumes structured knowledge and produces reasoning.

Examples:

* Trade explanations
* Pattern detection
* Risk analysis
* Recommendations
* Coaching

The Intelligence layer is never the source of truth.

It explains facts.

It never creates facts.

---

# Design Principles

## Domain First

Business rules belong in the Domain.

Infrastructure exists to support the Domain.

---

## Deterministic Before AI

Every capability should first be implemented deterministically whenever possible.

Artificial intelligence augments deterministic software.

It does not replace it.

---

## Vertical Slice Development

Each commit should deliver one complete business capability.

Features are developed end-to-end instead of layer-by-layer.

---

## Evidence Over Assumptions

Every conclusion should be traceable back to observable evidence.

Unknown information should remain unknown.

The system must never invent facts.

---

## Simplicity Before Abstraction

The simplest design that satisfies today's requirements is preferred.

Abstractions are introduced only when they solve an existing problem.

---

## Technical Debt is Intentional

Known limitations are documented in the Technical Debt backlog.

Production code should not accumulate hidden TODOs.

---

# Current MVP (v0.1)

The current MVP supports:

* Trade execution persistence
* Trade reconstruction (position-based)
* Trading analytics
* Performance analytics
* AI prompt generation (portfolio and individual trade)
* LLM abstraction (Gemini, OpenAI, Ollama, Fake fallback)
* End-to-end command-line analysis
* Trade re-verification

This establishes the architectural foundation for future market intelligence and decision intelligence capabilities.
