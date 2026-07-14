# Trading OS

Trading OS is a personal trading intelligence platform.

The goal is to build a system that collects trading data, reconstructs what happened during a trading session, and helps answer questions about trading decisions using evidence instead of assumptions.

This project is being built one feature at a time with a strong focus on clean architecture, maintainability, and simplicity.

---

## Why Trading OS?

Trading platforms provide data, but they don't always provide answers.

Questions like these are often difficult to answer:

* Why did I enter this trade?
* What changed between entry and exit?
* Was this trade part of my plan?
* How often do I repeat the same mistakes?
* What evidence supported this decision?

Trading OS aims to answer these questions by building a reliable history of every trading session before using AI to analyze it.

---

## Core Principles

The project follows a few simple principles:

* Evidence comes first.
* AI works on structured information, not raw trading data.
* Every conclusion should be traceable.
* Prefer deterministic solutions over AI whenever possible.
* Build one vertical slice at a time.
* Keep the design simple.

---

## Current Status

Trading OS is currently under active development.

Sprint 1 focused on building the project foundation, including:

* Project structure
* Development environment
* Logging
* Testing setup
* CI pipeline
* Engineering standards

The next sprint will begin implementing the first functional capability.

---

## Project Structure

```text
trading-os/
├── docs/          Project documentation
├── src/           Application source code
├── tests/         Unit and integration tests
├── scripts/       Utility scripts
└── .github/       CI workflows
```

---

## Getting Started

Clone the repository:

```bash
git clone <repository-url>
cd trading-os
```

Create a virtual environment and install the project:

```bash
uv sync
```

Run the test suite:

```bash
pytest
```

Run linting:

```bash
ruff check .
```

---

## Documentation

Project documentation can be found under the `docs/` directory.

Important documents include:

* `docs/VISION.md` – Why the project exists.
* `docs/architecture/system-overview.md` – High-level architecture.
* `docs/progress/` – Sprint summaries.
* `docs/backlog/future-ideas.md` – Ideas for future development.

---

## Project Status

This repository is being developed as a long-term engineering project.

The focus is on building a clean, maintainable platform rather than delivering features as quickly as possible.
