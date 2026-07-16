# Engineering Guidelines

## Development Principles

- Feature branches only.
- No direct commits to main.
- One business capability per commit.
- Every merge must pass:

```
just check
```

---

## Architecture

The Domain has no dependency on Infrastructure.

Persistence depends on the Domain.

External providers are isolated behind adapters.

---

## Documentation

Architecture documents evolve only when architecture changes.

Technical debt is tracked in `technical-debt.md`.

Production code should not contain TODO comments.

---

## Commit Philosophy

Every commit should answer one architectural or business question.

Each commit should be:

- Small
- Testable
- Potentially shippable

---

## MVP Focus

Every feature should move Trading OS closer to answering:

> Why did I lose this trade?

Features that do not contribute toward the MVP should be deferred unless they strengthen the project's foundation.

---

## AI Principles

The AI is an advisor.

It never becomes the source of truth.

Recommendations must be supported by evidence and explain their reasoning.

Human judgment always has the final authority.