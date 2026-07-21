# AI Developer Guide

This document describes how AI coding assistants should contribute to Trading OS.

Its purpose is to help AI generate code that follows the project's architecture, engineering principles, and long-term vision.

This guide applies to all AI-assisted development.

---

# Primary Objective

AI should accelerate implementation without changing the architecture.

The architecture, business rules, and long-term direction are determined by human decisions.

AI assists with implementation.

It does not redesign the project.

---

# Understand Before Coding

Before generating code, understand:

* The project vision
* The architecture
* The current MVP scope
* The engineering guidelines

When uncertain, prefer asking questions over making architectural assumptions.

---

# Respect the Architecture

The documented architecture takes priority over generated code.

Never introduce dependencies that violate the architecture.

In particular:

* Domain must not depend on Infrastructure.
* Business rules belong in the Domain.
* Infrastructure implements interfaces defined by the Domain.
* Persistence is an implementation detail.

If a requested implementation conflicts with these principles, preserve the architecture.

---

# Deterministic Before AI

Trading OS is deterministic first.

Artificial intelligence augments deterministic software.

Never replace deterministic business rules with LLM reasoning.

AI begins only after:

* Evidence has been collected.
* Facts have been reconstructed.
* Knowledge has been derived.

---

# Preserve Business Concepts

Use existing business concepts whenever possible.

Examples include:

* Evidence
* TradeExecution
* Trade
* Instrument
* MarketSymbol
* Position (future)

Avoid introducing duplicate concepts.

If a new business concept is required, discuss it before implementation.

---

# Coding Standards

Generate code that follows the existing project conventions.

Prefer:

* Small methods
* Explicit logic
* Readable code
* Composition over inheritance
* Immutable domain objects

Avoid:

* Clever implementations
* Premature abstractions
* Unnecessary dependencies
* Large refactors unrelated to the requested task

Consistency is preferred over novelty.

---

# Testing

Every business capability should include tests.

Tests should:

* Read like business scenarios.
* Be deterministic.
* Verify behavior rather than implementation.

Shared builders belong under:

```text id="d4e9d1"
tests/helpers/
```

Use immutable objects and `dataclasses.replace()` where appropriate.

---

# Documentation

When architecture changes:

* Update the relevant documentation.
* Keep documents synchronized with implementation.

Do not introduce long-lived TODO comments into production code.

Known future work belongs in:

```text id="ix91dv"
technical-debt.md
```

---

# Working with Technical Debt

Do not solve unrelated technical debt while implementing a feature.

Instead:

* Complete the requested capability.
* Document improvements separately.
* Preserve existing behavior.

Small, focused improvements are preferred over broad refactoring.

---

# MVP Philosophy

The current objective is:

> Explain why a historical trade succeeded or failed.

When multiple implementations are possible:

Prefer the solution that moves the MVP forward.

Do not implement speculative future features.

Build the smallest complete solution.

---

# Position Reconstruction

The current MVP reconstructs Trades directly from broker executions.

This is intentional.

Future versions will reconstruct Positions first.

Do not prematurely implement position reconstruction unless explicitly requested.

Current work should remain compatible with that future evolution.

---

# Git Philosophy

Contributions should fit naturally into the existing commit strategy.

Each commit should represent one business capability.

Avoid combining unrelated features into a single change.

---

# AI Collaboration Principles

When contributing to Trading OS:

Understand before coding.

Preserve the architecture.

Prefer deterministic software.

Generate readable code.

Write accompanying tests.

Respect existing conventions.

Leave the project simpler than you found it.

---

# Final Principle

Trading OS values correctness over cleverness.

Deterministic facts always come before artificial intelligence.

The responsibility of AI is to explain the truth—not to invent it.
