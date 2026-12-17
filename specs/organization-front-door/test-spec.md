# Test and acceptance contract

## Content checks

- Confirm `profile/README.md` names exactly the five core repositories (Graph OS, Agent Web
  UI, Agent Utilities, Epistemic Graph, Agent Connector SDK), each with its stated
  responsibility, and that the dependency direction between them (Graph OS as the entry point,
  delegating to Agent Utilities; Epistemic Graph as the durable knowledge engine; Agent
  Connector SDK governing source integration) is stated in present tense.
- Confirm Agent Terminal UI and GeniusBot appear as additional operator surfaces and are not
  counted among the "five core projects."
- Confirm `profile/README.md` lists a consistent component set and it
  link to the architecture explorer, `spec-status.html` and this repository's `CONTRIBUTING.md`;
  the profile links the bare explorer URL and no longer links `spec-status.html`.

## Link check

- Reject any `http://` or `https://` link in `profile/README.md` that does not return a successful response.
- Reject any relative link or image path in those files that does not resolve to a file in
  this repository.

## Rendering check

- Render `profile/README.md` through a GitHub-compatible Markdown renderer and confirm the
  component table, architecture image, and badge row display without broken markup.

## Acceptance evidence

Run the link check and the rendering check in a clean checkout and record the exact commit,
check output, and pass/fail result in the evidence directory. ORG-FRONT-R001 is accepted only when both
checks pass against the same merged commit; publishing this spec is not itself acceptance.

## Spec-delivery links (ORG-FRONT-R002)

- R002.1 to R002.4: `tests/test_front_door.py::test_readme_spec_delivery_links_match_the_single_list`
  must pass. It makes no network call. The test compares the README links with `SPEC_DELIVERY_PAGES`.
- `tests/test_front_door.py::test_front_doors_use_canonical_repository_and_pages_urls`
  rejects retired repository and Pages URLs after repository renames without changing package names.


## Row entries for the earlier children

- T-ORG-FRONT-R002.1: ORG-FRONT-R002.1 | Test: `tests/test_front_door.py::test_readme_spec_delivery_links_match_the_single_list`.
- T-ORG-FRONT-R002.2: ORG-FRONT-R002.2 | Test: `tests/test_front_door.py::test_readme_spec_delivery_links_match_the_single_list`.
- T-ORG-FRONT-R002.3: ORG-FRONT-R002.3 | Test: `tests/test_front_door.py::test_readme_spec_delivery_links_match_the_single_list`.
- T-ORG-FRONT-R002.4: ORG-FRONT-R002.4 | Test: `tests/test_front_door.py::test_readme_spec_delivery_links_match_the_single_list`.
- T-ORG-FRONT-R012: ORG-FRONT-R012 | Test: `tests/test_front_door.py::test_front_door_lists_each_harness_plugin` (planned). Each harness plugin has one line with its package, link and install command, and the local stdio default is stated.

## Row test entries

- T-ORG-FRONT-R001: ORG-FRONT-R001 | Test: `tests/test_front_door.py::test_component_roles_and_navigation_remain_consistent`.
- `ORG-FRONT-R014`: `tests/test_readme_showcase.py::test_showcase_questions_are_shown_and_marked` (planned): the README showcase block shows the catalogue questions with their chains, check layers, gated actions and run states, and links the full catalogue.
- `ORG-FRONT-R015`: `tests/test_readme_catalogue.py::test_catalogue_block_matches_the_manifest` (planned): the generated catalogue block matches the workspace manifest and the counts add up.
- `ORG-FRONT-R016`: `tests/test_front_door_links.py::test_every_link_matches_the_manifest` (planned): every generated front-door link matches a manifest repository and a known Pages path pattern, offline.
- `ORG-FRONT-R017`: `tests/test_readme_video.py::test_the_ecosystem_video_link_is_present_and_offline` (planned): the README links the ecosystem video and the render recipe used no tokens, no paid voice and no network.

- `ORG-FRONT-R019`: `tests/test_redirects.py::test_every_old_address_redirects_and_keeps_the_fragment`.
- `ORG-FRONT-R020`: `tests/test_redirects.py::test_no_site_pages_remain_beside_the_redirects`.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `ORG-FRONT-R014` | ORG-FRONT-R014 (a README without the showcase block fails the check) | n/a: the showcase block links the full catalogue page; the link check covers it (ORG-FRONT-R016). | n/a: the README generation is one sequential step with no concurrent writer | n/a: the block is generated whole from the catalogue; a question without a run state is marked in progress, never dropped | n/a: the generation is deterministic from the catalogue | n/a: the catalogue is small and the check reads it whole | n/a: a public page with no credentials | n/a: the block regenerates from the catalogue, and a rollback regenerates the previous README |
| `ORG-FRONT-R015` | ORG-FRONT-R015 (a manifest connector without a domain or a one line refuses at generation) | n/a: the workspace manifest is the only input and the block is generated whole. | n/a: the generation is one sequential step with no concurrent writer | n/a: the block is generated whole; a connector without links is listed without them, never half-drawn | n/a: the generation is deterministic from the manifest | n/a: the manifest is small and the check reads it whole | n/a: a public page with no credentials | n/a: the block regenerates from the manifest, and a rollback regenerates the previous README |
| `ORG-FRONT-R016` | ORG-FRONT-R016 (a broken link fails the check) | n/a: the check walks only the generated README | n/a: the check reads the generated files after generation, with no concurrent writer | n/a: the check reports every broken link in one run | n/a: the check is deterministic over the generated files | n/a: the check walks the generated files offline | n/a: a build-time check with no credentials and no network | n/a: the check reruns on every generation, and a rollback regenerates the previous files |
| `ORG-FRONT-R017` | ORG-FRONT-R017 (a README link that does not resolve to a rendered artifact fails the check) | n/a: the offline production CLI renders the video the README links; a render that needs a token, a paid voice or the network refuses. | n/a: the README generation is one sequential step with no concurrent writer | n/a: the link block is generated whole; a missing artifact fails the check, never a dead link | n/a: the render is deterministic and the link regenerates from it | n/a: the render is offline and bounded by the skill's own budgets | n/a: a public page with no credentials | n/a: the link regenerates from the rendered artifact, and a rollback removes the link with the artifact |
| `ORG-FRONT-R019` | n/a: a page that cannot be written fails the build | n/a: the front-site build runs first; a missing build leaves the old pages | n/a: one build per run | n/a: a failed build publishes nothing | n/a: rerunning rewrites the same pages | n/a: bounded by the workflow timeout | n/a: public data only | n/a: the next build replaces the pages |
| `ORG-FRONT-R020` | n/a: a page that cannot be written fails the build | n/a: the front-site build runs first; a missing build leaves the old pages | n/a: one build per run | n/a: a failed build publishes nothing | n/a: rerunning rewrites the same pages | n/a: bounded by the workflow timeout | n/a: public data only | n/a: the next build replaces the pages |
| `ORG-FRONT-R001` | n/a: the profile is a static file | n/a: the check reads the repository only | n/a: one check per run | n/a: a failing link fails the whole check | n/a: rerunning gives the same result | n/a: the link check has its own timeout | n/a: public content only | n/a: the next generation replaces the profile |
