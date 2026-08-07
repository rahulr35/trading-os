# Sprint 1.5 — Architecture Foundation Hardening

**Objective**

Strengthen the architectural foundation after the recovery review while making
zero changes to external behaviour.

This sprint was refactoring and hardening only.

**Non-Goals (explicitly out of scope)**

- New analytics
- AI improvements
- Optimization
- New providers
- Async / concurrency
- Unit of Work pattern
- CQRS
- Event sourcing
- Dependency-injection frameworks
- Plugin systems
- Caching
- Performance tuning

## Epics

### EPIC 1 — Immutable Evidence

Introduce immutable payload types in `domain/evidence.py` (`Immutable` and
`ImmutableSequence`): read-only, hashable, deeply-frozen, and JSON-serializable
through persistence. `Evidence.__post_init__` normalises every payload into the
immutable form so the domain never holds a mutable payload. The persistence
mapper converts the deserialised DB payload to `Immutable` before constructing
the domain object, and back to a plain `dict` for storage.

### EPIC 2 — Single Reconstruction Path

Deprecate `Trade.from_executions()` (mark deprecated, update docstring, do not
delete) and confirm it has no production callers. Production reconstruction
routes exclusively through `PositionReconstructor` → `Trade.from_position`.
Migrate test helpers and closed-pair tests onto the single path; retain one
legacy-compatibility test asserting the deprecation warning.

### EPIC 3 — Clarify Trade Persistence

Write ADR-001 ("What is a persisted Trade?"). A persisted `Trade` is a **lossy
projection**, not a source of truth. Update `TradeRepository` docstrings to
state the projection contract. No implementation change.

### EPIC 4 — Composition Root

Introduce `app/bootstrap/` (`container.py`, `repositories.py`, `providers.py`,
`services.py`). All object-graph construction is centralized; entry points become
`container = create_container(); cli = container.cli()`. `TradingAnalyser`
receives its services (dependency inversion) with backward-compatible defaults.
No DI framework, no service locator.

### EPIC 5 — Configuration Cleanup

Remove remaining literals (URLs, timeouts, provider defaults) into
`config/settings.py`, all environment-overridable. Removes the
`DhanClient` `TODO(TD-005)` and the Ollama/Poolside base-URL constants.

### EPIC 6 — Documentation Recovery

Update architecture, roadmap, and recovery notes; add
`docs/ARCHITECTURE_RULES.md` and this sprint summary.

## Acceptance

- Behaviour remains unchanged.
- All tests pass.
- Architecture recovery findings are addressed (Criticals 1–3 + debt §10).
- No new technical debt is introduced.
- Documentation reflects the implementation.

## Definition of Done

`ruff` passes, `pyright` passes, `pytest` passes, documentation is updated,
no architectural regressions are introduced, recovery findings addressed,
repository is the new baseline for future feature work.
