# Trade Reconstruction

Trade reconstruction is the process of transforming raw broker executions into meaningful trading activity.

It is one of the foundational capabilities of Trading OS.

Every layer above the Trading domain depends on reconstruction producing deterministic, trustworthy results.

---

# Why Reconstruction Exists

Brokers report executions.

Traders think in trades.

Artificial intelligence reasons about trading decisions.

These are three different representations of the same activity.

Trading OS bridges that gap through deterministic reconstruction.

```text
Broker Executions
        │
        ▼
Trade Reconstruction
        │
        ▼
Completed Trades
        │
        ▼
Analytics
        │
        ▼
AI Explanations
```

Without reconstruction, every downstream component would need to interpret raw executions independently, leading to inconsistent results.

---

# Source of Truth

The source of truth is always the broker execution history.

Executions are immutable observations of what occurred in the market.

Everything else is derived.

Trading OS never stores manually edited trades.

Trades are reconstructed from executions.

Analytics are derived from trades.

AI explanations are derived from analytics and evidence.

The direction of information always flows forward.

```text
Executions
    ↓

Trades
    ↓

Knowledge
    ↓

Intelligence
```

Higher-level objects never become the source of truth.

---

# Current MVP

The MVP intentionally implements a simplified reconstruction algorithm.

The current implementation now uses an initial position-based reconstruction path for completed long positions. It tracks net position changes across buy and sell executions, supports partial exits by emitting a completed trade for the closed portion while keeping the remainder open, and reopens a new position when a later buy arrives after a full close.

Current assumptions:

* Long positions only
* Completed trades only (no open positions at end of history)
* No position reversals
* Scaling in/out supported (multiple buys before a sell produce one trade)
* Partial exits supported (sell partially closes, remainder stays open)
* Reopen after full close treated as a new position

These constraints reduce implementation complexity while establishing the architecture required for future evolution.

The MVP optimizes for correctness and clarity rather than completeness.

---

# Current Reconstruction Process

The reconstruction engine currently performs four deterministic steps.

## 1. Group Executions

Executions are grouped by trading instrument.

Only executions belonging to the same instrument are processed together.

---

## 2. Sort Chronologically

Executions are ordered by execution timestamp.

Chronological ordering guarantees deterministic reconstruction.

---

## 3. Validate

The grouped executions are validated.

Examples include:

* Matching instrument
* Valid execution sequence
* Supported trading pattern

Invalid execution groups are rejected.

---

## 4. Build Trade

The validated executions are transformed into a completed Trade.

The Trade becomes the canonical business representation for downstream processing.

---

# Why Not Use AI?

Trade reconstruction is deterministic.

Given the same execution history, the result should always be identical.

Artificial intelligence is intentionally excluded from this process.

AI should never decide:

* Which executions belong together
* When a trade opened
* When a trade closed
* What quantity was traded

These are business rules.

Business rules belong in deterministic software.

---

# Current Direction: Position Reconstruction

The implementation reconstructs Trades from executions via position
reconstruction. This is the MVP, and it supports advanced trading behaviour
(scaling in/out, partial exits, multiple fills) that execution pairing cannot.

```text
TradeExecution
        │
        ▼
PositionReconstructor
        │
        ▼
Position
        │
        ▼
Trade (projection)
```

The Position is the primary business entity during reconstruction.

Trades are a projection derived from completed positions.

---

# Why Position Reconstruction?

Professional trading activity rarely consists of a single entry and a single exit.

Real trading often includes:

* Scaling into positions
* Scaling out of positions
* Partial exits
* Multiple fills
* Position reversals
* Multi-day holdings

These scenarios cannot be modeled accurately using simple execution pairing.

A Position-based model naturally represents these behaviours.

---

# Position Lifecycle

Reconstruction tracks changes in net position rather than pairing executions.

Conceptually:

```text
BUY 10
Position = +10

BUY 20
Position = +30

SELL 5
Position = +25

SELL 25
Position = 0

Position Closed
        │
        ▼
Trade Created
```

The reconstruction engine focuses on changes in position size rather than isolated executions.

---

# Benefits

Moving to position-based reconstruction provides several advantages.

## Accuracy

Correctly models real trading behaviour.

---

## Extensibility

Supports additional broker types and execution patterns.

---

## Analytics

Enables richer statistics such as:

* Average entry price
* Average exit price
* Realized P&L
* Maximum exposure
* Scale-in frequency
* Scale-out frequency

---

## AI Quality

Higher-quality reconstructed facts produce more reliable AI explanations.

Improving deterministic reconstruction directly improves intelligence quality.

---

# Design Principles

The reconstruction engine follows several guiding principles.

## Deterministic

The same executions always produce the same reconstructed result.

---

## Explainable

Every reconstructed trade can be traced back to the executions that created it.

---

## Reproducible

Reconstruction should be repeatable at any time from persisted evidence.

---

## Independent

The reconstruction engine has no dependency on:

* Databases
* Brokers
* User interfaces
* Artificial intelligence

It is pure business logic.

---

# Architectural Importance

Trade reconstruction is not an implementation detail.

It is the bridge between observable evidence and business knowledge.

Everything built on top of Trading OS—including analytics, reporting, coaching, and AI explanations—depends on reconstruction producing accurate and trustworthy facts.

For this reason, reconstruction is treated as a core architectural capability rather than a utility.
