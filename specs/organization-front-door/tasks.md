# Work items

- [x] T101 [P] [US1] ORG-FRONT-R001 Audit `profile/README.md`, `site/index.html` and `site/skills.html` against the shipped repositories. Reconcile every name, responsibility and link, and keep the five-core-repository framing consistent. Bound to tests/test_front_door.py::test_component_roles_and_navigation_remain_consistent.

Audit source: `5e674839fb10e1aea4e3f11468fe804636fdd8b6`. See [complete evidence](evidence/audit.json), [test output](evidence/pytest.txt), and [independent review](evidence/independent-review.json).

- [x] T010 [P] [US1] ORG-FRONT-R002.1 Model. Add `SPEC_DELIVERY_PAGES` to `scripts/public_spec_report.py`. Bound to tests/test_front_door.py::test_readme_spec_delivery_links_match_the_single_list.
- [x] T011 [P] [US1] ORG-FRONT-R002.2 Wiring. Add `scripts/spec_delivery_links.py` and the marker block in `profile/README.md`. Bound to tests/test_front_door.py::test_readme_spec_delivery_links_match_the_single_list.
- [x] T012 [P] [US1] ORG-FRONT-R002.3 Behavior. Add `test_readme_spec_delivery_links_match_the_single_list` to `tests/test_front_door.py`. Bound to tests/test_front_door.py::test_readme_spec_delivery_links_match_the_single_list.
- [x] T013 [P] [US1] ORG-FRONT-R002.4 Behavior. Add a "Spec delivery" link to each per-repository block in `profile/README.md`. Bound to tests/test_front_door.py::test_readme_spec_delivery_links_match_the_single_list.
- [x] T019 [P] [US1] ORG-FRONT-R006 Behavior. A root `AGENTS.md` is the agent front door. Bound to tests/test_front_door.py::test_agents_md_is_the_agent_front_door.
- [x] T020 [P] [US1] ORG-FRONT-R007 Wiring. Agent entry points are wired in. Bound to tests/test_front_door.py::test_agent_entry_points_point_at_agents_md.

- [ ] T011 [P] [US1] ORG-FRONT-R012 Behavior. The front door lists one install line per harness plugin.
- [ ] T111 [US1] ORG-FRONT-R014 Show the owner-approved showcase questions in the README with their run states
- [ ] T112 [US1] ORG-FRONT-R015 Generate the connector catalogue by domain between the README markers
- [ ] T113 [US1] ORG-FRONT-R016 Check every generated front-door link offline against the manifest
- [ ] T114 [US1] ORG-FRONT-R017 Link the ecosystem explainer video from the README
- [ ] T301 [US1] ORG-FRONT-R019 Every old address of the organization site redirects to its new home: build it and bind the tests named on the row.
- [ ] T302 [US1] ORG-FRONT-R020 The site code lives in the front-site repository and nowhere here: build it and bind the tests named on the row.
