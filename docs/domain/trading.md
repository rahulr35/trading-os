# Trading Domain

The Trading domain models trading activity performed by the trader.

Its responsibility is to transform low-level broker executions into meaningful business concepts that can be analyzed, explained, and eventually used for decision support.

The Trading domain contains no infrastructure concerns and performs no artificial intelligence.

It is entirely deterministic.

---

# Purpose

The Trading domain answers questions such as:

* What trades were executed?
* Which executions belong together?
* When did a trade begin?
* When did it end?
* How long was the position held?
* What profit or loss was realized?

The output of the Trading domain becomes the foundation for analytics and AI explanations.

---

# Domain Model

The Trading domain currently consists of two primary business concepts.

```text
TradeExecution
        │
        ▼
TradeReconstructor
        │
        ▼
Trade
        │
        ▼
TradeAnalytics
```

Future versions will introduce Position reconstruction.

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
Trade Projection
        │
        ▼
Analytics
```

This evolution will support scaling, partial exits, reversals, and more realistic trading behaviour.

---

# TradeExecution

TradeExecution represents a single execution reported by a broker.

It is the smallest unit of trading activity known to the system.

Typical attributes include:

* Order identifiers
* Exchange trade identifiers
* Instrument
* Side
* Quantity
* Price
* Execution timestamp

TradeExecution represents facts.

It should never contain derived information.

---

# Trade

A Trade represents a completed trading position reconstructed from one or more executions.

A Trade is not imported directly from the broker.

It is produced by the reconstruction process.

A Trade currently contains:

* Instrument
* Entry time
* Exit time
* Quantity
* Executions

Future versions will include additional derived information such as:

* Entry price
* Exit price
* Realized profit/loss
* Fees
* Holding duration
* Risk metrics

---

# Trade Reconstruction

Trade reconstruction converts broker executions into completed trades.

The current MVP performs a simplified deterministic reconstruction suitable for completed positions.

The reconstruction process:

1. Groups related executions.
2. Orders executions chronologically.
3. Validates the execution sequence.
4. Produces completed trades.

The reconstruction algorithm deliberately avoids introducing probabilistic behaviour.

---

# Analytics

Trading analytics consume reconstructed trades.

Examples include:

* Total trades
* Total quantity
* Average holding time
* Win rate
* Gross profit
* Gross loss
* Net profit

Analytics never modify trades.

They derive additional knowledge from them.

---

# Current MVP

The MVP intentionally supports a simplified trading model.

Assumptions include:

* Completed trades only
* Long positions only
* Equal entry and exit quantities
* No partial exits
* No scaling
* No position reversals

These constraints keep the reconstruction algorithm deterministic and easy to validate.

---

# Future Evolution

The simplified reconstruction algorithm is temporary.

Future versions will reconstruct Positions before deriving Trades.

Position reconstruction will support:

* Scale in
* Scale out
* Partial exits
* Multiple fills
* Position reversals
* Multi-day trades

Trade reconstruction will then become a projection over completed positions rather than operating directly on executions.

This change improves correctness without changing the surrounding architecture.

---

# Design Principles

The Trading domain follows several guiding principles.

## Deterministic

Every reconstructed trade should be reproducible from the same execution history.

---

## Immutable

Trades represent historical facts.

Once reconstructed, they should not change.

---

## Explainable

Every reconstructed trade should be traceable back to the executions that created it.

No information should appear without an observable source.

---

## Independent

The Trading domain has no dependency on:

* Databases
* Brokers
* User interfaces
* Artificial intelligence

It exists solely to model trading activity.

---

# Relationship to AI

Artificial intelligence never reconstructs trades.

Its responsibility begins only after deterministic reconstruction has completed.

The Trading domain produces facts.

The AI explains those facts.

Maintaining this separation ensures Trading OS remains transparent, reproducible, and trustworthy.
