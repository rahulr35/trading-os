# Trading OS

Trading OS is an evidence-driven trading intelligence platform.

Its purpose is to help traders understand **what happened, why it happened, and how they can improve** by combining structured trading data, market context, and AI-powered reasoning.

The system is designed to assist decision-making—not replace it.

---

## Vision

Trading OS evolves through four stages:

1. **Trading Intelligence** — Learn from historical trades.
2. **Market Intelligence** — Understand market structure and context.
3. **Decision Intelligence** — Produce evidence-backed trading recommendations.
4. **Assisted Execution** — Execute and monitor trades safely.

The first production milestone (MVP) is:

> **Explain why a historical trade succeeded or failed.**

---

## Architecture

Trading OS follows Clean Architecture.

```text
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

The Domain contains the business rules and has no dependency on infrastructure.

---

## Repository Structure

```text
trading-os/
├── docs/
├── src/
├── tests/
├── scripts/
└── .github/
```

---

## Development

### Setup

```bash
uv sync
```

### Quality Gate

Before every commit, run:

```bash
just check
```

This executes:

- Ruff
- Ruff Format
- Pyright
- Pytest

Every merge to `main` must pass the quality gate.

---

## Documentation

Project documentation is available under `docs/`.

- `vision.md`
- `architecture.md`
- `roadmap.md`
- `engineering.md`
- `technical-debt.md`

---

## Development Principles

- Evidence over assumptions.
- One business capability per commit.
- Small vertical slices.
- Feature branches only.
- Keep the Domain independent of infrastructure.
- Record technical debt instead of leaving TODOs.

---

## License

This project is currently under active development.