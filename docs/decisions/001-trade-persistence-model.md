# ADR-001 — What Is a Persisted Trade?

- **Status:** Accepted (Sprint 1.5)
- **Date:** 2026-08-07
- **Decision-Maker:** Trading OS maintainer (architecture recovery)
- **Related:** `docs/reviews/architecture-recovery.md` (Critical 3), `docs/technical-debt.md`

---

## Context

`TradeRepository` exposes two trade-level operations:

- `save_trade(trade: Trade)` — persists a `TradeModel` (id, symbol, exchange,
  side, quantity, entry_time, exit_time).
- `list_trades() -> list[Trade]` — reloads those rows and rebuilds `Trade`
  objects with `executions=()`.

A persisted `Trade` therefore carries **no executions, no prices, no
per-execution evidence** and cannot reproduce its analytical context.

Meanwhile, the production pipeline never calls `save_trade` or `list_trades`:

- `cmd_list_trades` and `TradingAnalyser.get_trades()` reconstruct trades
  **fresh** from persisted executions via `PositionReconstructor`.
- Only **executions** are written by `TradeImportService.import_trade_history`.

The architecture (after EPIC 1) declares that **Evidence is the source of
truth**, that **Trades are derived**, and that **derived objects are
disposable**. The question is what a *persisted* `Trade` represents
relative to that contract.

---

## Question

> **What is a persisted Trade?**

Three interpretations are possible:

- **A — Cache only.** The persisted Trade is a transient, regenerable cache of
  a reconstructed trade. It can always be rebuilt from evidence.
- **B — Source of truth.** The persisted Trade is the canonical record.
  Analysis must read from it; reconstruction is a separate/optional process.
- **C — Projection.** The persisted Trade is a *lossy projection* of a
  reconstructed trade: derived from evidence, not itself evidence, and not
  sufficient on its own to reproduce the full trade.

---

## Decision

**Option C — Projection.**

A persisted `Trade` is a derived, lossy projection of a domain `Trade`. It is
neither evidence nor the system of record.

### Justification

1. **Evidence is the source of truth (EPIC 1).** The immutable `Evidence`
   envelope (and, for trading, the persisted `TradeExecution` rows) is the only
   permanent ground truth. A projection is, by definition, regenerable.
2. **Trades are derived, not observed.** `Trade` is produced by
   `PositionReconstructor` from executions. It is never imported directly from
   a broker and never manually edited. A derived object that cannot stand on its
   own (no executions/prices) cannot be a source of truth.
3. **The production write path only persists executions.** `TradeImportService`
   writes `TradeExecution`, not `Trade`. Nothing in the live pipeline writes
   `TradeModel`. A "source of truth" record that the system never writes cannot
   be the source of truth.
4. **The projection is lossy.** `TradeModel` omits executions and prices, so
   `list_trades()` cannot reproduce analytical context — exactly what a
   projection is. Keeping it labeled as "source of truth" would be a
   correctness hazard.
5. **Re-verifiability depends on evidence, not projection.**
   `TradeReverificationService` replays executions, not persisted trades. This
   only makes sense if executions — not trades — are authoritative.

### Consequences

- `save_trade` / `list_trades` remain as a **lossy projection** for display
  convenience (e.g. cached trade listings). They are **not** a reconstruction
  source.
- The canonical reconstruction path stays:
  `Evidence (executions) → PositionReconstructor → Position → Trade.from_position`,
  surfaced through `TradeReconstructionService`.
- No implementation change is required by this ADR. `TradeRepository`
  docstrings are updated to state the projection semantics explicitly, so the
  contract is enforceable in code review.
- If, in a future sprint, the projection cannot be kept in sync with the
  evidence-driven reconstruction for any workflow, it should be **removed**
  rather than "fixed" — derived objects are disposable (see
  `docs/ARCHITECTURE_RULES.md`).

---

## Alternatives Considered

- **A (Cache only).** Rejected as a description, not a design: it under-states
  the contract. "Cache" implies something that can go stale without harm to
  correctness; a *lossy* projection that people might rely on for analysis is a
  stronger, more honest label and discourages treating it as authoritative.
- **B (Source of truth).** Rejected: contradicts EPIC 1's immutability/source-of-
  truth contract for evidence, contradicts the lossless execution log being the
  recovery point, and is unsupported by the production write path (no code
  writes `TradeModel`).
