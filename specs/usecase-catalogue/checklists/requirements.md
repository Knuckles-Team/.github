# ORG-CATALOGUE: Requirements Checklist

Governing spec: [spec.md](../spec.md). Rows: [requirements.md](../requirements.md).

## Requirement Coverage

- [x] CHK001 `ORG-CATALOGUE-R001` Universe completeness: every manifest connector, the
  showcase-approved addition and every medulla native capability has one grounded entry.
  Verified by `tests/test_usecase_catalogue.py::test_universe_covers_the_whole_fleet`.
- [x] CHK002 `ORG-CATALOGUE-R002` Join states: every join carries EXISTS, INFERRABLE or
  MISSING with grounding evidence; every referenced join resolves. Verified by
  `tests/test_usecase_catalogue.py::test_joins_are_marked_and_grounded`.
- [x] CHK003 `ORG-CATALOGUE-R003` Question shape: 5–40 hops per question, ≥10 over 20,
  ≥3 over 30, every action approved, the flagship at 30–40 hops. Verified by
  `tests/test_usecase_catalogue.py::test_questions_chain_within_the_band_and_end_in_actions`
  and `::test_showcase_land_development_at_full_depth`.
- [x] CHK004 `ORG-CATALOGUE-R004` Coverage: zero uncovered entries; the matrix re-derives
  from the committed files. Verified by
  `tests/test_usecase_catalogue.py::test_every_universe_entry_is_exercised`.
- [x] CHK005 `ORG-CATALOGUE-R005` Gap rows: every MISSING join resolves to a proposed,
  unfiled row with owner and prefix; no orphan rows. Verified by
  `tests/test_usecase_catalogue.py::test_missing_joins_have_proposed_rows`.

## Edge Cases

- [x] CHK006 Manifest drift fails closed: the pinned connector set test fails when the
  fleet changes without a refreshed universe (R001.1).
- [x] CHK007 Unknown join states and dangling join references fail the join test (R002).
- [x] CHK008 Questions without approval steps fail the shape test (R003).
- [x] CHK009 Orphaned gap rows (no question references them) fail the gap test (R005).
