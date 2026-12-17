# Work items

- [x] T101 [P] [US1] ORG-FRONT-R001 Audit `profile/README.md`, `site/index.html` and `site/skills.html` against the shipped repositories. Reconcile every name, responsibility and link, and keep the five-core-repository framing consistent. Bound to tests/test_front_door.py::test_component_roles_and_navigation_remain_consistent.

Audit source: `5e674839fb10e1aea4e3f11468fe804636fdd8b6`. See [complete evidence](evidence/audit.json), [test output](evidence/pytest.txt), and [independent review](evidence/independent-review.json).

- [x] T010 [P] [US1] ORG-FRONT-R002.1 Model. Add `SPEC_DELIVERY_PAGES` to `scripts/public_spec_report.py`. Bound to tests/test_front_door.py::test_readme_spec_delivery_links_match_the_single_list.
- [x] T011 [P] [US1] ORG-FRONT-R002.2 Wiring. Add `scripts/spec_delivery_links.py` and the marker block in `profile/README.md`. Bound to tests/test_front_door.py::test_readme_spec_delivery_links_match_the_single_list.
- [x] T012 [P] [US1] ORG-FRONT-R002.3 Behavior. Add `test_readme_spec_delivery_links_match_the_single_list` to `tests/test_front_door.py`. Bound to tests/test_front_door.py::test_readme_spec_delivery_links_match_the_single_list.
- [x] T013 [P] [US1] ORG-FRONT-R002.4 Behavior. Add a "Spec delivery" link to each per-repository block in `profile/README.md`. Bound to tests/test_front_door.py::test_readme_spec_delivery_links_match_the_single_list.
- [x] T014 [P] [US1] ORG-FRONT-R003.1 Wiring. Build the explorer in `spec-status-pages.yml` on a 30-minute schedule and on dispatch. Bound to tests/test_architecture_explorer_site.py::test_site_workflow_builds_the_explorer_on_a_schedule.
- [x] T015 [P] [US1] ORG-FRONT-R003.2 Behavior. Point the profile's specification-status links and the runtime diagram at the explorer. Bound to tests/test_front_door.py::test_front_door_links_the_explorer_at_the_top_level.
- [x] T016 [P] [US1] ORG-FRONT-R003.3 Evidence. Regenerate `evidence/links.json` with the explorer URL passing. Bound to scripts/check_front_door.py::main.
- [x] T017 [P] [US1] ORG-FRONT-R004 Behavior. The status report reads schema version 2 natively. Bound to tests/test_requirement_progress.py::test_v2_verified_and_landed_count_as_delivered.
- [x] T018 [P] [US1] ORG-FRONT-R005 Behavior. The status page shows the state breakdown. Bound to tests/test_public_spec_report.py::test_v2_committed_specs_counts_verified_and_demotes_off_main.
- [x] T019 [P] [US1] ORG-FRONT-R006 Behavior. A root `AGENTS.md` is the agent front door. Bound to tests/test_front_door.py::test_agents_md_is_the_agent_front_door.
- [x] T020 [P] [US1] ORG-FRONT-R007 Wiring. Agent entry points are wired in. Bound to tests/test_front_door.py::test_agent_entry_points_point_at_agents_md.
- [x] T021 [P] [US1] ORG-FRONT-R008 Behavior. A plain-text pointer serves agents. Bound to tests/test_front_door.py::test_site_llms_txt_points_agents_at_the_front_door_and_contribution_path.

- [ ] T001 [P] [US1] ORG-FRONT-R009.1 Model. Add `read_status_documents(repo, head)` to `scripts/public_spec_report.py`. Bound to tests/test_public_spec_report.py::test_status_documents_are_generated_from_the_head_commit.
- [ ] T002 [P] [US1] ORG-FRONT-R009.2 Behavior. Replace the manifest lookup in `committed_specs`. Bound to tests/test_public_spec_report.py::test_spec_without_a_committed_manifest_is_evaluated_from_generated_status.
- [ ] T003 [P] [US1] ORG-FRONT-R009.3 Wiring. Move the `Checkout architecture explorer generator` step before `Render from public committed specs` in the site workflow. Bound to tests/test_architecture_explorer_site.py::test_render_step_follows_the_generator_checkout_and_sets_pythonpath.
- [ ] T004 [P] [US1] ORG-FRONT-R009.4 Refusal. When the generator cannot run for a repository, the render fails with the typed finding `status-uncomputable` and the repository name. Bound to tests/test_public_spec_report.py::test_a_shallow_checkout_fails_the_render_with_status_uncomputable.
- [ ] T005 [P] [US1] ORG-FRONT-R009.5 Evidence. Each repository block states the head commit it computed and the generator commit it used. Bound to tests/test_public_spec_report.py::test_page_states_computed_head_and_generator_commit_and_no_missing_manifest_text.
- [ ] T006 [P] [US1] ORG-FRONT-R009.6 Hot-path proof. Use entry point `python scripts/public_spec_report.py --repo X=<fixture> --output <file>` on a real temporary Git repository. Bound to tests/test_public_spec_report.py::test_cli_renders_landed_state_for_a_repository_without_committed_status.
- [ ] T007 [P] [US1] ORG-FRONT-R010.1 Wiring. Add `releases` to the sparse checkout of the generator in the site workflow. Bound to tests/test_architecture_explorer_site.py::test_workflow_checks_out_releases_for_the_explorer.
- [ ] T008 [P] [US1] ORG-FRONT-R010.2 Evidence. The upload step publishes `architecture/export/rows.json` and `architecture/export/rows.md` with the page. Bound to tests/test_architecture_explorer_site.py::test_workflow_verifies_the_export_files_before_upload.
- [ ] T009 [P] [US1] ORG-FRONT-R010.3 Behavior. `site/llms.txt` names the export URLs and the Canopy hash forms `#row=`, `#part=`, `#mode=`, `#filter=` and `#release=`. Bound to tests/test_front_door.py::test_site_llms_txt_names_the_canopy_export_and_hash_forms.
- [ ] T010 [P] [US1] ORG-FRONT-R011 Behavior. The `ci-required` job is named `CI required`, runs always and needs `pytest`. Bound to tests/test_front_door.py::test_tests_workflow_emits_the_single_required_check.
- [ ] T011 [P] [US1] ORG-FRONT-R012 Behavior. The front door lists one install line per harness plugin.
- [ ] T102 [US1] ORG-FRONT-R010.4 Shell. Add `scripts/build_canopy.py`, which rebuilds `site/architecture/index.html` as a light shell under 300,000 bytes, and the workflow step that runs it after `Verify export`. Bound to tests/test_canopy_light.py::test_shell_stays_under_the_byte_budget, tests/test_canopy_light.py::test_build_refuses_when_a_budget_is_exceeded, and tests/test_canopy_light.py::test_workflow_builds_the_shell_after_the_export_check.
- [ ] T103 [US1] ORG-FRONT-R010.5 Shards. Write `export/summary.json` and one `export/repos/<repo>.json` shard per repository from the verified export. Bound to tests/test_canopy_light.py::test_shards_and_summary_agree_with_the_export.
- [ ] T104 [US1] ORG-FRONT-R010.6 Agent text. Write `summary.md` and `repos/<repo>.md` under 100,000 bytes each, chunking a repository whose list would exceed the budget. Bound to tests/test_canopy_light.py::test_agent_text_files_stay_under_the_byte_budget.
- [ ] T105 [US1] ORG-FRONT-R010.7 Pointers. Rewrite the architecture `llms.txt` to name every agent-readable file and extend the committed `site/llms.txt` with the agent-text URLs. Bound to tests/test_canopy_light.py::test_llms_txt_points_agents_at_the_agent_text.
- [ ] T106 [US1] ORG-FRONT-R010.8 Routes. Keep the explorer hash-route contract in the shell's inline route parser, marked for extraction and run under node by the test. Bound to tests/test_canopy_light.py::test_shell_keeps_the_hash_route_contract.
- [ ] T107 [US1] ORG-FRONT-R010.9 Proof fields. Reserve empty `proof` fields `formal_row`, `theorem`, and `state` on every shard row and pass any present proof value through. Bound to tests/test_canopy_light.py::test_proof_fields_are_reserved_and_passed_through.
- [ ] T108 [US1] ORG-FRONT-R013.1 model the export path in the planned model file, prove `cf/export_generator_matches_the_reference_model` under the pinned toolchain, and wire the bound test. Bound test: `tests/formal/test_canopy_export_oracle.py::test_generator_equals_the_reference_model` (planned).
- [ ] T109 [US1] ORG-FRONT-R013.2 model the export path in the planned model file, prove `cf/proof_state_and_counts_are_faithful` under the pinned toolchain, and wire the bound test. Bound test: `tests/formal/test_proof_state_rendering.py::test_a_stale_proof_shows_stale` (planned).
- [ ] T110 [US1] ORG-FRONT-R013.3 model the export path in the planned model file, prove `cf/agent_text_matches_the_page_fields` under the pinned toolchain, and wire the bound test. Bound test: `tests/formal/test_agent_text_fields.py::test_both_surfaces_agree_field_by_field` (planned).
- [ ] T111 [US1] ORG-FRONT-R014 Show the owner-approved showcase questions in the README with their run states
- [ ] T112 [US1] ORG-FRONT-R015 Generate the connector catalogue by domain between the README markers
- [ ] T113 [US1] ORG-FRONT-R016 Check every generated front-door link offline against the manifest
- [ ] T114 [US1] ORG-FRONT-R017 Link the ecosystem explainer video from the README
- [ ] T115 [US1] ORG-FRONT-R018.1 Add the pinned token resolver and the idempotent page injector with their lock, and wire the inject step into the Pages deploy.
- [ ] T116 [US1] ORG-FRONT-R018.2 Style every published page from the shared theme: emitted token block, variable-only stylesheets, derived domain palette, no remote webfont, no raw colour literal.
- [ ] T117 [US1] ORG-FRONT-R018.3 Make the pages responsive: fluid multi-column grids from 1024 to 2560 and wider, one-column phone layouts, tables as cards, comfortable touch targets.
- [ ] T118 [US1] ORG-FRONT-R018.4 Bind the browser render proofs at every viewport with screenshots as CI artifacts only.
- [ ] T119 [US1] ORG-FRONT-R019 Publish. Carry the use-case explorer in the canopy navigation and link both ways to every component and connector page it names. Bound to tests/test_front_door.py::test_canopy_and_use_case_pages_are_interlinked.
