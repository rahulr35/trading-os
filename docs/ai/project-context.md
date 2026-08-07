# Project Context

This document provides high-level context for AI coding assistants working on Trading OS.

It explains the purpose of the project, the current development stage, and the engineering mindset expected when contributing.

---

# Project Purpose

Trading OS is an evidence-driven trading intelligence platform.

Its objective is not to automate trading.

Its objective is to help traders understand:

* What happened?
* Why did it happen?
* How can they improve?
* What evidence supports that conclusion?

Artificial intelligence assists with explanations.

Deterministic software establishes the facts.

---

# Current Development Stage

Trading OS is currently in the MVP phase.

The MVP objective is:

> Explain why a historical trade succeeded or failed.

Everything implemented should contribute toward this objective or strengthen the architectural foundation required to achieve it.

---

# Current Capabilities

The current implementation includes:

* Evidence model
* Trade execution model
* Trade reconstruction (position-based)
* Trading analytics
* Performance analytics
* Persistence layer
* Repository pattern
* Prompt generation
* LLM abstraction with Gemini, OpenAI, and Ollama providers
* Fake LLM client for testing
* Deterministic trade ID generation using UUID5
* End-to-end CLI workflow
* Trade re-verification service

## LLM Integration Details

The system supports multiple LLM providers with the following priority:
1. **Gemini** (when GEMINI_API_KEY is set)
2. **OpenAI** (when OPENAI_API_KEY is set)
3. **Ollama** (local, optional)
4. **FakeLLMClient** (fallback for testing and development)

The Gemini client uses the google-genai package and supports:
- Model: gemini-2.0-flash (configurable via GEMINI_MODEL)
- Temperature: 0.7 (default, configurable)
- Max tokens: 2000 (default, configurable)

---

# Engineering Philosophy

The project follows several fundamental principles.

## Domain First

Business rules belong in the Domain.

Infrastructure supports the Domain.

---

## Deterministic Before AI

Artificial intelligence never replaces deterministic business logic.

The system first reconstructs facts.

Only then does AI explain them.

---

## Evidence First

Evidence is the source of truth.

Knowledge is derived from evidence.

Intelligence reasons over knowledge.

The architecture intentionally flows in one direction.

```text id="c2i1z5"
Evidence
    ↓

Knowledge
    ↓

Intelligence
```

---

# Current Constraints

The MVP intentionally limits scope.

Current assumptions include:

* Long positions only
* Completed trades only (no open positions at end of history)
* No position reversals
* No fees or slippage modeling

Note: Position-based reconstruction now supports scaling in/out and partial exits.

Do not expand these capabilities unless explicitly requested.

---

# Working Style

Prefer incremental progress.

Each commit should deliver one business capability.

Avoid broad refactoring.

Preserve existing architecture.

When improvements are identified but are outside the requested scope, document them as technical debt rather than implementing them immediately.

---

# Code Generation Expectations

Generated code should:

* Follow existing project conventions.
* Respect dependency direction.
* Include appropriate tests.
* Pass Ruff.
* Pass Pyright.
* Pass pytest.

Generated code should feel indistinguishable from handwritten code.

---

# Future Direction

The architecture is intentionally designed to evolve.

Planned future capabilities include:

* Market intelligence
* Supply and Demand analysis
* Decision intelligence
* Assisted execution

These features should build upon the existing architecture rather than replacing it.

---

# AI Collaboration

AI is treated as a collaborative software engineer.

Before implementing a feature, AI should understand:

* Why the feature exists.
* Where it belongs.
* Which architectural principles apply.
* What future evolution has already been planned.

When uncertain, preserving the architecture is more important than generating additional code.

---

# Success Criteria

A successful AI contribution:

* Solves the requested problem.
* Preserves architectural integrity.
* Includes appropriate tests.
* Improves maintainability.
* Leaves the project easier to understand than before.

---

# Recent Improvements

**Trade ID Determinism Fix (July 2027):**
- Fixed critical bug where explain-trade couldn't find trades shown in list-trades
- Replaced uuid4() with uuid5() for deterministic trade ID generation
- Trade IDs now based on sorted execution ID strings for consistency
- Modified explain_trade() to use get_trades() instead of fresh reconstruction
- Ensured same executions always produce identical trade IDs

**Position-Based Reconstruction (August 2026):**
- PositionReconstructor replaced simple execution-pairing as the primary algorithm
- Supports scaling in/out, partial exits, and reopen after full close
- Staly docstrings in TradeReconstructionService updated to reflect new pipeline

**Trade Re-verification (August 2026):**
- TradeReverificationService runs reconstruction twice and compares results
- Detects non-determinism in trade IDs, quantities, prices, and P&L
- 7 unit tests cover empty input, single/multiple trades, and non-determinism detection