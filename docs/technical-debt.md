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

## Position-Based Reconstruction

**Status**

Completed.

**Progress**

* Position reconstruction is now the primary reconstruction path (`PositionReconstructor` in `position_reconstruction.py`).
* Tracks net position changes across buys and sells.
* Scales into positions (multiple buys before a sell produce a single completed trade).
* Partial exits produce completed trades for the closed portion while keeping the remainder open.
* Reopening a position after a full close is treated as a new position.
* Trades are projected from completed positions via `Trade.from_position()`.
* Regression tests cover scaling, partial exits, and reopen behaviour.
* Stale docstrings in `TradeReconstructionService` updated to reflect the new pipeline.

**Outcome**

The reconstruction layer now correctly models real trading sequences while remaining deterministic and testable. The original simple execution-pairing approach has been fully superseded.

---

## LLM Provider Integration and Provider Testing

**Status**

Completed.

**Progress**

* Gemini provider support is now implemented with the maintained `google-genai` SDK.
* OpenAI provider support added for fallback.
* Provider selection is covered by unit tests for the fallback ordering: Gemini → OpenAI → FakeLLMClient.
* Live-provider integration tests are present but guarded so they skip gracefully when credentials or runtime services are unavailable.

**Outcome**

The project now has a resilient LLM provider layer and regression coverage for provider selection.

---

## Deterministic Trade IDs

**Status**

Completed.

**Progress**

* Trade IDs are now generated deterministically from the underlying execution set using UUID5.
* A regression test locks this behavior in so trade reconstruction remains consistent across commands.

**Outcome**

This removes the trade-ID mismatch between list-trades and explain-trade and makes downstream analysis more reliable.

---

## Trade Re-verification

**Status**

Completed.

**Progress**

* `TradeReverificationService` runs reconstruction twice on identical input and compares results.
* Detects non-determinism: missing trades, unexpected trades, and signature mismatches (ID, quantity, prices, P&L).
* Produces a `ReverificationReport` with per-trade `TradeVerificationResult`.
* 7 unit tests cover empty input, single trade, multiple trades, non-determinism detection, immutability, and P&L consistency.

**Outcome**

Reconstruction determinism is now verifiable, providing confidence that the same executions always produce identical trades.

---

## Justfile Virtual Environment

**Status**

Completed.

**Progress**

* Updated `justfile` to invoke tools from `.venv/Scripts` directly instead of relying on system `python`.
* Added `PYTHONPATH=src` equivalent by using `.venv\Scripts\python -m pytest`.

**Outcome**

`just verify` now passes from any shell without manual venv activation.

---

## Immutable Evidence Payload

**Status**

Completed.

**Progress**

* The `Evidence` payload is now stored as an `Immutable` mapping: a read-only,
  hashable, deeply-frozen value object defined in `domain/evidence.py`.
* Nested dictionaries and lists are recursively wrapped at construction time,
  so `evidence.payload["price"] = 100` (and nested mutations) raise
  `TypeError`.
* `Evidence.__post_init__` normalises any supplied mapping into `Immutable`,
  so the domain never holds a mutable payload.
* The persistence mapper converts the database payload to `Immutable` before
  constructing the domain object, and back to a plain `dict` for storage.

**Outcome**

Evidence immutability is now enforced end-to-end, resolving the highest-priority
finding from the architecture recovery review.

---

## Single Reconstruction Path

**Status**

Completed.

**Progress**

* `Trade.from_executions()` is deprecated (`DeprecationWarning` + docstring)
  and retained only for backwards compatibility. It is no longer the reconstruction
  engine.
* There are no production callers of `Trade.from_executions()`; production
  reconstruction routes exclusively through `PositionReconstructor` ->
  `Trade.from_position` (via `TradeReconstructionService` / `TradeReconstructor`).
* Test helpers and closed-pair tests were migrated onto the single production
  path; the legacy method keeps one dedicated compatibility test that also
  asserts the deprecation warning.

**Outcome**

There is now exactly one production reconstruction path, eliminating the
silent-divergence risk noted in the architecture recovery review.

---

## Trade Persistence Clarified

**Status**

Completed.

**Progress**

* `docs/decisions/001-trade-persistence-model.md` records the decision: a
  persisted `Trade` is a **lossy projection**, not a source of truth.
* `TradeRepository.save_trade` / `list_trades` docstrings now state the
  projection semantics; the production write path persists only executions.

**Outcome**

The "lossy persisted trade records" finding is resolved as documentation +
contract clarification, with no behaviour change.

---

## Configuration Centralised

**Status**

Completed.

**Progress**

* Provider URLs, timeouts, and default models moved from hardcoded constants
  and TODOs into `config/settings.py` (environment-overridable).
* Removes the `DhanClient` `TODO(TD-005)` and the Ollama/Poolside base-URL
  class constants.

**Outcome**

All provider defaults now live in configuration instead of source code.

---

# High Priority

## Trade Model Enrichment

The Trade model currently contains only the information required for the MVP.

Future additions include:

* Entry price
* Exit price
* Realized P&L (per-trade, currently computed in analytics)
* Fees
* Holding duration (currently computed in prompt builder)
* Risk metrics

These values should be derived deterministically during reconstruction and stored on the Trade entity rather than recomputed in each consumer.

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
