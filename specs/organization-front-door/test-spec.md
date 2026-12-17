# Test and acceptance contract

## Content checks

- Confirm `profile/README.md` names exactly the five core repositories (Graph OS, Agent Web
  UI, Agent Utilities, Epistemic Graph, Agent Connector SDK), each with its stated
  responsibility, and that the dependency direction between them (Graph OS as the entry point,
  delegating to Agent Utilities; Epistemic Graph as the durable knowledge engine; Agent
  Connector SDK governing source integration) is stated in present tense.
- Confirm Agent Terminal UI and GeniusBot appear as additional operator surfaces and are not
  counted among the "five core projects."
- Confirm `site/index.html` and `site/skills.html` list a consistent component set and both
  link to the architecture explorer, `spec-status.html` and this repository's `CONTRIBUTING.md`;
  the profile links the bare explorer URL and no longer links `spec-status.html`.

## Link check

- Reject any `http://` or `https://` link in `profile/README.md`, `site/index.html`, or
  `site/skills.html` that does not return a successful response.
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

## Canonical architecture explorer (ORG-FRONT-R003)

- R003.1: `tests/test_architecture_explorer_site.py::test_site_workflow_builds_the_explorer_on_a_schedule`
  reads the workflow and makes no network call.
- R003.2: `tests/test_front_door.py::test_front_door_links_the_explorer_at_the_top_level` reads the
  profile and README.
- R003.3: `python scripts/check_front_door.py` checks the live explorer URL; the recorded result is
  `evidence/links.json`.

## Agent contributability (ORG-FRONT-R004 to R007)

- ORG-FRONT-R004: `tests/test_requirement_progress.py::test_v2_verified_and_landed_count_as_delivered`, `::test_v2_sha_off_main_or_missing_demotes_with_a_reason`, `::test_v2_verified_needs_tests_and_unknown_states_are_rejected`, `::test_v2_retired_is_closed_and_leaves_the_denominator`; `tests/test_public_spec_report.py::test_v2_committed_specs_counts_verified_and_demotes_off_main`. No network call.
- ORG-FRONT-R005: `tests/test_public_spec_report.py::test_v2_committed_specs_counts_verified_and_demotes_off_main` (rendered page); `tests/test_public_spec_report.py::test_every_reported_repo_is_checked_out_by_the_pages_workflow` (every reported repository, including Axil, is checked out). No network call.
- ORG-FRONT-R005: `tests/test_public_spec_report.py::test_renamed_repositories_keep_the_workflow_checkout_paths` checks canonical report owners and their explicit existing checkout paths. No network call.
- ORG-FRONT-R006: `tests/test_front_door.py::test_agents_md_is_the_agent_front_door`. No network call.
- ORG-FRONT-R007: `tests/test_front_door.py::test_agent_entry_points_point_at_agents_md`. No network call.
- ORG-FRONT-R008: `tests/test_front_door.py::test_site_llms_txt_points_agents_at_the_front_door_and_contribution_path`. No network call.

## Canopy status and publishing (ORG-FRONT-R009, ORG-FRONT-R010)

- T-ORG-FRONT-R009: ORG-FRONT-R009 | The rollup is the minimum state of its children.
- T-ORG-FRONT-R009.1: ORG-FRONT-R009.1 | Test: `tests/test_public_spec_report.py::test_status_documents_are_generated_from_the_head_commit`. Add `read_status_documents(repo, head)` to `scripts/public_spec_report.py`.
- T-ORG-FRONT-R009.2: ORG-FRONT-R009.2 | Test: `tests/test_public_spec_report.py::test_spec_without_a_committed_manifest_is_evaluated_from_generated_status`. Replace the manifest lookup in `committed_specs`.
- T-ORG-FRONT-R009.3: ORG-FRONT-R009.3 | Test: `tests/test_architecture_explorer_site.py::test_render_step_follows_the_generator_checkout_and_sets_pythonpath`. Move the `Checkout architecture explorer generator` step before `Render from public committed specs` in the site workflow.
- T-ORG-FRONT-R009.4: ORG-FRONT-R009.4 | Test: `tests/test_public_spec_report.py::test_a_shallow_checkout_fails_the_render_with_status_uncomputable`. When the generator cannot run for a repository, the render fails with the typed finding `status-uncomputable` and the repository name.
- T-ORG-FRONT-R009.5: ORG-FRONT-R009.5 | Test: `tests/test_public_spec_report.py::test_page_states_computed_head_and_generator_commit_and_no_missing_manifest_text`. Each repository block states the head commit it computed and the generator commit it used.
- T-ORG-FRONT-R009.6: ORG-FRONT-R009.6 | Test: `tests/test_public_spec_report.py::test_cli_renders_landed_state_for_a_repository_without_committed_status`. Use entry point `python scripts/public_spec_report.py --repo X=<fixture> --output <file>` on a real temporary Git repository.
- T-ORG-FRONT-R010: ORG-FRONT-R010 | The rollup is the minimum state of its children.
- T-ORG-FRONT-R010.1: ORG-FRONT-R010.1 | Test: `tests/test_architecture_explorer_site.py::test_workflow_checks_out_releases_for_the_explorer`. Add `releases` to the sparse checkout of the generator in the site workflow.
- T-ORG-FRONT-R010.2: ORG-FRONT-R010.2 | Test: `tests/test_architecture_explorer_site.py::test_workflow_verifies_the_export_files_before_upload`. The upload step publishes `architecture/export/rows.json` and `architecture/export/rows.md` with the page.
- T-ORG-FRONT-R010.3: ORG-FRONT-R010.3 | Test: `tests/test_front_door.py::test_site_llms_txt_names_the_canopy_export_and_hash_forms`. `site/llms.txt` names the export URLs and the Canopy hash forms `#row=`, `#part=`, `#mode=`, `#filter=` and `#release=`.
- T-ORG-FRONT-R010.4: ORG-FRONT-R010.4 | Test: `tests/test_canopy_light.py::test_shell_stays_under_the_byte_budget` (planned). The published shell is a light page under 300,000 bytes that carries no row data.
- T-ORG-FRONT-R010.5: ORG-FRONT-R010.5 | Test: `tests/test_canopy_light.py::test_shards_and_summary_agree_with_the_export` (planned). The shards and the summary carry every exported row with its state, family, and reserved proof fields.
- T-ORG-FRONT-R010.6: ORG-FRONT-R010.6 | Test: `tests/test_canopy_light.py::test_agent_text_files_stay_under_the_byte_budget` (planned). The agent text files stay under 100,000 bytes and chunk a repository whose list would exceed the budget.
- T-ORG-FRONT-R010.7: ORG-FRONT-R010.7 | Test: `tests/test_canopy_light.py::test_llms_txt_points_agents_at_the_agent_text` (planned). Both llms.txt files name every agent-readable file.
- T-ORG-FRONT-R010.8: ORG-FRONT-R010.8 | Test: `tests/test_canopy_light.py::test_shell_keeps_the_hash_route_contract` (planned). The shell keeps the explorer hash-route contract.
- T-ORG-FRONT-R010.9: ORG-FRONT-R010.9 | Test: `tests/test_canopy_light.py::test_proof_fields_are_reserved_and_passed_through` (planned). The proof fields are reserved empty and passed through when present.

## Row entries for the earlier children

- T-ORG-FRONT-R002.1: ORG-FRONT-R002.1 | Test: `tests/test_front_door.py::test_readme_spec_delivery_links_match_the_single_list`.
- T-ORG-FRONT-R002.2: ORG-FRONT-R002.2 | Test: `tests/test_front_door.py::test_readme_spec_delivery_links_match_the_single_list`.
- T-ORG-FRONT-R002.3: ORG-FRONT-R002.3 | Test: `tests/test_front_door.py::test_readme_spec_delivery_links_match_the_single_list`.
- T-ORG-FRONT-R002.4: ORG-FRONT-R002.4 | Test: `tests/test_front_door.py::test_readme_spec_delivery_links_match_the_single_list`.
- T-ORG-FRONT-R003.1: ORG-FRONT-R003.1 | Test: `tests/test_architecture_explorer_site.py::test_site_workflow_builds_the_explorer_on_a_schedule`.
- T-ORG-FRONT-R003.2: ORG-FRONT-R003.2 | Test: `tests/test_front_door.py::test_front_door_links_the_explorer_at_the_top_level`.
- T-ORG-FRONT-R003.3: ORG-FRONT-R003.3 | Test: `tests/test_front_door.py::test_audit_never_hides_a_broken_destination`.
- T-ORG-FRONT-R011: ORG-FRONT-R011 | Test: `tests/test_front_door.py::test_tests_workflow_emits_the_single_required_check`. The `ci-required` job is named `CI required`, runs always and needs `pytest`.
- T-ORG-FRONT-R012: ORG-FRONT-R012 | Test: `tests/test_front_door.py::test_front_door_lists_each_harness_plugin` (planned). Each harness plugin has one line with its package, link and install command, and the local stdio default is stated.

## Row test entries

- `ORG-FRONT-R010.4`: Test: `tests/test_canopy_light.py::test_shell_stays_under_the_byte_budget` (planned), `tests/test_canopy_light.py::test_build_refuses_when_a_budget_is_exceeded`, and `tests/test_canopy_light.py::test_workflow_builds_the_shell_after_the_export_check`. The shell stays under the byte budget and carries no row data, a budget breach fails the build, and the workflow builds the shell after the export check.
- `ORG-FRONT-R010.5`: Test: `tests/test_canopy_light.py::test_shards_and_summary_agree_with_the_export` (planned). The shards and the summary agree with the export and carry the reserved proof fields.
- `ORG-FRONT-R010.6`: Test: `tests/test_canopy_light.py::test_agent_text_files_stay_under_the_byte_budget` (planned). The agent text stays under the byte budget and chunks a repository whose list would exceed it.
- `ORG-FRONT-R010.7`: Test: `tests/test_canopy_light.py::test_llms_txt_points_agents_at_the_agent_text` (planned). Both llms.txt files point agents at the agent text.
- `ORG-FRONT-R010.8`: Test: `tests/test_canopy_light.py::test_shell_keeps_the_hash_route_contract` (planned). The shell keeps the hash-route contract; the test runs the marked parser under node when node is present.
- `ORG-FRONT-R010.9`: Test: `tests/test_canopy_light.py::test_proof_fields_are_reserved_and_passed_through` (planned). The proof fields are reserved empty and passed through when present.
- `ORG-FRONT-R013.1`: `tests/formal/test_canopy_export_oracle.py::test_generator_equals_the_reference_model` (planned): the theorem checks against the current model content; a planted divergence is rejected with FORMAL_CHECK_FAILED.
- `ORG-FRONT-R013.2`: `tests/formal/test_proof_state_rendering.py::test_a_stale_proof_shows_stale` (planned): the theorem checks against the current model content; a planted stale-as-current rendering is rejected with FORMAL_CHECK_FAILED.
- `ORG-FRONT-R013.3`: `tests/formal/test_agent_text_fields.py::test_both_surfaces_agree_field_by_field` (planned): the theorem checks against the current model content; a planted field divergence is rejected with FORMAL_CHECK_FAILED.
- `ORG-FRONT-R014`: `tests/test_readme_showcase.py::test_showcase_questions_are_shown_and_marked` (planned): the README showcase block shows the catalogue questions with their chains, check layers, gated actions and run states, and links the full catalogue.
- `ORG-FRONT-R015`: `tests/test_readme_catalogue.py::test_catalogue_block_matches_the_manifest` (planned): the generated catalogue block matches the workspace manifest and the counts add up.
- `ORG-FRONT-R016`: `tests/test_front_door_links.py::test_every_link_matches_the_manifest` (planned): every generated front-door link matches a manifest repository and a known Pages path pattern, offline.
- `ORG-FRONT-R017`: `tests/test_readme_video.py::test_the_ecosystem_video_link_is_present_and_offline` (planned): the README links the ecosystem video and the render recipe used no tokens, no paid voice and no network.
- `ORG-FRONT-R018.1`: `tests/test_site_tokens.py::test_the_injector_rewrites_the_marker_block_and_refuses_a_tampered_package` (planned): the injector wraps the verified package block in the page markers, re-injecting is a no-op, and an unpinned lock, a digest mismatch or an unparsable package each fail the step.
- `ORG-FRONT-R018.2`: `tests/test_front_door_theme.py::test_pages_carry_the_token_variables_and_no_raw_colour` (planned): every committed page source and the generated spec-status page resolve their styling through the token variables, and the hex scan fails on a returned colour literal.
- `ORG-FRONT-R018.3`: `tests/test_front_door_theme.py::test_tables_become_cards_and_the_layout_grows_with_the_viewport` (planned): the stylesheets carry the grid and card rules that stack at phone widths and grow at 2560, and the tables declare their card data.
- `ORG-FRONT-R018.4`: `tests/test_front_door_render.py::test_pages_render_within_every_viewport` (planned): each built page passes the overflow, font-floor, token-resolution and touch-target assertions at 1024x768, 2560x1440, 390x844 and 360x800 in the headless browser.
- `ORG-FRONT-R019`: `tests/test_front_door.py::test_canopy_and_use_case_pages_are_interlinked` (planned) — the canopy shell links the use-case page and the use-case page links back; the link check walks both.


## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `ORG-FRONT-R010.4` | n/a: the Verify export step rejects a malformed export before this build runs (ORG-FRONT-R010.2) | ORG-FRONT-R010.2 (the shell step runs after Verify export, so rows.json exists) | n/a: one sequential workflow step with no concurrent writer | n/a: the upload step runs only when every prior step succeeds | n/a: the build is deterministic and rerunnable from the same export | ORG-FRONT-R010.4 (the 300,000-byte budget is the enforced limit) | n/a: build-time file generation with no credentials and no network | n/a: a rebuild regenerates the shell from the export, and nothing else persists |
| `ORG-FRONT-R010.5` | n/a: the Verify export step rejects a malformed export before this build runs (ORG-FRONT-R010.2) | ORG-FRONT-R010.2 (the shards are built from the verified export) | n/a: one sequential build step with no concurrent writer | n/a: the upload step runs only when every prior step succeeds | n/a: the build is deterministic and rerunnable from the same export | n/a: no limit beyond the export the generator produces | n/a: build-time file generation with no credentials and no network | n/a: a rebuild regenerates every shard from the export, and nothing else persists |
| `ORG-FRONT-R010.6` | n/a: the Verify export step rejects a malformed export before this build runs (ORG-FRONT-R010.2) | ORG-FRONT-R010.5 (the agent text is built from the shards) | n/a: one sequential build step with no concurrent writer | n/a: the upload step runs only when every prior step succeeds | n/a: the build is deterministic and rerunnable from the same export | ORG-FRONT-R010.6 (the 100,000-byte budget is the enforced limit and drives chunking) | n/a: build-time file generation with no credentials and no network | n/a: a rebuild regenerates every text file from the export, and nothing else persists |
| `ORG-FRONT-R010.7` | n/a: the builder writes fixed pointer text, it parses no input | ORG-FRONT-R010.6 (the pointers name the agent text files) | n/a: one sequential build step with no concurrent writer | n/a: the upload step runs only when every prior step succeeds | n/a: the build is deterministic and rerunnable from the same export | n/a: no limit, two small text files | n/a: build-time file generation with no credentials and no network | n/a: a rebuild regenerates the architecture llms.txt, the committed site/llms.txt is reviewed in the repository |
| `ORG-FRONT-R010.8` | ORG-FRONT-R010.8 (an unknown hash key is preserved in the URL, never dropped) | ORG-FRONT-R010.4 (the route parser ships inside the shell) | n/a: client-side parsing of one URL with no shared state | n/a: a malformed hash leaves the default view and the page still loads | n/a: route parsing is a pure function of the URL | n/a: no limit, parsing one hash string | n/a: client-side only with no credentials | n/a: the route contract is versioned with the shell rebuild |
| `ORG-FRONT-R010.9` | n/a: the builder passes the proof object through as found and the generator owns its shape | ORG-FRONT-R010.5 (the reserved fields live on the shard rows) | n/a: one sequential build step with no concurrent writer | n/a: the upload step runs only when every prior step succeeds | n/a: the build is deterministic and rerunnable from the same export | n/a: no limit, three empty strings per row | n/a: build-time file generation with no credentials and no network | ORG-FRONT-R010.9 (a later build fills the reserved fields without a shard schema change) |
| `ORG-FRONT-R013.1` | n/a: malformed model content is refused by the toolchain pin before any theorem runs | n/a: the theorem has no row dependency; the rows it proves own their inputs | n/a: the comparison is a pure function of the two computations | n/a: a failed theorem fails the run; nothing partial lands | n/a: the export is generated at read time from one status snapshot | n/a: the check budget is set by the engine's formal-verification family | n/a: a page and export surface with no tenant scope | ORG-FRONT-R013.1 (a behaviour change stales the verdict through the content-hash binding) |
| `ORG-FRONT-R013.2` | n/a: malformed model content is refused by the toolchain pin before any theorem runs | n/a: the theorem has no row dependency; the rows it proves own their inputs | n/a: the rendering reads one recorded-checks snapshot | n/a: a failed theorem fails the run; nothing partial lands | n/a: the export is regenerated at read time from the same checks | n/a: the check budget is set by the engine's formal-verification family | n/a: a page and export surface with no tenant scope | ORG-FRONT-R013.2 (a behaviour change stales the verdict through the content-hash binding) |
| `ORG-FRONT-R013.3` | n/a: malformed model content is refused by the toolchain pin before any theorem runs | n/a: the theorem has no row dependency; the rows it proves own their inputs | n/a: both surfaces derive from one status snapshot | n/a: a failed theorem fails the run; nothing partial lands | n/a: the export is regenerated at read time from the same checks | n/a: the check budget is set by the engine's formal-verification family | n/a: a page and export surface with no tenant scope | ORG-FRONT-R013.3 (a behaviour change stales the verdict through the content-hash binding) |
| `ORG-FRONT-R014` | ORG-FRONT-R014 (a README without the showcase block fails the check) | n/a: the showcase block links the full catalogue page; the link check covers it (ORG-FRONT-R016). | n/a: the README generation is one sequential step with no concurrent writer | n/a: the block is generated whole from the catalogue; a question without a run state is marked in progress, never dropped | n/a: the generation is deterministic from the catalogue | n/a: the catalogue is small and the check reads it whole | n/a: a public page with no credentials | n/a: the block regenerates from the catalogue, and a rollback regenerates the previous README |
| `ORG-FRONT-R015` | ORG-FRONT-R015 (a manifest connector without a domain or a one line refuses at generation) | n/a: the workspace manifest is the only input and the block is generated whole. | n/a: the generation is one sequential step with no concurrent writer | n/a: the block is generated whole; a connector without links is listed without them, never half-drawn | n/a: the generation is deterministic from the manifest | n/a: the manifest is small and the check reads it whole | n/a: a public page with no credentials | n/a: the block regenerates from the manifest, and a rollback regenerates the previous README |
| `ORG-FRONT-R016` | ORG-FRONT-R016 (a broken link fails the check) | ORG-FRONT-R010.4 (the shell is one of the generated files the check walks) | n/a: the check reads the generated files after generation, with no concurrent writer | n/a: the check reports every broken link in one run | n/a: the check is deterministic over the generated files | n/a: the check walks the generated files offline | n/a: a build-time check with no credentials and no network | n/a: the check reruns on every generation, and a rollback regenerates the previous files |
| `ORG-FRONT-R017` | ORG-FRONT-R017 (a README link that does not resolve to a rendered artifact fails the check) | n/a: the offline production CLI renders the video the README links; a render that needs a token, a paid voice or the network refuses. | n/a: the README generation is one sequential step with no concurrent writer | n/a: the link block is generated whole; a missing artifact fails the check, never a dead link | n/a: the render is deterministic and the link regenerates from it | n/a: the render is offline and bounded by the skill's own budgets | n/a: a public page with no credentials | n/a: the link regenerates from the rendered artifact, and a rollback removes the link with the artifact |
| `ORG-FRONT-R018.1` | ORG-FRONT-R018.1 (an unpinned lock, a digest mismatch or an unparsable package fails the step) | n/a: the lock ships with the resolver; the registry read is the only external input | n/a: one sequential workflow step with no concurrent writer | ORG-FRONT-R018.1 (the step fails before any upload, so the last deployed site stays) | n/a: the inject step is idempotent; re-running rewrites the same block | ORG-FRONT-R018.1 (the download is one bounded request inside the step timeout) | n/a: the registry read is public and holds no credential | n/a: a version bump edits the lock only; the deployed pages carry the new block at the next deploy |
| `ORG-FRONT-R018.2` | n/a: the stylesheet takes the emitted block and the page content as data | ORG-FRONT-R018.1 (the token block must exist before the hex scan reads the page) | n/a: the check reads committed files after the inject step, with no concurrent writer | n/a: the scan reports every offending file in one run | n/a: the check is deterministic over the committed files | n/a: the scan walks the page files offline | n/a: the pages are static build inputs with no auth axis | n/a: no state to migrate; a returned literal fails the scan at the next check |
| `ORG-FRONT-R018.3` | n/a: the rules are text in the stylesheets; the render proof observes them | ORG-FRONT-R018.2 (the responsive rules resolve through the token variables) | n/a: the check reads committed files with no concurrent writer | n/a: the render proof asserts every viewport of every page in one run | n/a: rerunning the proof re-renders from the same pages | ORG-FRONT-R018.4 (each browser run is bounded by its own timeout) | n/a: the proof renders local files with the network blocked | n/a: consumers pick the change up at their next deploy |
| `ORG-FRONT-R018.4` | n/a: a test row | ORG-FRONT-R018.2, ORG-FRONT-R018.3 (the proof renders the themed, responsive pages) | n/a: one headless browser at a time | n/a: a test row | n/a: test rows | ORG-FRONT-R018.4 (each browser run is bounded by its own timeout) | n/a: the test renders local files with the network blocked | n/a: test rows |
| `ORG-FRONT-R019` | `ORG-FRONT-R019` — a canopy navigation without the use-case entry fails the link check. | `ORG-FRONT-R010.4` — the canopy shell must be built from the export; n/a for the explorer route, whose absence fails the site build. | n/a: the site build is single-process. | `ORG-FRONT-R016` — a partially built site fails the offline link walk. | n/a: builds are deterministic. | n/a: the site is small committed and generated text. | n/a: the site carries no credentials. | n/a: page structure is committed state; a route rename refreshes the link check with it. |
