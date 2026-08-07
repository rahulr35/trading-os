# Roadmap

This roadmap describes the planned evolution of Trading OS.

The project is intentionally developed in small, vertical slices.

Each milestone delivers a complete business capability while strengthening the architectural foundation for future work.

The roadmap is a planning document rather than a strict schedule.

Priorities may evolve as the project matures.

---

# Guiding Principles

Trading OS is built according to several long-term principles.

* Evidence before intelligence.
* Deterministic software before AI.
* Small, complete vertical slices.
* Architecture before optimization.
* Simplicity before abstraction.

Every milestone should preserve these principles.

---

# Stage 1 — Trading Intelligence (Current Focus)

**Objective**

Enable Trading OS to explain why a historical trade succeeded or failed.

This stage establishes the deterministic foundation required for all future intelligence.

### Current Progress

Completed:

* Project architecture
* Domain model
* Evidence model
* Persistence layer
* Trade execution model
* Trade reconstruction
* Trading analytics
* Performance analytics
* Repository layer
* LLM abstraction
* Project documentation

Remaining MVP work:

* Trade explanation pipeline
* Prompt builder refinement
* LLM integration
* End-to-end explanation workflow

**MVP Success Criteria**

Trading OS can reliably answer:

> Why did I lose this trade?

---

# Stage 2 — Market Intelligence

**Objective**

Provide market context for reconstructed trades.

Planned capabilities include:

* Historical candles
* Live quotes
* Multi-timeframe analysis
* Supply and Demand zones
* Technical indicators
* News integration
* Economic events
* Market session awareness

Market intelligence provides additional evidence rather than replacing existing trading evidence.

---

# Stage 3 — Decision Intelligence

**Objective**

Combine trading history with market context to generate evidence-backed recommendations.

Planned capabilities include:

* Historical setup comparison
* Confidence scoring
* Risk assessment
* Pattern recognition
* Strategy insights
* Explainable recommendations

Artificial intelligence reasons over deterministic facts produced by earlier stages.

---

# Stage 4 — Assisted Execution

**Objective**

Assist with trade execution while maintaining human control.

Planned capabilities include:

* Paper trading
* Live broker integration
* Order monitoring
* Position monitoring
* Risk controls
* Continuous learning

Trading OS remains an advisor.

The trader always retains final authority.

---

# Architectural Evolution

Several foundational improvements are planned as the platform grows.

Examples include:

* Position-based reconstruction (completed — the MVP reconstruction engine)
* Richer Evidence relationships
* Expanded Market domain
* Knowledge graph
* Multi-broker support
* Additional persistence backends

These improvements strengthen existing capabilities without changing the overall architecture.

---

# Sprint 1.5 — Architecture Foundation Hardening

**Objective**

Strengthen the architectural foundation with zero change to external
behaviour. Refactoring and hardening only — no new features, no AI
improvements, no analytics changes, no new broker integrations.

**Completed**

1. **Immutable Evidence payloads** — `Evidence.payload` is now a deeply-frozen,
   read-only, hashable value (`Immutable` / `ImmutableSequence`). Every
   mutation (top-level and nested) raises `TypeError`; persistence converts to
   the immutable form before constructing domain objects.
2. **Single reconstruction path** — `Trade.from_executions()` is deprecated
   (retained for backwards compatibility). Production reconstruction uses one
   path: `Executions → PositionReconstructor → Trade.from_position`.
3. **Trade persistence clarified** — ADR-001 records that a persisted `Trade`
   is a lossy projection, not a source of truth.
4. **Composition root** — `app/bootstrap/` centralises object-graph
   construction (`create_container().cli()`); `TradingAnalyser` now receives its
   services instead of constructing them.
5. **Configuration centralised** — provider URLs, timeouts, and default models
   moved into `config/settings.py`.
6. **Documentation recovered** — `ARCHITECTURE_RULES.md` added; architecture,
   roadmap, and recovery notes reconciled.

**Non-Goals (explicitly out of scope)**

New analytics, AI improvements, optimisation, new providers, async, Unit of
Work, CQRS, event sourcing, dependency-injection frameworks, plugin systems,
caching, and performance tuning.

**Definition of Done**

`ruff` passes, `pyright` passes, `pytest` passes, documentation is updated, no
architectural regressions, and the architecture-recovery findings are
addressed.

---

# Documentation

Documentation evolves alongside the architecture.

Major architectural changes should update:

* Vision
* Architecture
* Engineering Guidelines
* Domain documentation

The documentation should remain an accurate representation of the project.

---

# Success Philosophy

The roadmap is intentionally incremental.

Every completed milestone should leave Trading OS:

* More deterministic.
* More explainable.
* Better documented.
* Easier to extend.

Each stage should provide immediate value while preparing the foundation for the next.

The long-term vision remains unchanged:

**Evidence → Knowledge → Intelligence → Decision**
