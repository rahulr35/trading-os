# System Overview

## Overview

Trading OS is built as a pipeline.

Each stage has a single responsibility and produces the input for the next stage.

```text
Trading Data
      │
      ▼
Evidence Collection
      │
      ▼
Evidence Store
      │
      ▼
Reconstruction
      │
      ▼
Knowledge
      │
      ▼
AI Reasoning
      │
      ▼
Reports & Insights
```

The system always moves from raw data to structured knowledge before AI is involved.

---

## System Components

### Evidence Collection

The collector gathers data from external sources such as brokers and market data providers.

Its responsibility is to collect information accurately without changing it.

---

### Evidence Store

The evidence store keeps the collected data in its original form.

Evidence is treated as immutable so it can always be used to reconstruct past events.

---

### Reconstruction

The reconstruction layer recreates what happened during a trading session.

This includes rebuilding trades, positions, timelines, and other events from the stored evidence.

---

### Knowledge

The knowledge layer identifies patterns, observations, and metrics from reconstructed trading sessions.

Unlike evidence, knowledge is derived information.

---

### AI Reasoning

AI operates only on structured knowledge.

Its role is to answer questions, explain decisions, and provide insights.

AI does not replace deterministic calculations or become the source of truth.

---

## Design Principles

The architecture follows a few simple rules.

* Keep each component focused on one responsibility.
* Evidence should never be modified.
* Prefer deterministic processing over AI.
* Build capabilities incrementally.
* Keep components loosely coupled.

---

## Current Status

The overall architecture has been defined.

Implementation is being completed one vertical slice at a time, starting from the foundation and moving upward through the pipeline.
