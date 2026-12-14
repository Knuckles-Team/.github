# ORG-CATALOGUE — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

- [x] T001 [P] [US1] ORG-CATALOGUE-R001.1 Model. Build `catalogue/universe.json` from the workspace manifest's connector set, the showcase-approved finance connector and the medulla native capabilities, each entry grounded in its repository's contracts, tool lists and ontology packs. Bound to tests/test_usecase_catalogue.py::test_universe_covers_the_whole_fleet.
- [x] T002 [P] [US1] ORG-CATALOGUE-R002 Model. Build the join graph: EXISTS from the mappings on main, INFERRABLE from the OWL rules on main, MISSING curated per question need, every join with grounding evidence. Bound to tests/test_usecase_catalogue.py::test_joins_are_marked_and_grounded.
- [x] T003 [P] [US1] ORG-CATALOGUE-R003 Author. Write the twenty questions with their hop chains, check layers, approval steps and agent graphs; render `catalogue/questions.md` with the machine-readable metadata blocks. Bound to tests/test_usecase_catalogue.py::test_questions_chain_within_the_band_and_end_in_actions and ::test_showcase_land_development_at_full_depth.
- [x] T004 [P] [US1] ORG-CATALOGUE-R004 Render. Render `catalogue/coverage.md` from the universe and the questions until zero entries are uncovered. Bound to tests/test_usecase_catalogue.py::test_every_universe_entry_is_exercised.
- [x] T005 [P] [US1] ORG-CATALOGUE-R005 Render. Render `catalogue/gap-rows.md`: every MISSING join as a proposed, unfiled row with owner and prefix per the ecosystem boundary matrix, ranked by questions unblocked. Bound to tests/test_usecase_catalogue.py::test_missing_joins_have_proposed_rows.
- [x] T006 [US1] ORG-CATALOGUE-R003 Wire. Add `tests/test_usecase_catalogue.py` and run the repository suite. Bound to tests/test_usecase_catalogue.py::test_questions_chain_within_the_band_and_end_in_actions.
- [x] T007 [US1] ORG-CATALOGUE-R001 Install. Install the fleet pre-commit hooks from `.config/pre-commit.yaml` and run them at every stage. Bound to tests/test_usecase_catalogue.py::test_universe_covers_the_whole_fleet.
- [x] T008 [US1] ORG-CATALOGUE-R006 Publish. Add `scripts/build_usecase_explorer.py` and `site/use-cases/index.html`; the Pages workflow renders the catalogue into the explorer data. Bound to tests/test_usecase_catalogue.py::test_the_explorer_renders_every_question.
