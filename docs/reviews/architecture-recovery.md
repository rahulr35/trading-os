# Architecture Recovery Review

## 1. Executive Summary

The repository is in good shape for an MVP-grade Clean Architecture codebase. The quality gate passes (`just verify`: Ruff, Pyright, pytest), the domain is mostly isolated from infrastructure, and the main execution path is deterministic-first: import executions → reconstruct trades → compute analytics → optionally ask an LLM to explain the reconstructed facts.

The main recovery concern is not structural collapse; it is drift between the project’s stated principles and a few implementation details. The most important gap is the Evidence model: the code and persistence layer still treat evidence payloads as mutable dictionaries, which conflicts with the documented “evidence is immutable” rule. The second concern is duplicated reconstruction logic: `Trade.from_executions()` remains available and used in tests/helpers, while production reconstruction now routes through `PositionReconstructor`. That is manageable, but it is a maintenance hazard and a source of future inconsistency.

Overall verdict: architecturally sound, but not yet fully recovered to the project’s own evidence-first standard.

## 2. Repository Health

Positive signals:

- `just verify` passes cleanly: 85 passed, 4 skipped.
- Type checking is strict and clean.
- The codebase has a clear layered shape: CLI → app → services → domain, with persistence and providers outside the domain.
- Tests cover domain behavior, persistence, providers, and the app orchestrator.

Weak signals:

- Some legacy or transitional code remains in the domain layer.
- Several implementation details are more permissive than the documentation implies.
- The repo still contains explicit debt markers, which is acceptable, but a few are architectural rather than cosmetic.

## 3. Architecture Review

The architecture is mostly aligned with Clean Architecture:

- `src/trading_os/domain` does not import infrastructure.
- `src/trading_os/persistence` depends on domain types and mappers.
- `src/trading_os/app` orchestrates services and repositories.
- `src/trading_os/cli` stays at the edge and wires dependencies together.

Dependency direction is largely correct. I did not find a direct domain-to-infrastructure import leak.

The main architectural weakness is that the application layer and CLI are doing a fair amount of composition work directly. That is not a violation, but it means the “composition root” is spread across multiple entry points instead of being centralized. This is acceptable for the current size, but it will become harder to reason about as more brokers, repositories, and analyzers are added.

Another minor issue: the repository layer is stateful through `get_engine()` and `Session(get_engine())` calls inside methods. That keeps the surface simple, but it makes testing and lifecycle control less explicit than a repository that receives a session or unit-of-work boundary.

## 4. Domain Review

The domain model is mostly strong:

- `TradeExecution`, `Trade`, `Position`, and market value objects are immutable dataclasses.
- Domain types are explicit and typed.
- UTC handling is normalized through helpers.

The main problem is Evidence.

`Evidence` is documented as immutable, but its `payload` field is a plain `dict[str, Any]`. That means the envelope is frozen, but the payload object itself is mutable. This is a real mismatch between the architecture docs and the implementation.

There is also a domain duplication issue:

- `Trade.from_executions()` still exists and is used in tests/helpers.
- Production reconstruction now uses `PositionReconstructor` and then `Trade.from_position()`.

That split is risky because it leaves two ways to derive a trade. Even if only one path is “official,” the other path remains executable and can diverge silently.

## 5. Persistence Review

Persistence is serviceable and correctly isolated from the domain.

Strengths:

- SQLAlchemy is confined to the persistence layer.
- ORM models are straightforward.
- Mapping between domain and persistence is explicit.

Weaknesses:

- `EvidenceRecord.payload` is stored as a mutable JSON object, which mirrors the domain mutability problem instead of correcting it.
- `TradeRepository.save_trade()` and `TradeRepository.list_trades()` persist and reload a `Trade` without executions, so the stored trade record is lossy. That may be acceptable for display, but it is not suitable as a reconstruction source of truth.
- Repository methods open sessions internally, which reduces composability and makes transactional boundaries harder to control.

The persistence layer is not broken, but it is not yet a strong enforcement point for immutability or reconstruction fidelity.

## 6. Reconstruction Review

This is one of the stronger parts of the repo.

`TradeReconstructionService` now delegates to `PositionReconstructor`, and `PositionReconstructor` handles the important MVP cases:

- scaling in,
- partial exits,
- reopening after a full close,
- deterministic order by execution time.

That is the right direction. The re-verification service is also a good architectural move: it validates determinism by replaying the same executions twice and comparing signatures.

Two cautions:

- The reconstruction logic currently appears to support the long-position workflow only. That is fine if the MVP is explicitly long-only, but it should be stated as a boundary, not left implicit.
- `Trade.from_executions()` is now legacy reconstruction logic and should be treated as such.

## 7. Knowledge & AI Review

The AI boundary is mostly correct.

The system reconstructs trades and computes analytics before asking an LLM to explain them. That matches the documented “deterministic before AI” principle.

The `LLMClient` protocol is a clean seam, and provider selection is isolated at the edge.

The main concern is not AI placement; it is prompt and data hygiene:

- The prompt layer depends on summary objects that are derived from domain trades, which is good.
- But the evidence contract underneath is still mutable, so the AI is standing on a weaker foundation than the docs claim.

The architecture is using AI as an interpreter, not a fact source. That part is correct.

## 8. Test Review

The test suite is broad and relevant.

Evidence from the quality gate:

- 85 tests passed.
- 4 tests were skipped because they require live external services.

Coverage includes:

- domain models,
- reconstruction,
- persistence,
- provider selection,
- orchestrator behavior,
- CLI/bootstrap behavior,
- verification of deterministic reconstruction.

The test suite is good enough for the current scale. The main improvement opportunity is to de-emphasize legacy paths in tests where possible, especially `Trade.from_executions()`, so the suite reflects the production architecture more accurately.

## 9. Documentation Review

Documentation quality is high. The repo has clear documents for:

- architecture,
- vision,
- engineering principles,
- roadmap,
- technical debt,
- evidence/domain concepts.

The documentation is generally aligned with the implementation.

The one important mismatch is evidence immutability: the docs say evidence is immutable and the source of truth, but the implementation still allows mutable payload data. That should be resolved or explicitly documented as a known limitation.

## 10. Technical Debt

Current debt items that matter architecturally:

1. Mutable evidence payloads
   - The biggest mismatch with the evidence model.

2. Duplicate trade reconstruction API
   - `Trade.from_executions()` is legacy and should not remain a parallel path indefinitely.

3. Lossy persisted trade records
   - `TradeRepository` persists trades without executions, which weakens reconstruction fidelity.

4. Repository lifecycle control
   - Session management is hidden inside repository methods.

5. Hard-coded broker base URL
   - `DhanClient.BASE_URL` is still a constant with a TODO to move it to configuration.

## 11. Critical Issues

### Critical 1: Evidence immutability is not actually enforced

`Evidence` is frozen, but its payload is a mutable dictionary. That contradicts the architecture contract and means evidence can still be mutated indirectly after creation. Since evidence is supposed to be the permanent source of truth, this is the highest-priority issue.

**Resolution (Sprint 1.5):** The payload is now stored as an `Immutable`
read-only, hashable mapping defined in `domain/evidence.py`. Nested mappings
and sequences are recursively wrapped at construction time, so every
mutation attempt (top-level and nested) raises `TypeError`.
`Evidence.__post_init__` normalises any supplied mapping into `Immutable`, and
the persistence mapper converts the deserialised database payload to
`Immutable` *before* constructing the domain object, so the domain never
receives mutable payloads. Behaviour is unchanged for all callers.

### Critical 2: Two reconstruction paths exist

Production uses `PositionReconstructor`, but `Trade.from_executions()` is still available and used in tests/helpers. That keeps a second, older reconstruction path alive. This is not just cleanup debt; it is a correctness risk because future changes may update one path and not the other.

**Resolution (Sprint 1.5):** `Trade.from_executions()` is now **deprecated**
(`DeprecationWarning` + updated docstring) and retained only for backwards
compatibility — it is not deleted. It has **no production callers**; production
reconstruction routes exclusively through `PositionReconstructor.reconstruct()`
→ `Trade.from_position()` via `TradeReconstructionService` /
`TradeReconstructor`. Test helpers and closed-pair tests were migrated onto the
single production path; one dedicated compatibility test retains coverage of the
deprecated method. There is now exactly one production reconstruction path:
`Evidence → PositionReconstructor → Trade`.

### Critical 3: Persisted trade records are lossy

`TradeRepository.list_trades()` reconstructs `Trade` objects without executions. That means persisted trades are not sufficient to reproduce the full analytical context. For an evidence-driven system, that is an architectural limitation that should be addressed or removed.

**Resolution (Sprint 1.5):** Clarified by decision record
`docs/decisions/001-trade-persistence-model.md`: a persisted `Trade` is a
**lossy projection**, not a source of truth. The production write path
persists only executions; `save_trade` / `list_trades` are a lossy display
cache that is not used by any CLI command (trades are always reconstructed from
executions). `TradeRepository` docstrings now state this contract. No
behaviour change.

## 12. Sprint 2 Readiness

Verdict: conditionally ready.

The repo is ready to continue into Sprint 2 only if Sprint 2 starts with architecture hardening rather than new features. The minimum recovery work should be:

- make evidence payloads immutable or wrap them in an immutable representation,
- retire or explicitly deprecate `Trade.from_executions()`,
- clarify the source of truth for persisted trades,
- keep reconstruction deterministic and covered by tests,
- move remaining configuration literals out of provider code.

If Sprint 2 is expected to add new market intelligence features without addressing the evidence contract first, the architecture will drift further from the project’s own principles.

---

## 13. Sprint 1.5 Resolution Summary

Sprint 1.5 was a refactoring-and-hardening sprint. Behaviour is unchanged; the
quality gate stays green. The recovery findings were addressed as follows.

### Critical Issues

| # | Finding | Resolution |
|---|---------|------------|
| 1 | Evidence payload mutability | EPIC 1: `Immutable` / `ImmutableSequence` in `domain/evidence.py`; persistence converts to `Immutable` before domain construction. |
| 2 | Two reconstruction paths | EPIC 2: `Trade.from_executions()` deprecated (kept for compat); production uses `PositionReconstructor` → `Trade.from_position` only. |
| 3 | Lossy persisted trade records | EPIC 3: ADR-001 clarifies persisted `Trade` is a lossy projection; docstrings updated. |

### Technical Debt items (§10)

| # | Item | Status |
|---|------|--------|
| 1 | Mutable evidence payloads | Resolved (EPIC 1). |
| 2 | Duplicate trade reconstruction API | Resolved (EPIC 2 — deprecated, no production callers). |
| 3 | Lossy persisted trade records | Resolved (EPIC 3 — documented as projection). |
| 4 | Repository lifecycle control | Documented in ADR-001; session handling is intentionally kept simple for the MVP (see "Non-Goals": no Unit of Work). |
| 5 | Hard-coded broker base URL | Resolved (EPIC 5 — moved to configuration). |

### Additional hardening

* EPIC 4: composition root introduced (`app/bootstrap/`) — object-graph
  construction centralised; `TradingAnalyser` now receives its services.
* EPIC 5: provider URLs, timeouts, and default models moved into
  `config/settings.py` (environment-overridable).
* EPIC 6: `docs/ARCHITECTURE_RULES.md` and a sprint summary added.

### Sprint 2 Readiness

Verdict: **ready.** All five minimum-recovery items from §12 are addressed,
evidence is immutable, a single reconstruction path exists, and configuration
is centralised.

