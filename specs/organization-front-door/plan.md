# ORG-FRONT — Implementation plan

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).

## Summary

The organization repository keeps the profile, the community files and the redirect pages for the old addresses. The front site itself is built in the front-site repository.

## Technical Context

- **Language/Version**: Python 3.14 for scripts; GitHub Actions workflow YAML
- **Primary Dependencies**: `pipelines_hooks.specs.generator.generate_at` from the pipelines generator checkout
- **Storage**: N/A
- **Testing**: pytest in `tests/`; no network call
- **Target Platform**: GitHub Pages built by one workflow
- **Project Type**: static site scripts
- **Performance Goals**: the workflow stays under 15 minutes
- **Constraints**: full Git history for each source checkout; no hand-edited generated page
- **Scale/Scope**: 14 repositories, about 9800 rows

## Constitution Check

The organization constitution is the one in the pipelines repository. This repository has no copy.

- I. One owner per concept: pass. The generator owns status computation; this repository only calls it.
- II. Extend before you create: pass. Rows extend the existing front-door checks.
- III. Specs describe the current state only: pass.
- V. Hard cutover, no legacy path: pass. The committed `status.json` read and the files are deleted in one change.
- XXI. Public files stay portable and neutral: pass.
- XXIV. Specifications are complete enough to implement without assumptions: pass. Every task below names files, function, test and tier.

## Project Structure

```
scripts/public_spec_report.py                          existing: read_status_documents (new function), committed_specs, render
.github/workflows/spec-status-pages.yml                existing: step order, PYTHONPATH, sparse list, export check
specs/README.md                                        existing: drop the status.json sentence
specs/*/status.json                                    existing: deleted
tests/test_public_spec_report.py                       existing
tests/test_architecture_explorer_site.py               existing
tests/test_front_door.py                               existing
```

## Phase 0: Research

- **Cause.** `committed_specs` at `scripts/public_spec_report.py:104` looks for `specs/<dir>/status.json` in `git ls-tree`. Repositories no longer commit it, so every family gets the problem text `No committed status.json` (line 129) and the state UNKNOWN. The live page shows 78 such rows.
- **Why Canopy is fine.** `GitReader.statuses` and `GitHubReader.statuses` in `scripts/architecture_explorer/sources.py` call `generate_at`, which clones at the head and computes status.
- **Generator access.** The workflow already checks out `pipelines_hooks/specs` from pipelines main in sparse cone mode, so `generator.py` is present. The generator needs full history; the source checkouts already use `fetch-depth: 0`.
- **Missing release manifests.** The same checkout omits `releases/`, so the live Canopy shows an empty release list.

The findings are in [research.md](research.md).

## Phase 1: Design

1. **Owner.** The organization repository owns the profile, the community files and the redirects; the front site belongs to the front-site repository.
2. **Cohesion.** The profile text and its link checks change together; the redirect table changes with the site address map.
3. **Dependency direction.** This repository points at the front site and never builds it.
4. **Interface depth.** none: each script has one caller.
5. **Special cases.** Every old address goes through one redirect table with no per-address branch.
6. **State.** none: the pages are static.
7. **Environment.** none: no deployment varies.

Data flow: `main` (line 450) loops over `REPOS`. For each, `committed_specs` calls `read_status_documents(repo, head)`, which calls `generate_at(str(repo), head)`. It passes each document to `evaluate_status`. `render` prints the head and the generator commit. A failure raises `StatusUncomputable`, `main` exits 1, and the deploy step does not run, so the last page stays.

The workflow runs the generator checkout first, then the render with `PYTHONPATH=generator`, then the Canopy build, then a verify step for the export, then the upload.

### Front-door rollout

1. Treat `profile/README.md` as one coordinated
   surface: a change to a component's name, repository, or responsibility updates all three
   together, plus this repository's `README.md` and `CONTRIBUTING.md` wherever they restate
   the same component list or contribution path.
2. Keep the five-core-repository framing — Graph OS, Agent Web UI, Agent Utilities, Epistemic
   Graph, and Agent Connector SDK — and its dependency direction explicit on the profile page:
   runtime gateway, browser surface, control plane, durable knowledge engine, and
   source-integration boundary. Document Agent Terminal UI and GeniusBot as additional operator
   surfaces on the same Graph OS boundary, never folded into the "five core projects" count.
3. Run a link check against every `http(s)://` and relative link on the three front-door pages
   before publishing; a badge, documentation link, or Pages cross-link that returns a
   non-success status, or a relative path with no matching file, fails the check.
4. Verify the profile page renders correctly on the GitHub organization page (the two-column
   component table, the architecture image, and the badge row) after any structural edit, since
   GitHub's Markdown renderer treats raw HTML tables and badges differently from a generic
   Markdown viewer.

No step requires a live platform deployment; the front door describes publicly released
repositories and their relationships, verifiable from the public checkouts alone.

### Spec-delivery links (ORG-FRONT-R002)

The row is the owner-side counterpart of the spec-delivery drill-down row in `Knuckles-Team/pipelines`.

- Data flow: `SPEC_DELIVERY_PAGES` (`scripts/public_spec_report.py:27`) feeds `render()` in
  `scripts/spec_delivery_links.py`. `--write` replaces the marker block in `profile/README.md`.
- Attach point: the block follows the navigation line at `profile/README.md:10`.
- Single list: the repository tuple `REPOS` and `SPEC_DELIVERY_PAGES` live in one module.
  The latter should hold only repositories whose page returns HTTP 200.


### 2026-10-25 display-brand amendment

The profile, agent front door and hand-authored site entry points display
the five approved product display names documented in `AGENTS.md`. Axil Desk
is the desktop GUI. The spec-delivery link generator renders those labels
with unchanged repository
URLs. Epistemic Graph and Arbora retain their names; package/import names,
repository slugs, spec prefixes and the `tuig` command remain unchanged.
The architecture explorer still comes from the canonical pipelines generator;
no generated architecture or spec-status output is hand-edited.


## Phase 2: Task approach

The tasks run in order. T001 to T006 fix the status bug and are the first slice. T007 to T009 publish what Canopy needs and can run in parallel with them after T003, because they edit the same workflow file and must rebase one at a time.

Each task is one child row. A standard lane implements one task in under 30 minutes with the files, function and test named here.

| Task | Row | Files to touch | Extend this | Test | Tier |
|---|---|---|---|---|---|

## Complexity Tracking

none

## Build contract

- Run `pytest tests/test_public_spec_report.py tests/test_architecture_explorer_site.py tests/test_front_door.py tests/test_requirement_progress.py`.
- Run pre-commit on the changed files. Add no baseline entry and no suppression.
- Do not hand-edit `site/spec-status.html`; CI generates it.
- Call `generate_at`; do not copy its logic.

## Production caller chain

The visitor opens `profile/README.md`, generated by `scripts/spec_delivery_links.py` and checked by `scripts/check_front_door.py`. The redirect pages come from `scripts/build_redirects.py` through `.github/workflows/redirects.yml`. No obsolete path remains.

## Cross-repo seams

- `contracts/harness-plugin-packages.md`: the harness plugin install lines, used by ORG-FRONT-R012.
- `contracts/explainer-video.md`: the explainer video, used by ORG-FRONT-R017.
