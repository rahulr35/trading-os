# Domain Overview

The Domain layer represents the business of Trading OS.

It models trading concepts independently of databases, APIs, user interfaces, or artificial intelligence.

The Domain is the heart of the application.

Every other layer exists to support it.

---

# Purpose

The Domain transforms raw trading activity into structured business concepts that can be analyzed and explained.

It answers questions such as:

* What happened?
* What did the trader do?
* What position was opened?
* What trade was completed?
* What evidence supports this conclusion?

---

# Domain Flow

Trading OS processes trading activity through a deterministic pipeline.

```text
Broker Executions
        │
        ▼
TradeExecution
        │
        ▼
Trade Reconstruction
        │
        ▼
Trade
        │
        ▼
Analytics
        │
        ▼
Evidence
        │
        ▼
LLM Explanation
```

Each stage builds upon the previous one.

Higher-level concepts never replace lower-level facts.

---

# Core Domain Areas

## Evidence

Evidence represents immutable observations.

Examples include:

* Broker executions
* Market prices
* Orders
* Screenshots
* News
* AI observations

Evidence is never modified after creation.

It is the foundation of the system.

---

## Trading

The Trading domain represents user trading activity.

Current concepts include:

* TradeExecution
* Trade

Future concepts include:

* Position
* Portfolio
* Strategy

Trade reconstruction converts executions into completed trades.

Future versions will reconstruct positions before deriving trades.

---

## Market

The Market domain models the external market.

Examples:

* Instrument
* Exchange
* Quote
* Candle

Market objects describe reality.

They do not contain trading decisions.

---

## Knowledge

Knowledge is deterministic information derived from evidence.

Examples:

* Performance statistics
* Holding periods
* Win rate
* Trading patterns

Knowledge can always be regenerated.

It is never manually entered.

---

## Intelligence

The Intelligence layer consumes structured knowledge.

It provides:

* Explanations
* Recommendations
* Pattern recognition
* Risk analysis

Intelligence never becomes the source of truth.

It reasons over reconstructed facts.

---

# Domain Principles

## Business First

The Domain models business concepts, not infrastructure.

Objects should describe trading—not databases.

---

## Deterministic First

The Domain always prefers deterministic algorithms over probabilistic reasoning.

Artificial intelligence is introduced only after deterministic reconstruction has completed.

---

## Immutable Facts

Evidence represents historical facts.

Facts should not be edited after creation.

Corrections should create new evidence rather than modifying existing evidence.

---

## Explicit Modeling

Business concepts should be represented explicitly.

Prefer dedicated domain types over primitive values whenever practical.

Examples include:

* MarketSymbol
* Instrument
* EvidenceId
* TradeId

---

# Future Evolution

The current MVP reconstructs completed trades directly from broker executions.

Future versions will introduce Position reconstruction.

Trade reconstruction will then become a projection derived from completed positions.

This evolution will improve support for:

* Scale in
* Scale out
* Partial exits
* Position reversals
* Multi-day positions

without changing the overall architecture.

The deterministic pipeline remains unchanged.
