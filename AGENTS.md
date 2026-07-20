# Trading OS AI Instructions

## Goal

Trading OS is an AI-assisted trading journal and analytics platform.

Always preserve architecture and correctness over convenience.

---

## Architecture

- Clean Architecture
- Domain has zero Infrastructure dependencies
- Infrastructure depends on Domain
- Never introduce circular imports

---

## Python

- Python 3.13
- Dataclasses preferred
- pathlib over os.path
- UTC-aware datetimes only
- Type hints everywhere

---

## Quality Gate

Every completed task must satisfy:

```bash
just verify
```

This runs

- Ruff
- Pyright
- pytest

Never finish with failing checks.

---

## Testing

Whenever production code changes

- update tests
- add new tests if required

---

## Persistence

- SQLAlchemy ORM
- SQLite
- No Alembic

---

## Coding Style

Prefer

- readable
- maintainable
- explicit

Avoid

- clever abstractions
- unnecessary dependencies

---

## Git

Never commit automatically.

Explain architectural changes before making them.