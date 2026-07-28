# Technical Debt

This document tracks known technical debt within Trading OS.

Technical debt represents intentional engineering trade-offs made to achieve the current milestone.

Items are documented rather than hidden inside production code.

The goal is not to eliminate all technical debt immediately.

The goal is to make future improvements visible, intentional, and prioritized.

---

# Guiding Principles

Technical debt should:

* Be documented.
* Have a clear reason.
* Be independently actionable.
* Preserve the current architecture.

Features should never be blocked by unrelated refactoring.

---

# Recently Completed

## LLM Provider Integration and Provider Testing

**Status**

Completed.

**Progress**

* Gemini provider support is now implemented with the maintained `google-genai` SDK.
* Provider selection is covered by unit tests for the fallback ordering: Gemini → OpenAI → FakeLLMClient.
* Live-provider integration tests are present but guarded so they skip gracefully when credentials or runtime services are unavailable.

**Outcome**

The project now has a more resilient LLM provider layer and better regression coverage for provider selection.

---

## Deterministic Trade IDs

**Status**

Completed.

**Progress**

* Trade IDs are now generated deterministically from the underlying execution set.
* A regression test locks this behavior in so trade reconstruction remains consistent across commands.

**Outcome**

This removes the trade-ID mismatch between list-trades and explain-trade and makes downstream analysis more reliable.

---

## Position-Based Reconstruction

**Status**

In progress.

**Progress**

* Added an initial position-based reconstruction path that tracks net position changes across buys and sells.
* Partial exits now produce completed trades for the closed portion while leaving the remainder open.
* Reopening a position after a full close is now treated as a new position.
* Regression tests cover partial exits and reopen behaviour.

**Outcome**

The reconstruction layer is now more realistic for common trading sequences while remaining deterministic and testable.

---

# High Priority

## Position-Based Reconstruction

**Status**

Next recommended architectural focus after the current LLM and reconstruction hardening work.

**Current Implementation**

Trades are reconstructed directly from broker executions.

**Future Improvement**

Introduce Position reconstruction as the primary business entity.

Benefits:

* Scaling in
* Scaling out
* Partial exits
* Position reversals
* Multi-day positions

This is the highest-priority architectural improvement after the MVP.

---

## Trade Model Enrichment

The Trade model currently contains only the information required for the MVP.

Future additions include:

* Entry price
* Exit price
* Realized P&L
* Fees
* Holding duration
* Risk metrics

These values should be derived deterministically during reconstruction.

---

## Evidence Relationships

Evidence is currently stored independently.

Future work should allow explicit relationships between evidence items.

Examples include:

* Trade → Executions
* Trade → Market candles
* Trade → News
* Trade → Screenshots

This enables richer traceability and AI explanations.

---

# Medium Priority

## Test Data Builders

Current test factories satisfy the MVP but remain relatively simple.

Future improvements include:

* Fluent builders
* Nested overrides
* Better defaults
* Reduced duplication

The goal is to improve readability and scalability of the test suite.

---

## Immutable Evidence Payload

Evidence payloads currently use mutable dictionaries.

Future versions should introduce immutable payload representations to improve safety and predictability.

---

## Repository Enhancements

Repository implementations currently support the MVP requirements.

Future enhancements may include:

* Filtering
* Pagination
* Batch operations
* Optimized queries

These improvements should remain infrastructure concerns.

---

## Prompt Versioning

Prompt templates are currently maintained as application assets.

Future versions should support explicit prompt versioning to improve reproducibility and experimentation.

---

# Low Priority

## Multi-Broker Support

The current implementation assumes a single broker workflow.

Future work should introduce adapter-based broker integrations without affecting the Domain.

---

## Multiple Persistence Backends

SQLite is sufficient for the MVP.

Future versions may support additional storage backends while preserving repository interfaces.

---

## Advanced Analytics

Additional analytics may include:

* Expectancy
* Maximum drawdown
* Risk-adjusted returns
* Position sizing metrics
* Strategy performance

These are intentionally deferred until the trading foundation is complete.

---

## Supply & Demand Configuration

The stock universe builder currently uses fixed configuration values.

Future work should introduce a configurable `UniverseConfig` object supporting:

* Price range
* Maximum stocks
* Sorting
* Selection criteria

This improves flexibility without changing the overall architecture.

---

# Documentation

Whenever technical debt is identified:

* Prefer adding it here.
* Avoid leaving long-lived TODO comments in production code.

Documentation should remain the single source of truth for planned engineering improvements.

---

# Philosophy

Technical debt is not failure.

It is an intentional investment decision.

Trading OS prioritizes delivering complete business capabilities while preserving a clear path for future architectural improvements.

By documenting technical debt explicitly, the project remains transparent, maintainable, and easier to evolve over time.
