# Architecture Rules

These rules are the non-negotiable invariants of Trading OS. They are enforced
by code, tests, and review — not by convention alone.

1. **Evidence is immutable.** Evidence envelopes (and their payloads) are
   read-only once captured. `Evidence` payloads are deeply frozen
   (`Immutable` / `ImmutableSequence`); mutation of any nested value raises
   `TypeError`.

2. **Reconstruction is deterministic.** Given the same executions, the
   reconstruction pipeline always produces identical trades. Trade IDs are
   derived deterministically (UUID5 over the sorted execution-ID set), and
   `TradeReverificationService` re-runs the pipeline to assert it.

3. **AI never invents facts.** AI runs only after deterministic
   reconstruction and analytics. It explains, summarises, and reasons — it never
   sources or edits evidence or reconstructed trades.

4. **Domain never imports infrastructure.** `domain/` has no dependency on
   persistence, providers, or the application layer. Infrastructure depends on
   the Domain.

5. **PositionReconstructor is the only reconstruction engine.** There is
   exactly one production path from executions to trades:
   `Executions → PositionReconstructor → Position → Trade.from_position`
   (exposed via `TradeReconstructionService` / `TradeReconstructor`).
   `Trade.from_executions()` is deprecated legacy and has no production callers.

6. **Derived objects are disposable.** Trades, positions, analytics, and AI
   output are all derived from evidence. Any of them can be regenerated at any
   time. Persisted `Trade` rows are a lossy projection (see ADR-001), never a
   source of truth.

7. **Evidence is the source of truth.** The permanent, immutable record of what
   happened is the evidence log (broker executions and evidence envelopes).
   Everything else is a projection.

8. **Prefer composition.** Compose behaviour from small, explicit objects
   rather than inheritance hierarchies. Application services receive their
   dependencies (dependency inversion).

9. **Avoid premature abstraction.** Introduce abstractions only when an
   existing problem demands them. YAGNI; the simplest design that satisfies
   today's requirements is preferred.

10. **Clean boundaries, no hidden wiring.** All object-graph construction is
    centralized in the composition root (`app/bootstrap/`). Entry points call
    `create_container()` and never wire dependencies inline.

---

# Violations

A violation of any rule must be treated as a regression. It should be flagged
in review and, where feasible, encoded as a test (e.g. a mutation attempt on an
`Immutable` payload raising `TypeError`) so the rule is machine-checkable.
