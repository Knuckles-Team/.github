# ORG-CATALOGUE — Use-case catalogue

Owner: pipelines. Cross-repo IDs: PIPE-PAGES-R071 (the video hosting rule the ecosystem video follows: release assets, never a Pages artifact).

## Delivery mapping

Component: catalogue
Part: pipelines.catalogue — Use-case catalogue

## User Scenarios & Testing

### User Story 1 - Mine cross-connector use cases until every connector is exercised (Priority: P1)

The ecosystem owner wants to see what the fleet can actually answer: a catalogue of cross-domain questions that chain 5 to 40 hops across the connectors and the engine's native capabilities, end in decisions or actions, and together exercise every connector at least once. The catalogue makes the join graph honest — every hop is marked EXISTS, INFERRABLE or MISSING against the mappings on main — and turns every MISSING join into a proposed, unfiled spec row the owner reviews before filing.

**Acceptance Scenarios**:

1. **Given** the workspace manifest names 97 connectors and one showcase-approved finance connector, **When** the coverage test reads `catalogue/universe.json`, **Then** every named connector and every medulla native capability has exactly one grounded entry and zero entries are uncovered by the questions.
2. **Given** the join graph of the catalogue, **When** the test parses every join, **Then** each join carries one of EXISTS, INFERRABLE or MISSING with grounding evidence, and every MISSING join resolves to a proposed row in `catalogue/gap-rows.md`.
3. **Given** the question set, **When** the test counts the hop bands, **Then** at least ten questions exceed 20 hops, at least three exceed 30, and the land-development showcase question (UC-Q9) sits between 30 and 40 hops at full depth.

### Edge Cases

- A connector the manifest drops or renames makes the universe test fail: the test compares the manifest's connector set with the universe entries, so drift surfaces instead of being silently absorbed.
- A question that references a join id or a gap name that does not exist fails the test; a gap row that no question references fails the test (no orphan proposals).
- A hop chain outside 5–40 hops, or a question without an approval step on its actions, fails the test.

## Requirements

- **FR-001**: The catalogue universe covers every manifest connector and every medulla native capability, with the join graph and the question set bound to it. Rows: `ORG-CATALOGUE-R001`.

## Success Criteria

- **SC-001**: The coverage matrix shows 100% of universe entries exercised by at least one question, with zero uncovered entries, and the committed test re-derives that result from the committed files. Rows: `ORG-CATALOGUE-R001`.

## Assumptions

- The workspace manifest in the repository-manager checkout is the connector set of record; the one addition (a showcase-approved personal-finance connector) is marked `showcase` in the universe and the test allows exactly that one.
- Join states are judged against the mappings on main at catalogue time; the gap rows are proposals, and filing them is the owner's decision, not this catalogue's.
