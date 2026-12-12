# ORG-CATALOGUE — Implementation plan

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).

## Summary

The catalogue is data first: `catalogue/universe.json` is the single source of truth (every manifest connector, the showcase-approved addition, and the medulla native capabilities, plus the join graph), `catalogue/questions.md` carries one machine-readable metadata block per question, and `catalogue/coverage.md` and `catalogue/gap-rows.md` render from that data. The committed test re-validates all four files against each other and against the pinned connector set, so the catalogue can never drift silently from the fleet it describes.

## Technical Context

- **Language/Version**: Python 3.12 (the repository's CI interpreter); the catalogue data is JSON and markdown.
- **Primary Dependencies**: standard library only in the test (`json`, `re`, `pathlib`); the CI installs `pytest`.
- **Storage**: committed files under `catalogue/`; no database, no generated runtime state.
- **Testing**: `python -m pytest -q tests` with the pipelines generator on `PYTHONPATH` (the repository's CI command); the new test file adds no dependency.
- **Target Platform**: GitHub Actions (the repository's test workflow) and local runs through the fleet gate wrapper.
- **Project Type**: static documentation and data with a contract test.
- **Performance Goals**: the test suite stays fast; the whole catalogue is a few hundred kilobytes of committed text.
- **Constraints**: public text carries no internal hostnames, IPs, private domains, local paths or private repository names; spec rows name no third-party products; no suppressions or allowlists.
- **Scale/Scope**: 122 universe entries, 105 joins, 20 questions, 36 proposed gap rows at catalogue time.

## Constitution Check

- Spec-driven: pass — every change belongs to a row of this family; the rows are bound to tests in `tests/test_usecase_catalogue.py`.
- Tests prove behaviour: pass — the coverage test re-derives the catalogue from the committed files and fails on drift.
- No hand-written status: pass — the family carries no `status.json`; delivery state stays computed.
- Public text hygiene: pass — the catalogue names fleet repositories and engine crates only; spec rows name no third-party products.

## Project Structure

- `catalogue/universe.json` — the universe and the join graph (added).
- `catalogue/questions.md` — the questions with their metadata blocks (added).
- `catalogue/coverage.md` — the coverage matrix (added).
- `catalogue/gap-rows.md` — the proposed, unfiled gap rows (added).
- `tests/test_usecase_catalogue.py` — the contract test (added).
- `specs/usecase-catalogue/` — this family (added).

## Phase 0: Research

The unknowns and their resolutions are in [research.md](research.md).

## Phase 1: Design

- **Owner.** The organisation repository owns the catalogue: it is cross-repository documentation, and no single connector or engine repository owns it.
- **Cohesion.** One family, five leaf rows: universe, joins, questions, coverage, gap rows. Each row has one test.
- **Dependency direction.** The test reads the catalogue files only; the catalogue files are generated from the fleet's own repositories at catalogue time and never reach back into them at test time.
- **Interface depth.** The metadata blocks are the interface: the prose renders for humans, the JSON re-validates for the test.
- **Special cases.** The one connector the manifest does not name (the showcase-approved finance connector) is marked `showcase` and is the only allowed addition.
- **State.** No runtime state; the files are committed state.
- **Environment.** Python 3.12 with pytest, the repository's existing CI command.

## Phase 2: Task approach

Tasks follow the rows, producer first.

## Complexity Tracking

none

## Build contract

- `python -m pytest -q tests` (the repository's CI command, with the pipelines generator on `PYTHONPATH`) — must pass.
- `python scripts/check_front_door.py` — the repository's front-door check — must stay green.
- The fleet pre-commit hooks from `templates/pre-commit.yaml` (installed through `.config/pre-commit.yaml`) — must pass at every stage.

## Production caller chain

The entry point is the repository's test workflow: `.github/workflows/tests.yml` runs `python -m pytest -q tests` on every push and pull request; the effect boundary is the catalogue contract — a drift in `catalogue/universe.json`, `catalogue/questions.md`, `catalogue/coverage.md` or `catalogue/gap-rows.md` fails `tests/test_usecase_catalogue.py` and the push.

## Cross-repo seams

none
