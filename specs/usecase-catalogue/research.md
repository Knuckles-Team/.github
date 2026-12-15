# ORG-CATALOGUE — Research: Use-case catalogue

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).

## Grounding

- The connector set of record is the workspace manifest; the universe pins it and the showcase-approved addition is marked (ORG-CATALOGUE-R001.1).
- The join graph grounds EXISTS in the mappings on main and INFERRABLE in the OWL rules on main; MISSING joins are curated per question need (ORG-CATALOGUE-R002).
- The question shape, the hop bands and the showcase flagship depth come from the owner direction of 2026-12-11 (ORG-CATALOGUE-R003).
- The coverage matrix is re-derived from the committed files by the contract test (tests/test_usecase_catalogue.py:1, ORG-CATALOGUE-R004).
- The proposed rows take owners and prefixes from the ecosystem boundary matrix (ORG-CATALOGUE-R005).

## Assumptions

- A-1: The workspace manifest names 97 connectors and the finance connector is the owner's showcase addition, not a manifest entry. Status: decided D-1. Decision: the test pins the manifest set of record and allows exactly the one entry marked showcase.
- A-2: Join states are judged against the mappings on main at catalogue time. Status: decided D-2. Decision: EXISTS requires a mapping on main; same class names across packs without a mapping are INFERRABLE at best and are never counted as EXISTS.
- A-3: The gap rows are proposals and filing them is the owner's act. Status: decided D-3. Decision: the rows stay proposed and unfiled until the owner runs the spec scaffolding in the owner repository.

## Gap sweep

- crud: n/a: the catalogue is committed state and the test adds no stored record
- consumers: ORG-CATALOGUE-R004 — the committed test consumes the universe and the questions
- config: n/a: the catalogue adds no knob
- docs: n/a: the catalogue files are the documentation
- observability: n/a: the catalogue is static text and the CI test is its signal
- security-privacy: n/a: no served surface or authorization check changes and the public
  text carries no host data
- performance: n/a: the whole catalogue is a few hundred kilobytes of committed text
- deploy: n/a: documentation and data only; CI runs the test
- non-goals: ORG-CATALOGUE-R005 — filing the proposed rows is the owner's act, not this
  catalogue's

## Contradictions

- same-repo: no contradiction; the catalogue is new state the repository did not hold before
- cross-repo-index: no contradiction; the proposed gap rows name no row an owner repository
  already owns
- constitution: no contradiction; the catalogue adds documentation and a contract test, no
  runtime authority
- ecosystem-boundaries: no contradiction; gap-row owners and prefixes follow the ecosystem
  boundary matrix

## Alternatives

- Alternative: file the gap rows in the owner repositories now. Rejected: the owner reviews
  before filing; the rows stay proposed and unfiled.
- Alternative: one question per connector. Rejected: cross-domain chains are the point;
  zero-uncovered coverage is the floor, not the shape.
- Alternative: generate the catalogue at CI time from the live fleet. Rejected: the
  catalogue is committed state; the test re-derives it from the committed files.

## Review

- Author: the use-case mining lane
- Reviewer: spec-readiness reviewer agent UCC-R
- R-1: The first question set left 17 connectors uncovered. Closed by: ORG-CATALOGUE-R004
- R-2: The flagship band needed three questions over 30 hops; Q5, Q9 and Q20 were extended to 32, 34 and 32 hops. Closed by: ORG-CATALOGUE-R003
- R-3: Fourteen mechanism gaps existed only in the questions; the join graph now carries all 36 MISSING joins one-to-one with the proposed rows. Closed by: ORG-CATALOGUE-R002
- R-4: The machine-readable blocks lacked the question text the test must check. Closed by: ORG-CATALOGUE-R003

## Decisions

- D-8: The use-case page's video is the ecosystem explainer video, hosted as a release asset. Reason: one video per repository is the explainer-video skill's model, and the ecosystem video is rendered from this repository's own documents. The explorer page embeds it by release asset URL at the video release cut, and the Pages deploy carries zero video bytes (PIPE-PAGES-R071). Rejected alternatives: a second render owned by the explorer builder (the builder renders question data, not video, and a second source would drift from the README); video inside the Pages artifact (the PIPE-PAGES-R068.3 path — every deploy re-uploads the whole artifact, so the fleet cost grows with every deploy). Status: decided, flagged for owner review.
