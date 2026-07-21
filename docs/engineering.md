# Engineering Guidelines

This document defines the engineering principles used throughout Trading OS.

Every contribution should follow these guidelines to keep the project maintainable, deterministic, and easy to evolve.

---

# Development Principles

* Feature branches only.
* No direct commits to `main`.
* One business capability per commit.
* Every commit should represent a complete vertical slice whenever possible.

Every merge must pass:

```text
just check
```

The repository must remain in a releasable state after every merge.

---

# Engineering Philosophy

Trading OS is built using deterministic software engineering.

Artificial intelligence augments deterministic software—it does not replace it.

Whenever a capability can be implemented deterministically, it should be.

AI is introduced only after the underlying facts have been reconstructed, validated, and modeled.

---

# Architecture

The Domain has no dependency on Infrastructure.

Infrastructure depends on the Domain.

Business rules always point inward.

External systems are isolated behind adapters.

Persistence is an implementation detail.

---

# Domain Model

The Domain represents the business.

Business rules belong inside the Domain.

Prefer immutable domain objects.

Use frozen dataclasses and slots where appropriate.

Represent business concepts using Value Objects instead of primitive types whenever practical.

Store timestamps in UTC.

---

# Coding Standards

The project targets:

* Python 3.13
* Ruff
* Pyright (strict)
* pytest

General principles:

* Prefer explicit code over clever code.
* Keep methods small and focused.
* Prefer composition over inheritance.
* Avoid premature abstractions.
* Avoid unnecessary dependencies.
* Favor readability over brevity.

---

# Testing Philosophy

Tests are treated as first-class code.

Tests should:

* Read like business scenarios.
* Be deterministic.
* Avoid unnecessary mocking.
* Verify behavior instead of implementation details.

Shared test objects belong in `tests/helpers`.

Prefer immutable test data and use `dataclasses.replace()` when modifying existing objects.

---

# Documentation

Documentation evolves with the architecture.

Architectural decisions should be documented when they affect future development.

Technical debt is tracked in `technical-debt.md`.

Production code should not contain long-lived TODO comments.

Temporary implementation notes should become backlog items rather than remaining in source code.

---

# Commit Philosophy

Every commit should answer one architectural or business question.

Each commit should be:

* Small
* Testable
* Reviewable
* Potentially shippable

Large features should be developed as a sequence of vertical slices instead of one large implementation.

---

# MVP Focus

Every feature should move Trading OS closer to answering:

> Why did I lose this trade?

Features that do not contribute toward the MVP should be deferred unless they strengthen the project's architectural foundation.

---

# AI Collaboration

AI is used as an engineering assistant.

Architecture, design decisions, and engineering principles should remain human-driven.

Generated code must satisfy the same quality standards as handwritten code.

Every AI-generated change should:

* Pass Ruff.
* Pass Pyright.
* Pass pytest.
* Respect the documented architecture.
* Preserve dependency direction.
* Follow the project's engineering conventions.

Human judgment always has the final authority.
