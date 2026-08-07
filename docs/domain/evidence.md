# Evidence Domain

The Evidence domain is the foundation of Trading OS.

Everything the platform knows begins as evidence.

Evidence represents observable facts.

It is never an opinion, prediction, recommendation, or interpretation.

Every higher-level concept within Trading OS is derived from evidence.

---

# Purpose

The Evidence domain exists to answer one question:

> **What actually happened?**

Trading OS separates observable facts from derived knowledge.

Facts are collected once.

Knowledge can be regenerated at any time.

This separation makes the system deterministic, explainable, and reproducible.

---

# Evidence Pipeline

Every capability within Trading OS begins with evidence.

```text
External World
        │
        ▼
Evidence Collection
        │
        ▼
Evidence
        │
        ▼
Reconstruction
        │
        ▼
Knowledge
        │
        ▼
Intelligence
        │
        ▼
Decision Support
```

Evidence is the only permanent source of truth.

Everything else is derived.

---

# What Is Evidence?

Evidence is any immutable observation captured by the system.

Examples include:

* Broker executions
* Orders
* Positions
* Market prices
* Candles
* News articles
* Economic events
* Screenshots
* AI observations
* User notes

Evidence represents something that happened.

It does not explain why it happened.

---

# Characteristics

Evidence should always be:

## Immutable

Evidence never changes.

If information changes, new evidence is created.

Historical evidence remains intact.

The envelope is a frozen dataclass, and the payload is stored as an
`Immutable` mapping: a read-only, hashable, deeply-frozen value object.
Nested dictionaries and lists are recursively wrapped at construction time, so
neither the payload nor any nested value can be mutated after creation. The
persistence layer may deserialize into mutable structures internally, but it
converts to the immutable representation before constructing the domain object.

---

## Observable

Evidence must represent something that actually occurred.

Examples:

* An execution reported by a broker
* A candle published by an exchange
* A news article
* A screenshot captured by the user

Evidence should never contain assumptions.

---

## Timestamped

Every piece of evidence records when it was observed.

Time is essential for reconstructing trading activity.

---

## Traceable

Every conclusion produced by Trading OS should be traceable back to supporting evidence.

Nothing should appear without an observable source.

---

# Evidence Types

Trading OS supports multiple categories of evidence.

## Trading Evidence

Examples:

* Trade executions
* Orders
* Position updates

---

## Market Evidence

Examples:

* Quotes
* Candles
* Volume
* Corporate actions

---

## Contextual Evidence

Examples:

* News
* Economic calendars
* Earnings announcements

---

## User Evidence

Examples:

* Screenshots
* Notes
* Journal entries
* Manual observations

---

## AI Evidence

Artificial intelligence may generate observations.

Examples:

* Chart annotations
* Pattern recognition
* Extracted summaries

AI observations are stored as evidence.

They are never treated as verified facts.

Their origin remains visible.

---

# Evidence vs Knowledge

Evidence and Knowledge are intentionally different.

| Evidence        | Knowledge               |
| --------------- | ----------------------- |
| Observed        | Derived                 |
| Immutable       | Reproducible            |
| Raw facts       | Calculated information  |
| Source of truth | Generated from evidence |

Examples:

Evidence:

* Broker execution
* Candle
* News article

Knowledge:

* Win rate
* Average holding time
* Trade performance
* Supply/Demand zone
* Performance statistics

Knowledge can always be recreated from evidence.

---

# Evidence Relationships

Evidence is independent.

Relationships are created later by deterministic processing.

For example:

```text
Executions
        │
        ▼
Trade Reconstruction
        │
        ▼
Trade
```

The Trade is not evidence.

The executions are.

---

# AI and Evidence

Artificial intelligence consumes evidence.

It should never replace evidence.

AI may:

* Explain
* Summarize
* Compare
* Reason
* Recommend

AI must never invent evidence.

Every explanation should reference supporting observations.

---

# Why Evidence First?

Designing the platform around evidence provides several advantages.

## Reproducibility

The entire system can be rebuilt from stored evidence.

---

## Explainability

Every conclusion can be traced back to supporting observations.

---

## Auditability

Historical decisions remain verifiable.

No information is lost during reconstruction.

---

## Extensibility

New analytics can be added without changing stored evidence.

Future algorithms simply consume the existing evidence repository.

---

# Design Principles

The Evidence domain follows four core principles.

## Capture Once

Collect evidence once.

Reuse it everywhere.

---

## Never Modify

Evidence represents history.

History should not change.

---

## Derive Everything

Knowledge should be computed.

It should not be manually maintained.

---

## Preserve Provenance

Every piece of evidence should retain its origin.

Trading OS should always know:

* where evidence came from,
* when it was captured,
* and how it contributed to downstream knowledge.

---

# Architectural Importance

Evidence is the root of the Trading OS architecture.

Without evidence there can be:

* no reconstruction,
* no analytics,
* no intelligence,
* and no trustworthy recommendations.

Every capability within Trading OS ultimately depends on evidence remaining accurate, immutable, and traceable.

Evidence is not simply another domain.

It is the foundation upon which the entire platform is built.
