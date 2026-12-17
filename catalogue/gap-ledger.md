# Use-case catalogue — gap ledger

The tracking ledger and closure plan for every MISSING join of [questions.md](questions.md). It records, for each of the 22 proposed rows of [gap-rows.md](gap-rows.md), who owns it now, whether the code on main already closes it, where the spec row was filed, and the exact work that closes it in dependency order. Later agents implement from the packets at the end of this file. The 2026-12-15 re-evaluation retired 15 rows whose delivery landed on main and flipped 15 joins to EXISTS; the retired rows are listed under Evidence and closure work.

State vocabulary: **closed** means the operation or mapping that the step needs is on main; **partly** means one side of the join or part of the family is on main (the evidence names what is missing); **open** means nothing on main serves it.

**Counts: 19 closed, 2 partly, 1 open (22 rows).** The 5 MISSING steps of the questions are the hop references to the 2 shared-contract gaps (`cdc-table-link`, `robot-device-link`); each maps to exactly one of the 22 rows through the `gap:` name (re-checked by `tests/test_usecase_catalogue.py::test_ledger_resolves_every_missing_reference`). The other 20 rows (19 connector families and the served venue) are sources the questions list as missing without a hop step of their own; they are all in the `missing` lists of UC-Q8, UC-Q9, UC-Q22, UC-Q24 and UC-Q28. The 19 families are closed on main: their carriers serve the families, but the workspace manifest does not name the carriers, so the catalogue cannot ground the joins on entries yet; the closure work is the manifest naming (packet `PK-MAN-1`).

## Where the filed rows live

| Repository | Commit on main | Rows |
|---|---|---|
| scion-sdk | `3a7edf06` | `SCION-SOURCE-INGEST-R926` and children `.1` to `.21` (16 contract rows `.5` to `.20`) |
| breakwater-connector | `44351c7` | `CONN-BREAKWATER-CONNECTOR-R004`, `CONN-BREAKWATER-CONNECTOR-R005` |
| deedline-connector | `7b29c6b` | `CONN-DEEDLINE-CONNECTOR-R004`, `CONN-DEEDLINE-CONNECTOR-R005`, `CONN-DEEDLINE-CONNECTOR-R006` |
| fieldguide-connector | `5256733` | `CONN-FIELDGUIDE-CONNECTOR-R004` |
| firmwright-connector | `8060ad8` | `CONN-FIRMWRIGHT-CONNECTOR-R004` |
| stratigraph-connector | `93273bd` | `CONN-STRATIGRAPH-CONNECTOR-R005`, `CONN-STRATIGRAPH-CONNECTOR-R004`, `CONN-STRATIGRAPH-CONNECTOR-R006` |
| townsquare-connector | `625ebad` | `CONN-TOWNSQUARE-CONNECTOR-R004`, `CONN-TOWNSQUARE-CONNECTOR-R005`, `CONN-TOWNSQUARE-CONNECTOR-R006` |
| tracewright-connector | `7ad680a` | `CONN-TRACEWRIGHT-CONNECTOR-R004` |
| transit-mobility-mcp | `d0f8193` | `CONN-TRANSIT-MOBILITY-MCP-R006` |
| utilityline-connector | `accaeba` | `CONN-UTILITYLINE-CONNECTOR-R004`, `CONN-UTILITYLINE-CONNECTOR-R005`, `CONN-UTILITYLINE-CONNECTOR-R006`, `CONN-UTILITYLINE-CONNECTOR-R007` |
| repository-manager | `ec03365` | no spec row: the workspace manifest (`connector_manifest.yml`) must name the carrier connectors; until it does, the 19 family joins cannot be grounded on catalogue entries |
| arbora | not pushed (local branch `oc/arbora-world-r009`, commit `1a8dd185`) | `ARBORA-WORLD-R009`; the pre-push spec-graph gate refuses any push to arbora main because four existing rollups (`ARBORA-FLEET-R027.7`, `ARBORA-HOST-R026`, `ARBORA-HOST-R010.7.2.2`, `ARBORA-HOST-R010.7.2.2.2`) are RETIRED over live children; the row is clean and must land with or after the fix of those rollups |
| medulla | not filed | pending Claude: the rows in [Medulla rows to file](#medulla-rows-to-file) |

The SDK commit and the connector commits carry `Spec: none (specs-only lane; ...)`: the `spec-trailers` gate refuses a row ID with no bound test in the tree, and the rows carried planned bound tests at filing. The implementing commits carry the real `Spec:` trailer.

## Provisional names to built connectors


| Catalogue name | Built as |
|---|---|
| land-records-connector (new; name provisional) | deedline-connector (built; public `Knuckles-Team/deedline-connector`) |
| community-data-connector (new; name provisional) | townsquare-connector (built) |
| infra-sites-connector (new; name provisional) | utilityline-connector (built) |
| stratigraph-connector (queued) | stratigraph-connector (built) |
| breakwater-connector (queued) | breakwater-connector (built) |
| fieldguide-connector (queued) | fieldguide-connector (built) |
| firmwright-connector (queued) | firmwright-connector (built) |
| tracewright-connector (queued) | tracewright-connector (built) |
| transit-mobility-mcp (existing repo; R001-R005 filed) | transit-mobility-mcp (existing; R006 filed) |

Thirteen connectors were built after the catalogue: astrolabe, breakwater, concordance, deedline, fieldguide, firmwright, partsbin, periodica, stratigraph, theorema, townsquare, tracewright, utilityline. Eight of them carry gap families (breakwater, deedline, fieldguide, firmwright, stratigraph, townsquare, tracewright, utilityline), and transit-mobility-mcp, which predates them, carries one. No built connector covers the served venue (`living-city-render`), which stays with arbora. Astrolabe, concordance, partsbin, periodica and theorema cover no gap row.

## Ledger

| Gap | Proposed row | MISSING steps closed | Owner repo | Filed rows | State |
|---|---|---|---|---|---|
| `broadband` | `CONN-COMMUNITY-DATA-R004` | (no hop step; listed in UC-Q9) | repository-manager | none: closed on main (see evidence) | closed |
| `cdc-table-link` | `SCION-CDC-TABLE-R001` | UC-Q2#6, UC-Q29#4 | kafka-mcp | `SCION-SOURCE-INGEST-R926.19` (3a7edf06); medulla: pending Claude | partly |
| `census-community` | `CONN-COMMUNITY-DATA-R001` | (no hop step; listed in UC-Q9) | repository-manager | none: closed on main (see evidence) | closed |
| `crime-incidents` | `CONN-COMMUNITY-DATA-R002` | (no hop step; listed in UC-Q9) | repository-manager | none: closed on main (see evidence) | closed |
| `elevation-lidar` | `CONN-STRATIGRAPH-R002` | (no hop step; listed in UC-Q9) | repository-manager | none: closed on main (see evidence) | closed |
| `environmental-sites` | `CONN-INFRA-SITES-R004` | (no hop step; listed in UC-Q9) | repository-manager | none: closed on main (see evidence) | closed |
| `firmware-toolchain` | `CONN-FIRMWRIGHT-R001` | (no hop step; listed in UC-Q8, UC-Q22, UC-Q24, UC-Q28) | repository-manager | none: closed on main (see evidence) | closed |
| `flood-hazard` | `CONN-BREAKWATER-R001` | (no hop step; listed in UC-Q9) | repository-manager | none: closed on main (see evidence) | closed |
| `groundwater` | `CONN-INFRA-SITES-R002` | (no hop step; listed in UC-Q9) | repository-manager | none: closed on main (see evidence) | closed |
| `living-city-render` | `ARBORA-LIVING-CITY-R001` | (no hop step; listed in UC-Q9) | arbora | `ARBORA-WORLD-R009` (1a8dd185, not pushed) | open |
| `oil-gas-wells` | `CONN-INFRA-SITES-R003` | (no hop step; listed in UC-Q9) | repository-manager | none: closed on main (see evidence) | closed |
| `parcel-records` | `CONN-LAND-RECORDS-R001` | (no hop step; listed in UC-Q9) | repository-manager | none: closed on main (see evidence) | closed |
| `pcb-fabrication` | `CONN-TRACEWRIGHT-R001` | (no hop step; listed in UC-Q8, UC-Q28) | repository-manager | none: closed on main (see evidence) | closed |
| `permits-comparables` | `CONN-LAND-RECORDS-R003` | (no hop step; listed in UC-Q9) | repository-manager | none: closed on main (see evidence) | closed |
| `power-grid` | `CONN-INFRA-SITES-R001` | (no hop step; listed in UC-Q9) | repository-manager | none: closed on main (see evidence) | closed |
| `protected-species` | `CONN-FIELDGUIDE-R001` | (no hop step; listed in UC-Q9) | repository-manager | none: closed on main (see evidence) | closed |
| `robot-device-link` | `SCION-ROBOT-DEVICE-R001` | UC-Q22#2, UC-Q23#1, UC-Q24#3 | firmwright-connector | `SCION-SOURCE-INGEST-R926.16` (3a7edf06); medulla: pending Claude | partly |
| `school-districts` | `CONN-COMMUNITY-DATA-R003` | (no hop step; listed in UC-Q9) | repository-manager | none: closed on main (see evidence) | closed |
| `soils` | `CONN-STRATIGRAPH-R001` | (no hop step; listed in UC-Q9) | repository-manager | none: closed on main (see evidence) | closed |
| `storm-tracks` | `CONN-BREAKWATER-R002` | (no hop step; listed in UC-Q9) | repository-manager | none: closed on main (see evidence) | closed |
| `wetlands` | `CONN-STRATIGRAPH-R003` | (no hop step; listed in UC-Q9) | repository-manager | none: closed on main (see evidence) | closed |
| `zoning-land-use` | `CONN-LAND-RECORDS-R002` | (no hop step; listed in UC-Q9) | repository-manager | none: closed on main (see evidence) | closed |

## Evidence and closure work

### What shipped: the shared link design (2026-12-15)

The wave-2 delivery landed on main and the 15 joins it closes flipped MISSING → EXISTS (join ids J099 and J102, J106–J113, J115–J119; the retired rows are listed in [gap-rows.md](gap-rows.md) under Retired rows):

- The scion-sdk contract registry `scion_sdk/links/entries.py` (95d0ec4) carries rows `SCION-SOURCE-INGEST-R926.1` to `.21`: the key kinds, templates and normalizers (R926.1), the core property catalog (R926.2), the `EdgeSpec` contract edge (R926.3), the certification check (R926.4), the 16 link contracts `.5` to `.20` and the hot-path proof (R926.21).
- Every contract's emitters ship on main with bound tests; each flipped join's evidence in `universe.json` names the repository, the commit, the filed row and the bound test. The per-connector emission packets that tracked the work are closed.
- Eleven contracts wait on an engine property medulla core has not declared yet: medulla core (c08fdc7) declares no `timelineChannel`, `observesService`, `sameHost`, `readsData`, `sameHostname`, `loadsProcess`, `evidencesControl`, `securesRepository`, `sameMediaItem`, `citesCapture` or `protectedByApp`. The pending medulla rows are M-0, M-1 to M-3, M-5 to M-8, M-10 to M-15, M-17 and M-18; the questions' steps carry the pending-property note (row and packet per join).
- Three contracts need no engine row: `aliasOf` (core-foundation-v1, identity-links-v1), `coversService` (commercial-v1) and `requiresNutrient` (nutrition-v1) are declared in medulla core.

### Retired contract rows: the delivered state

- `identity-alias-links` → join J102, contract `SCION-SOURCE-INGEST-R926.13` in scion-sdk; emitters: main @ 95d0ec4, keycloak-agent @ 4b8a4e6, gramps-mcp @ cfa2180; no engine wait: the property is declared in medulla core.
- `secret-repo-reference` → join J106, contract `SCION-SOURCE-INGEST-R926.14` in scion-sdk; emitters: main @ 95d0ec4, github-agent @ 077199c, openbao-mcp @ d2d4eaa, lgtm-mcp @ cbd4cb1, core @ c08fdc7; the engine property `securesRepository` is not declared in medulla core yet (row M-10, owner medulla; files on the medulla release line).
- `workload-identity-link` → join J107, contract `SCION-SOURCE-INGEST-R926.18` in scion-sdk; emitters: main @ 95d0ec4, keycloak-agent @ 4b8a4e6, portainer-agent @ 9d92a58, okta-agent @ 60ba7ae, core @ c08fdc7; the engine property `protectedByApp` is not declared in medulla core yet (row M-14, owner medulla; files on the medulla release line).
- `workload-inventory-link` → join J108, contract `SCION-SOURCE-INGEST-R926.7` in scion-sdk; emitters: main @ 95d0ec4, ansible-tower-mcp @ b90f5c2, home-assistant-agent @ 3aadadf, portainer-agent @ 9d92a58, spark-mcp @ a16b94e, objectstore-mcp @ 3b1aa10, fan-manager @ 26782dd, core @ c08fdc7; the engine property `sameHost` is not declared in medulla core yet (row M-3, owner medulla; files on the medulla release line).
- `network-edge-link` → join J109, contract `SCION-SOURCE-INGEST-R926.10` in scion-sdk; emitters: main @ 95d0ec4, caddy-mcp @ a58cdd7, cloudflare-mcp @ 5c7a149, adguard-home-agent @ a25584b, technitium-dns-mcp @ 8885b7a, core @ c08fdc7; the engine property `sameHostname` is not declared in medulla core yet (row M-6, owner medulla; files on the medulla release line).
- `control-evidence-link` → join J110, contract `SCION-SOURCE-INGEST-R926.12` in scion-sdk; emitters: main @ 95d0ec4, ciso-assistant-api @ e19cb57, servicenow-api @ 611fc77, core @ c08fdc7; the engine property `evidencesControl` is not declared in medulla core yet (row M-8, owner medulla; files on the medulla release line).
- `incident-timeline-link` → join J111, contract `SCION-SOURCE-INGEST-R926.5` in scion-sdk; emitters: main @ 95d0ec4, servicenow-api @ 611fc77, mattermost-mcp @ e600521, listmonk-api @ c7155fa, core @ c08fdc7; the engine property `timelineChannel` is not declared in medulla core yet (row M-1, owner medulla; files on the medulla release line).
- `customer-commitment-link` → join J112, contract `SCION-SOURCE-INGEST-R926.8` in scion-sdk; emitters: main @ 95d0ec4, twenty-mcp @ a248ba6, servicenow-api @ 611fc77, leanix-agent @ 0d74cf2; no engine wait: the property is declared in medulla core.
- `code-data-link` → join J113, contract `SCION-SOURCE-INGEST-R926.9` in scion-sdk; emitters: main @ 95d0ec4, sql-mcp @ c42ec95, vector-mcp @ 0eee79d, core @ c08fdc7; the engine property `readsData` is not declared in medulla core yet (row M-5, owner medulla; files on the medulla release line).
- `service-slo-link` → join J115, contract `SCION-SOURCE-INGEST-R926.6` in scion-sdk; emitters: main @ 95d0ec4, servicenow-api @ 611fc77, grafana-mcp @ 532ba24, langfuse-agent @ 64129c4, uptime-kuma-agent @ 0795a72, clarity-api @ cc565df, leanix-agent @ 0d74cf2, core @ c08fdc7; the engine property `observesService` is not declared in medulla core yet (row M-2, owner medulla; files on the medulla release line).
- `process-instance-link` → join J116, contract `SCION-SOURCE-INGEST-R926.11` in scion-sdk; emitters: main @ 95d0ec4, camunda-mcp @ fea2785, archimate-mcp @ d3d38b2, leanix-agent @ 0d74cf2, core @ c08fdc7; the engine property `loadsProcess` is not declared in medulla core yet (row M-7, owner medulla; files on the medulla release line).
- `meal-nutrition-link` → join J117, contract `SCION-SOURCE-INGEST-R926.20` in scion-sdk; emitters: main @ 95d0ec4, mealie-mcp @ 5d10c7c, wger-agent @ 5495fcf; no engine wait: the property is declared in medulla core.
- `media-library-link` → join J118, contract `SCION-SOURCE-INGEST-R926.15` in scion-sdk; emitters: main @ 95d0ec4, hdhomerun-mcp @ 0ffb937, media-downloader @ 0429798, audiobookshelf-mcp @ efb257c, owncast-agent @ 4b66b15, rom-manager @ 327541e, jellyfin-mcp @ 800dcef, core @ c08fdc7; the engine property `sameMediaItem` is not declared in medulla core yet (row M-11, owner medulla; files on the medulla release line).
- `source-citation-link` → join J119, contract `SCION-SOURCE-INGEST-R926.17` in scion-sdk; emitters: main @ 95d0ec4, archivebox-api @ a70474b, lucerna-mcp @ 648c25f, webarchiver @ bd181ae, gramps-mcp @ cfa2180, pulselink-mcp @ a7fa510, core @ c08fdc7; the engine property `citesCapture` is not declared in medulla core yet (row M-13, owner medulla; files on the medulla release line).
- `traffic-planning` → join J099, delivered inside the catalogued entry transit-mobility-mcp @ cc0f06e (row `CONN-TRANSIT-MOBILITY-MCP-R006`, filed d0f8193; bound test tests/test_api_client.py::test_traffic_operations_call_their_endpoints); no engine wait.

### `cdc-table-link` — Table-to-stream link (`SCION-CDC-TABLE-R001`, rank 3)

- Closes MISSING steps: UC-Q2#6, UC-Q29#4.
- Filed: `SCION-SOURCE-INGEST-R926.19` in scion-sdk (3a7edf06); medulla: pending Claude. State: **partly**. Owner: kafka-mcp.
- Evidence: the table side is delivered — sql-mcp emits the normalized table key on main @ c42ec95 (row CONN-SQL-MCP-CONNECTOR-CONTENT-R010; bound test tests/test_link_emission.py::test_a_table_carries_the_normalized_key_of_each_contract) — but the stream side never landed: kafka-mcp emits no cdc-table-link edge on main @ 2a4a683 (the wave-2 packet hit a rebase conflict and was never merged); `kafka_mcp/ontology/kafka.ttl` declares `tracksTable` (range core:Table) but nothing emits the edge.
- Contract: key kind `table`, key `table:{database}.{schema}.{table}` — the key of the code-to-data contract (the same normalization); a topic uses `topic:{topic}`. Mode: anchor and reference.
- Core vocabulary: derived property `tracksTable` — existing in the connector: `kafka_mcp/ontology/kafka.ttl` declares `tracksTable` with range core:Table; dataplatform-v1 declares Table. Medulla core declares no tracksTable (M-15 pending).
- Emitters (repository, classes, where the key is read):
  - anchor: `sql-mcp` — DatabaseTable; the logical table key (shared with the code-to-data contract); delivered on main @ c42ec95.
  - reference: `kafka-mcp` — CdcConnector, Topic; the connector's `table.include.list` entries, one edge per table; not on main.
- Closure order: (1) `PK-C-kafka-mcp` ships the reference-side emission; (2) `PK-MED-2` declares `tracksTable` over the key (M-15); (3) `PK-CAT-1` flips UC-Q2#6 and UC-Q29#4 in `questions.md` and `universe.json` and this ledger entry to closed.

### `robot-device-link` — Robot-device link (`SCION-ROBOT-DEVICE-R001`, rank 2)

- Closes MISSING steps: UC-Q22#2, UC-Q23#1, UC-Q24#3.
- Filed: `SCION-SOURCE-INGEST-R926.16` in scion-sdk (3a7edf06); medulla: pending Claude. State: **partly**. Owner: firmwright-connector.
- Evidence: the device side is delivered — home-assistant-agent emits the device key edges on main @ 3aadadf (row CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008; bound test tests/test_device_link_emission.py::test_a_device_with_a_hardware_address_carries_both_key_edges) — but the board side never landed: firmwright-connector serves no robot-device-link edge on main @ 3c2232e (`board_list` records with no ontology link), and the medulla robotics vocabulary is not filed (M-12, M-17).
- Contract: key kind `device`, key `device:{id}` — the lower-case hardware identifier (serial number or hardware address, separators removed). Mode: peer identity (every side declares `hasLinkKey`).
- Core vocabulary: derived property `sameDevice` — NEW: medulla core declares no robot, controller or mission class (`machine-v1` covers servers only); a robotics vocabulary row is a prerequisite on the medulla side.
- Emitters (repository, classes, where the key is read):
  - peer: `home-assistant-agent` — Device, SensorReading, Area; the device identifiers connection tuple (hardware address); delivered on main @ 3aadadf.
  - peer: `firmwright-connector` — BoardInventory (board_list result); the board serial number from `board_list`; not on main.
- Closure order: (1) `PK-C-firmwright-connector` ships the board-side emission; (2) `PK-MED-3` declares the robotics vocabulary and `PK-MED-2` declares `sameDevice` over the key (M-17, M-12); (3) `PK-CAT-1` flips UC-Q22#2, UC-Q23#1 and UC-Q24#3 in `questions.md` and `universe.json` and this ledger entry to closed.

### Data families and the venue

#### `broadband` — `CONN-COMMUNITY-DATA-R004` (townsquare-connector)

- State: **closed**. Used by: UC-Q9.
- Evidence: townsquare-connector serves broadband availability and service area reads on main @ 8bcd6d9 (row CONN-TOWNSQUARE-CONNECTOR-R006, filed 625ebad; bound test tests/test_connector_sources.py::test_broadband_source_maps_provider_technology_and_speed_tier), but the workspace manifest does not name the carrier, so the catalogue cannot ground this join on an entry; the join waits on repository-manager naming the carrier in the workspace manifest.
- Filed: `CONN-TOWNSQUARE-CONNECTOR-R006` (625ebad).
- Closure work: repository-manager names the carrier in the workspace manifest (packet `PK-MAN-1`); then `PK-CAT-1` flips the family's MISSING join in `universe.json` and the question metadata to EXISTS with the file and function as grounding.

#### `census-community` — `CONN-COMMUNITY-DATA-R001` (townsquare-connector)

- State: **closed**. Used by: UC-Q9.
- Evidence: `townsquare_connector/api_client.py::CensusApi.acs5_data` (ACS 5-year data by geography through the `get` and `for` parameters) and `acs5_variables`; `connector_sources.py` declares `census_census_data` (record type `CensusData`) and `townsquare_connector/ontology/townsquare.ttl` declares `CensusData` with its region join properties. Decennial tables are not served; UC-Q9 needs demand and workforce, which the 5-year survey carries. Note: the operation text says the key refusal is unverified end to end. The workspace manifest does not name townsquare-connector, so the catalogue cannot ground the join on an entry.
- Filed: no dedicated family row was filed; the carrier serves the source on main @ 8bcd6d9.
- Closure work: repository-manager names the carrier in the workspace manifest (packet `PK-MAN-1`); then `PK-CAT-1` flips the family's MISSING join in `universe.json` and the question metadata to EXISTS with the file and function as grounding.

#### `crime-incidents` — `CONN-COMMUNITY-DATA-R002` (townsquare-connector)

- State: **closed**. Used by: UC-Q9.
- Evidence: townsquare-connector serves recorded crime incident reads on main @ 8bcd6d9 (row CONN-TOWNSQUARE-CONNECTOR-R004, filed 625ebad; bound test tests/test_connector_sources.py::test_incident_source_maps_place_and_time), but the workspace manifest does not name the carrier, so the catalogue cannot ground this join on an entry; the join waits on repository-manager naming the carrier in the workspace manifest.
- Filed: `CONN-TOWNSQUARE-CONNECTOR-R004` (625ebad).
- Closure work: repository-manager names the carrier in the workspace manifest (packet `PK-MAN-1`); then `PK-CAT-1` flips the family's MISSING join in `universe.json` and the question metadata to EXISTS with the file and function as grounding.

#### `elevation-lidar` — `CONN-STRATIGRAPH-R002` (stratigraph-connector)

- State: **closed**. Used by: UC-Q9.
- Evidence: stratigraph-connector serves parcel-scale elevation and lidar reads on main @ adb2c52 (row CONN-STRATIGRAPH-CONNECTOR-R005, filed 93273bd; bound test tests/test_land_reads.py::test_elevation_point_calls_its_endpoint), but the workspace manifest does not name the carrier, so the catalogue cannot ground this join on an entry; the join waits on repository-manager naming the carrier in the workspace manifest.
- Filed: `CONN-STRATIGRAPH-CONNECTOR-R005` (93273bd).
- Closure work: repository-manager names the carrier in the workspace manifest (packet `PK-MAN-1`); then `PK-CAT-1` flips the family's MISSING join in `universe.json` and the question metadata to EXISTS with the file and function as grounding.

#### `environmental-sites` — `CONN-INFRA-SITES-R004` (utilityline-connector)

- State: **closed**. Used by: UC-Q9.
- Evidence: utilityline-connector serves environmental cleanup site and permitted facility reads on main @ bc08f67 (row CONN-UTILITYLINE-CONNECTOR-R007, filed accaeba; bound test tests/test_connector_sources.py::test_environmental_site_source_maps_registry_id_permits_and_status), but the workspace manifest does not name the carrier, so the catalogue cannot ground this join on an entry; the join waits on repository-manager naming the carrier in the workspace manifest.
- Filed: `CONN-UTILITYLINE-CONNECTOR-R007` (accaeba).
- Closure work: repository-manager names the carrier in the workspace manifest (packet `PK-MAN-1`); then `PK-CAT-1` flips the family's MISSING join in `universe.json` and the question metadata to EXISTS with the file and function as grounding.

#### `firmware-toolchain` — `CONN-FIRMWRIGHT-R001` (firmwright-connector)

- State: **closed**. Used by: UC-Q8, UC-Q22, UC-Q24, UC-Q28.
- Evidence: firmwright-connector serves firmware test runs and a second toolchain on main @ 3c2232e (row CONN-FIRMWRIGHT-CONNECTOR-R004, filed 8060ad8; bound test tests/test_api_client.py::test_firmware_test_and_second_toolchain_vectors_run_their_commands), but the workspace manifest does not name the carrier, so the catalogue cannot ground this join on an entry; the join waits on repository-manager naming the carrier in the workspace manifest.
- Filed: `CONN-FIRMWRIGHT-CONNECTOR-R004` (8060ad8).
- Closure work: repository-manager names the carrier in the workspace manifest (packet `PK-MAN-1`); then `PK-CAT-1` flips the family's MISSING join in `universe.json` and the question metadata to EXISTS with the file and function as grounding.

#### `flood-hazard` — `CONN-BREAKWATER-R001` (breakwater-connector)

- State: **closed**. Used by: UC-Q9.
- Evidence: breakwater-connector serves flood hazard, gauge, surge and rainfall reads on main @ b09df8c (row CONN-BREAKWATER-CONNECTOR-R004, filed 44351c7; bound test tests/test_hazard_reads.py::test_rainfall_operation_calls_its_endpoint_and_returns_the_table_text), but the workspace manifest does not name the carrier, so the catalogue cannot ground this join on an entry; the join waits on repository-manager naming the carrier in the workspace manifest.
- Filed: `CONN-BREAKWATER-CONNECTOR-R004` (44351c7).
- Closure work: repository-manager names the carrier in the workspace manifest (packet `PK-MAN-1`); then `PK-CAT-1` flips the family's MISSING join in `universe.json` and the question metadata to EXISTS with the file and function as grounding.

#### `groundwater` — `CONN-INFRA-SITES-R002` (utilityline-connector)

- State: **closed**. Used by: UC-Q9.
- Evidence: utilityline-connector serves groundwater level and water district reads on main @ bc08f67 (row CONN-UTILITYLINE-CONNECTOR-R005, filed accaeba; bound test tests/test_connector_sources.py::test_water_district_source_maps_name_and_status), but the workspace manifest does not name the carrier, so the catalogue cannot ground this join on an entry; the join waits on repository-manager naming the carrier in the workspace manifest.
- Filed: `CONN-UTILITYLINE-CONNECTOR-R005` (accaeba).
- Closure work: repository-manager names the carrier in the workspace manifest (packet `PK-MAN-1`); then `PK-CAT-1` flips the family's MISSING join in `universe.json` and the question metadata to EXISTS with the file and function as grounding.

#### `oil-gas-wells` — `CONN-INFRA-SITES-R003` (utilityline-connector)

- State: **closed**. Used by: UC-Q9.
- Evidence: utilityline-connector serves oil and gas well and pipeline reads on main @ bc08f67 (row CONN-UTILITYLINE-CONNECTOR-R006, filed accaeba; bound test tests/test_connector_sources.py::test_well_source_maps_identifier_status_operator_and_county), but the workspace manifest does not name the carrier, so the catalogue cannot ground this join on an entry; the join waits on repository-manager naming the carrier in the workspace manifest.
- Filed: `CONN-UTILITYLINE-CONNECTOR-R006` (accaeba).
- Closure work: repository-manager names the carrier in the workspace manifest (packet `PK-MAN-1`); then `PK-CAT-1` flips the family's MISSING join in `universe.json` and the question metadata to EXISTS with the file and function as grounding.

#### `parcel-records` — `CONN-LAND-RECORDS-R001` (deedline-connector)

- State: **closed**. Used by: UC-Q9.
- Evidence: deedline-connector serves typed parcel and appraisal record sources on main @ 3e80366 (row CONN-DEEDLINE-CONNECTOR-R004, filed 7b29c6b; bound test tests/test_connector_sources.py::test_parcel_source_maps_the_declared_fields), but the workspace manifest does not name the carrier, so the catalogue cannot ground this join on an entry; the join waits on repository-manager naming the carrier in the workspace manifest.
- Filed: `CONN-DEEDLINE-CONNECTOR-R004` (7b29c6b).
- Closure work: repository-manager names the carrier in the workspace manifest (packet `PK-MAN-1`); then `PK-CAT-1` flips the family's MISSING join in `universe.json` and the question metadata to EXISTS with the file and function as grounding.

#### `pcb-fabrication` — `CONN-TRACEWRIGHT-R001` (tracewright-connector)

- State: **closed**. Used by: UC-Q8, UC-Q28.
- Evidence: tracewright-connector serves PCB fabrication and assembly record vectors on main @ c5954b3 (row CONN-TRACEWRIGHT-CONNECTOR-R004, filed 7ad680a; bound test tests/test_api_client.py::test_fabrication_vectors_run_their_commands), but the workspace manifest does not name the carrier, so the catalogue cannot ground this join on an entry; the join waits on repository-manager naming the carrier in the workspace manifest.
- Filed: `CONN-TRACEWRIGHT-CONNECTOR-R004` (7ad680a).
- Closure work: repository-manager names the carrier in the workspace manifest (packet `PK-MAN-1`); then `PK-CAT-1` flips the family's MISSING join in `universe.json` and the question metadata to EXISTS with the file and function as grounding.

#### `permits-comparables` — `CONN-LAND-RECORDS-R003` (deedline-connector)

- State: **closed**. Used by: UC-Q9.
- Evidence: deedline-connector serves typed permit and sales comparable sources on main @ 3e80366 (row CONN-DEEDLINE-CONNECTOR-R006, filed 7b29c6b; bound test tests/test_connector_sources.py::test_permit_and_comparable_sources_map_their_fields), but the workspace manifest does not name the carrier, so the catalogue cannot ground this join on an entry; the join waits on repository-manager naming the carrier in the workspace manifest.
- Filed: `CONN-DEEDLINE-CONNECTOR-R006` (7b29c6b).
- Closure work: repository-manager names the carrier in the workspace manifest (packet `PK-MAN-1`); then `PK-CAT-1` flips the family's MISSING join in `universe.json` and the question metadata to EXISTS with the file and function as grounding.

#### `power-grid` — `CONN-INFRA-SITES-R001` (utilityline-connector)

- State: **closed**. Used by: UC-Q9.
- Evidence: utilityline-connector serves power grid queue and service area reads on main @ bc08f67 (row CONN-UTILITYLINE-CONNECTOR-R004, filed accaeba; bound test tests/test_connector_sources.py::test_power_grid_queue_source_maps_its_fields), but the workspace manifest does not name the carrier, so the catalogue cannot ground this join on an entry; the join waits on repository-manager naming the carrier in the workspace manifest.
- Filed: `CONN-UTILITYLINE-CONNECTOR-R004` (accaeba).
- Closure work: repository-manager names the carrier in the workspace manifest (packet `PK-MAN-1`); then `PK-CAT-1` flips the family's MISSING join in `universe.json` and the question metadata to EXISTS with the file and function as grounding.

#### `protected-species` — `CONN-FIELDGUIDE-R001` (fieldguide-connector)

- State: **closed**. Used by: UC-Q9.
- Evidence: fieldguide-connector serves protected species range and survey window reads on main @ a4ca89c (row CONN-FIELDGUIDE-CONNECTOR-R004, filed 5256733; bound test tests/test_protected_species.py::test_threat_status_calls_its_endpoint_with_the_taxon_key), but the workspace manifest does not name the carrier, so the catalogue cannot ground this join on an entry; the join waits on repository-manager naming the carrier in the workspace manifest.
- Filed: `CONN-FIELDGUIDE-CONNECTOR-R004` (5256733).
- Closure work: repository-manager names the carrier in the workspace manifest (packet `PK-MAN-1`); then `PK-CAT-1` flips the family's MISSING join in `universe.json` and the question metadata to EXISTS with the file and function as grounding.

#### `school-districts` — `CONN-COMMUNITY-DATA-R003` (townsquare-connector)

- State: **closed**. Used by: UC-Q9.
- Evidence: townsquare-connector serves school district boundary and performance reads on main @ 8bcd6d9 (row CONN-TOWNSQUARE-CONNECTOR-R005, filed 625ebad; bound test tests/test_connector_sources.py::test_school_district_source_maps_performance_records), but the workspace manifest does not name the carrier, so the catalogue cannot ground this join on an entry; the join waits on repository-manager naming the carrier in the workspace manifest.
- Filed: `CONN-TOWNSQUARE-CONNECTOR-R005` (625ebad).
- Closure work: repository-manager names the carrier in the workspace manifest (packet `PK-MAN-1`); then `PK-CAT-1` flips the family's MISSING join in `universe.json` and the question metadata to EXISTS with the file and function as grounding.

#### `soils` — `CONN-STRATIGRAPH-R001` (stratigraph-connector)

- State: **closed**. Used by: UC-Q9.
- Evidence: stratigraph-connector serves soil survey map and capability class reads on main @ adb2c52 (row CONN-STRATIGRAPH-CONNECTOR-R004, filed 93273bd; bound test tests/test_land_reads.py::test_soil_operations_call_their_endpoints), but the workspace manifest does not name the carrier, so the catalogue cannot ground this join on an entry; the join waits on repository-manager naming the carrier in the workspace manifest.
- Filed: `CONN-STRATIGRAPH-CONNECTOR-R004` (93273bd).
- Closure work: repository-manager names the carrier in the workspace manifest (packet `PK-MAN-1`); then `PK-CAT-1` flips the family's MISSING join in `universe.json` and the question metadata to EXISTS with the file and function as grounding.

#### `storm-tracks` — `CONN-BREAKWATER-R002` (breakwater-connector)

- State: **closed**. Used by: UC-Q9.
- Evidence: breakwater-connector serves storm track history and inland penetration reads on main @ b09df8c (row CONN-BREAKWATER-CONNECTOR-R005, filed 44351c7; bound test tests/test_hazard_reads.py::test_storm_track_history_calls_its_endpoint_with_the_storm_identifier), but the workspace manifest does not name the carrier, so the catalogue cannot ground this join on an entry; the join waits on repository-manager naming the carrier in the workspace manifest.
- Filed: `CONN-BREAKWATER-CONNECTOR-R005` (44351c7).
- Closure work: repository-manager names the carrier in the workspace manifest (packet `PK-MAN-1`); then `PK-CAT-1` flips the family's MISSING join in `universe.json` and the question metadata to EXISTS with the file and function as grounding.

#### `wetlands` — `CONN-STRATIGRAPH-R003` (stratigraph-connector)

- State: **closed**. Used by: UC-Q9.
- Evidence: stratigraph-connector serves wetland inventory and determination reads on main @ adb2c52 (row CONN-STRATIGRAPH-CONNECTOR-R006, filed 93273bd; bound test tests/test_land_reads.py::test_wetland_features_calls_its_endpoint_and_returns_the_classification), but the workspace manifest does not name the carrier, so the catalogue cannot ground this join on an entry; the join waits on repository-manager naming the carrier in the workspace manifest.
- Filed: `CONN-STRATIGRAPH-CONNECTOR-R006` (93273bd).
- Closure work: repository-manager names the carrier in the workspace manifest (packet `PK-MAN-1`); then `PK-CAT-1` flips the family's MISSING join in `universe.json` and the question metadata to EXISTS with the file and function as grounding.

#### `zoning-land-use` — `CONN-LAND-RECORDS-R002` (deedline-connector)

- State: **closed**. Used by: UC-Q9.
- Evidence: deedline-connector serves typed zoning and land-use map sources on main @ 3e80366 (row CONN-DEEDLINE-CONNECTOR-R005, filed 7b29c6b; bound test tests/test_connector_sources.py::test_zoning_sources_map_district_code_and_designation), but the workspace manifest does not name the carrier, so the catalogue cannot ground this join on an entry; the join waits on repository-manager naming the carrier in the workspace manifest.
- Filed: `CONN-DEEDLINE-CONNECTOR-R005` (7b29c6b).
- Closure work: repository-manager names the carrier in the workspace manifest (packet `PK-MAN-1`); then `PK-CAT-1` flips the family's MISSING join in `universe.json` and the question metadata to EXISTS with the file and function as grounding.

#### `living-city-render` — `ARBORA-LIVING-CITY-R001` (arbora)

- State: **open**. Used by: UC-Q9.
- Evidence: No served venue operation: `arbora/world/queries.py` serves `world.bbox`, `world.nearby`, `world.track`, `world.timeline`, `world.layers.rollup` and `world.entity.resolve` over the geospatial model only; the city engine (arbora-city) holds the render and simulation specs, not a land-plan source.
- Filed: `ARBORA-WORLD-R009` (1a8dd185, not pushed).
- Closure work: `PK-D-arbora` implements the filed row (operations or vectors, contract steps with declared refusals, source declarations, ontology class), then `PK-CAT-1` flips the entry in UC-Q9 (or its question) and `universe.json` (the family's MISSING join) to EXISTS with the file and function as grounding.

## Medulla rows to file

Medulla's main is behind the release line, so these rows are not filed. Claude files them on the release line in `specs/cross-source-competency` (family `MEDULLA-CQ-XSRC`, next free `R###`, children where the family uses them) and `specs/world-view-ontology` for the vocabulary rows. A row that cites `SCION-SOURCE-INGEST-R926.<k>` needs a contract naming both rows (`contract-coverage`).

### M-0 link-key module (packet PK-MED-1)

**Link-key vocabulary module.** Stage: ontology. The engine must declare `core:LinkKey` (an entity whose id is `linkkey:<contract>:<key>`), `core:hasLinkKey` (a record to its key) and `core:referencesLinkKey` (a reference record to the same key) in a new module `link-keys-v1.ttl`. The module must carry a shape that requires one normalized key per key node and refuses two contracts that share a key id prefix. Trigger: When a connector change set lands a key node and two records link to it. Outcome: Both records are reachable from each other through the key node. Refuses: none. Caller chain: connector sync → `SourceIngest` commit → the graph store → `GraphSchema` `ImportOntology` (the module is attached through the same path as `identity-links-v1.ttl`). Shape: `crates/medulla-core/ontology/link-keys-v1.ttl` and `link-keys-v1.shapes.ttl` (planned); it reuses the module loader that attaches `identity-links-v1.ttl`. Depends: none. Bound test: `crates/medulla-rdf/tests/link_keys_module.rs::key_node_joins_two_records` (planned).

### M-1 `incident-timeline-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.5`)

**Incident-to-timeline link: derive `timelineChannel` over the shared `incident` key.** Stage: ontology and query. The engine must declare `timelineChannel` (domain: Incident or Change; range: MessageChannel, MailingList or EmailCampaign) as a property chain over `hasLinkKey` and the reference relationship `timelineOf`. Core vocabulary state: NEW: no core property links an incident to a channel (only `affectsService`, `affectsConfigurationItem`, and `channelOf` for social posts exist). The row adds a shape that requires the key node id to match `linkkey:incident-timeline-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (servicenow-api, microsoft-agent, onetrust-api) and the reference sources (mattermost-mcp, listmonk-api) emit. Trigger: When a query asks for `timelineChannel` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_incident_timeline.rs::incident_timeline_chain_joins_both_sides` (planned).

### M-2 `service-slo-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.6`)

**Service-to-SLO link: derive `observesService` over the shared `service` key.** Stage: ontology and query. The engine must declare `observesService` (domain: Monitor, Dashboard, StatusPage or Panel; range: Service or BusinessService) as a property chain over `hasLinkKey` and the reference relationship `observesService`. Core vocabulary state: partly existing: it4it_delivery-v1 declares `monitorsItem` (Monitor to ConfigurationItem), `targetsService` (ServiceLevelTarget to BusinessService) and `panelOf`; NEW: `observesService` for dashboards, status pages and observation sources. The row adds a shape that requires the key node id to match `linkkey:service-slo-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (servicenow-api, leanix-agent, container-manager-mcp) and the reference sources (uptime-kuma-agent, grafana-mcp, langfuse-agent, clarity-api) emit. Trigger: When a query asks for `observesService` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_service_slo.rs::service_slo_chain_joins_both_sides` (planned).

### M-3 `workload-inventory-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.7`)

**Workload inventory link: derive `sameHost` over the shared `host` key.** Stage: ontology and query. The engine must declare `sameHost` (domain: Host, Machine, Device or Workload; range: the same) as a property chain over `hasLinkKey` and the reference relationship `hasLinkKey`. Core vocabulary state: existing: infrastructure-v1 declares `hostedBy`, `runsOn`, `containerRunsOn`, `serviceRunsOn`, `deployedOn`; NEW: the symmetric derived `sameHost` over the key. The row adds a shape that requires the key node id to match `linkkey:workload-inventory-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (systems-manager, container-manager-mcp, portainer-agent, ansible-tower-mcp, home-assistant-agent, frigate-mcp, fan-manager, spark-mcp, objectstore-mcp) and the reference sources (none) emit. Trigger: When a query asks for `sameHost` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_workload_inventory.rs::workload_inventory_chain_joins_both_sides` (planned).

### M-4 `customer-commitment-link` (retired 2026-12-15; no engine row remains)

**Commitment-to-service link: `coversService` is declared; no engine row remains.** The engine already declares `coversService` in `commercial-v1` (with `contractCustomer`, `opportunityCustomer` and `affectsService`), so join J112 needed no engine property declaration and flipped to EXISTS on the emitter side (twenty-mcp @ a248ba6, servicenow-api @ 611fc77, leanix-agent @ 0d74cf2). The planned chain derivation over `hasLinkKey` remains optional future work; no row is pending.

### M-5 `code-data-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.9`)

**Code-to-data link: derive `readsData` over the shared `table` key.** Stage: ontology and query. The engine must declare `readsData` (domain: CodeSymbol; range: Table, Topic or Collection) as a property chain over `hasLinkKey` and the reference relationship `readsData`. Core vocabulary state: NEW: dataplatform-v1 has `readsDataset`/`writesDataset` for transformation runs only; no core property links a code symbol to data. The row adds a shape that requires the key node id to match `linkkey:code-data-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (sql-mcp, vector-mcp, data-science-mcp) and the reference sources (medulla repository index (not a connector)) emit. Trigger: When a query asks for `readsData` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_code_data.rs::code_data_chain_joins_both_sides` (planned).

### M-6 `network-edge-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.10`)

**Network edge link: derive `sameHostname` over the shared `hostname` key.** Stage: ontology and query. The engine must declare `sameHostname` (domain: ProxyRoute, DnsRecord, DNSRewrite, Tunnel; range: the same) as a property chain over `hasLinkKey` and the reference relationship `hasLinkKey`. Core vocabulary state: existing: infrastructure-v1 declares `routesTo`, `resolvesDNSFor`, `managesDNSFor`, `servesEndpoint`; NEW: the symmetric derived `sameHostname`. The row adds a shape that requires the key node id to match `linkkey:network-edge-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (caddy-mcp, cloudflare-mcp, technitium-dns-mcp, adguard-home-agent, tunnel-manager) and the reference sources (none) emit. Trigger: When a query asks for `sameHostname` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_network_edge.rs::network_edge_chain_joins_both_sides` (planned).

### M-7 `process-instance-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.11`)

**Process-to-instance link: derive `loadsProcess` over the shared `process` key.** Stage: ontology and query. The engine must declare `loadsProcess` (domain: CalendarEvent or Application; range: ProcessModel) as a property chain over `hasLinkKey` and the reference relationship `loadsProcess`. Core vocabulary state: partly existing: process_intelligence-v1 declares `instanceOfProcessModel` (ProcessInstance to ProcessModelVersion); NEW: `loadsProcess`. The row adds a shape that requires the key node id to match `linkkey:process-instance-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (camunda-mcp, archimate-mcp) and the reference sources (leanix-agent, microsoft-agent, nextcloud-agent) emit. Trigger: When a query asks for `loadsProcess` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_process_instance.rs::process_instance_chain_joins_both_sides` (planned).

### M-8 `control-evidence-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.12`)

**Control-to-evidence link: derive `evidencesControl` over the shared `control` key.** Stage: ontology and query. The engine must declare `evidencesControl` (domain: Incident, ComplianceIssue, Inventory or Asset; range: SecurityControl) as a property chain over `hasLinkKey` and the reference relationship `evidencesControl`. Core vocabulary state: partly existing: government-v1 declares `implementsControl`, `assessmentCovers`, `mitigatesRisk`; NEW: `evidencesControl`. The row adds a shape that requires the key node id to match `linkkey:control-evidence-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (ciso-assistant-api) and the reference sources (onetrust-api, global-law-connector, servicenow-api) emit. Trigger: When a query asks for `evidencesControl` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_control_evidence.rs::control_evidence_chain_joins_both_sides` (planned).

### M-9 `identity-alias-links` (retired 2026-12-15; no engine row remains)

**Identity alias emission: `aliasOf` is declared; no engine row remains.** The engine already declares `:aliasOf` in core-foundation-v1 and identity-links-v1 (the latter entails owl:sameAs and is attached per tenant), so join J102 needed no engine property declaration and flipped to EXISTS on the emitter side (keycloak-agent @ 4b8a4e6, gramps-mcp @ cfa2180). The planned chain derivation over `hasLinkKey` remains optional future work; no row is pending.

### M-10 `secret-repo-reference` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.14`)

**Secret-to-repository reference: derive `securesRepository` over the shared `repository` key.** Stage: ontology and query. The engine must declare `securesRepository` (domain: Credential or Alert; range: Repository) as a property chain over `hasLinkKey` and the reference relationship `securesRepository`. Core vocabulary state: partly existing: software-v1 declares Repository and hr-v1 Credential; NEW: `securesRepository`. The row adds a shape that requires the key node id to match `linkkey:secret-repo-reference:` plus the normalized key, and one authority seed per class that the anchor and peer sources (github-agent) and the reference sources (lgtm-mcp, openbao-mcp) emit. Delivery state (2026-12-15): the join flipped to EXISTS with the engine wait on the delivered emitters (github-agent @ 077199c, openbao-mcp @ d2d4eaa, lgtm-mcp @ cbd4cb1); vaultwarden-mcp is withdrawn and is not cited in the join's evidence. Trigger: When a query asks for `securesRepository` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_secret_repo.rs::secret_repo_chain_joins_both_sides` (planned).

### M-11 `media-library-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.15`)

**Media-item link: derive `sameMediaItem` over the shared `media` key.** Stage: ontology and query. The engine must declare `sameMediaItem` (domain: MediaItem; range: MediaItem) as a property chain over `hasLinkKey` and the reference relationship `hasLinkKey`. Core vocabulary state: existing: media-v1 declares `inLibrary`, `transfersMedia`, `requestsMedia`; NEW: the symmetric derived `sameMediaItem`. The row adds a shape that requires the key node id to match `linkkey:media-library-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (jellyfin-mcp, audiobookshelf-mcp, immich-api, nextcloud-agent, media-downloader, hdhomerun-mcp, owncast-agent, rom-manager) and the reference sources (none) emit. Trigger: When a query asks for `sameMediaItem` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_media_library.rs::media_library_chain_joins_both_sides` (planned).

### M-12 `robot-device-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.16`)

**Robot-device link: derive `sameDevice` over the shared `device` key.** Stage: ontology and query. The engine must declare `sameDevice` (domain: Device, Controller; range: the same) as a property chain over `hasLinkKey` and the reference relationship `hasLinkKey`. Core vocabulary state: NEW: medulla core declares no robot, controller or mission class (`machine-v1` covers servers only); a robotics vocabulary row is a prerequisite on the medulla side. The row adds a shape that requires the key node id to match `linkkey:robot-device-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (home-assistant-agent, firmwright-connector) and the reference sources (none) emit. Trigger: When a query asks for `sameDevice` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_robot_device.rs::robot_device_chain_joins_both_sides` (planned). Delivery state (2026-12-15): home-assistant-agent emits the device key edges on main @ 3aadadf (row CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008); firmwright-connector serves no robot-device-link edge on main. The row stays pending with the robotics vocabulary (M-17) and the firmwright emitter.

### M-13 `source-citation-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.17`)

**Citation-to-capture link: derive `citesCapture` over the shared `url` key.** Stage: ontology and query. The engine must declare `citesCapture` (domain: Citation, SearchHit or Source; range: WebCapture) as a property chain over `hasLinkKey` and the reference relationship `citesCapture`. Core vocabulary state: partly existing: retrieval-v1 declares Citation and WebCapture and documentation-v1 `hasArchiveResult`; NEW: `citesCapture`. The row adds a shape that requires the key node id to match `linkkey:source-citation-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (webarchiver, archivebox-api) and the reference sources (gramps-mcp, lucerna-mcp, pulselink-mcp) emit. Trigger: When a query asks for `citesCapture` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_source_citation.rs::source_citation_chain_joins_both_sides` (planned).

### M-14 `workload-identity-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.18`)

**Identity-to-workload link: derive `protectedByApp` over the shared `app` key.** Stage: ontology and query. The engine must declare `protectedByApp` (domain: Deployment, Stack, ProxyRoute or Account; range: App (identity-provider application)) as a property chain over `hasLinkKey` and the reference relationship `protectedByApp`. Core vocabulary state: partly existing: identity-v1 declares `assignedApp`, `hasRole`, `roleGrantsAccessTo`; NEW: `protectedByApp`. The row adds a shape that requires the key node id to match `linkkey:workload-identity-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (keycloak-agent, okta-agent) and the reference sources (container-manager-mcp, microsoft-agent, portainer-agent) emit. Trigger: When a query asks for `protectedByApp` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_workload_identity.rs::workload_identity_chain_joins_both_sides` (planned).

### M-15 `cdc-table-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.19`)

**Table-to-stream link: derive `tracksTable` over the shared `table` key.** Stage: ontology and query. The engine must declare `tracksTable` (domain: CdcConnector; range: Table) as a property chain over `hasLinkKey` and the reference relationship `tracksTable`. Core vocabulary state: existing in the connector: `kafka_mcp/ontology/kafka.ttl` declares `tracksTable` with range core:Table; dataplatform-v1 declares Table. The row adds a shape that requires the key node id to match `linkkey:cdc-table-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (sql-mcp) and the reference sources (kafka-mcp) emit. Trigger: When a query asks for `tracksTable` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_cdc_table.rs::cdc_table_chain_joins_both_sides` (planned). Delivery state (2026-12-15): sql-mcp emits the normalized table key on main @ c42ec95; kafka-mcp emits no edge (the wave-2 packet never landed). The row stays pending with the kafka-mcp emitter.

### M-16 `meal-nutrition-link` (retired 2026-12-15; no engine row remains)

**Recipe-to-nutrient link: `requiresNutrient` is declared; no engine row remains.** The engine already declares `requiresNutrient` in nutrition-v1 (with the chain `bearerOf . requirementForNutrient`), and both emitters map their side (mealie-mcp @ 5d10c7c maps the recipe nutrition block; wger-agent @ 5495fcf declares its goal classes), so join J117 flipped to EXISTS with no engine wait. The planned chain derivation over `hasLinkKey` remains optional future work; no row is pending.

### M-17 robotics vocabulary (packet PK-MED-3)

**Robotics vocabulary.** Stage: ontology. The engine must declare `Robot`, `Controller` and `Mission` classes with `controlledBy`, `reportsTelemetryFor` and `performsMission` properties in a new module. `machine-v1.ttl` covers servers and holds no robot class. Trigger: When a connector declares a robot device class under the module. Outcome: The class has a core parent. Refuses: ONTOLOGY_ORPHAN. Caller chain: connector pack load → the catalog orphan check. Shape: `crates/medulla-core/ontology/robotics-v1.ttl` and shapes (planned). Depends: none. Bound test: `crates/medulla-core/tests/robotics_module.rs::robot_classes_resolve` (planned).

### M-18 land-development and community vocabulary (packet PK-MED-4)

**Land-development and community vocabulary.** Stage: ontology and source authority. The engine must declare `Parcel`, `ZoningDistrict`, `BuildingPermit`, `SaleComparable`, `SoilMapUnit`, `ElevationSurface`, `WetlandFeature`, `ProtectedSpeciesRange`, `FloodHazardZone`, `StormTrackPoint`, `CrimeIncident`, `SchoolDistrict`, `BroadbandServiceArea`, `CensusStatistic`, `EnvironmentalSite`, `RegulatedWell`, `PowerGridAsset`, `WaterDistrict` and `TrafficCount` with their authority seeds. Today `core_catalog.json` in the SDK holds no parcel, zoning, permit or well class; the data-family rows map onto generic parents (`core:Feature`, `core:Region`, `core:Document`, `core:Place`, `core:Observation`). Trigger: When a data-family connector declares its record class. Outcome: The class has a typed core parent and an authority row. Refuses: ONTOLOGY_ORPHAN. Caller chain: connector pack load → the catalog orphan check; served `Method::SourceCoverage`. Shape: `crates/medulla-core/ontology/land_development-v1.ttl` and shapes (planned). Depends: none. Bound test: `crates/medulla-core/tests/land_development_module.rs::classes_resolve_with_authority_rows` (planned).

## Routing parts not filed here


`living-city-render` splits across three owners by the ecosystem boundary matrix. `ARBORA-WORLD-R009` is the served-operation part. Two parts remain to be filed by Claude: (a) in arbora-city, a `CITY-` row for a land-plan `CitySource` mapping (the engine renders the envelope; the host reads only through arbora); (b) in medulla, a decision row that re-ranks the plan phases after each venue event (Decide point; arbora and the city hold no ranking). They are listed as `PK-CITY-1` and `PK-MED-5` and the arbora packet depends on both.

## Known catalogue discrepancies

- Resolved 2026-12-15: UC-Q9 hops 31, 32, 35 and 37 referenced `customer-commitment-link` and `incident-timeline-link` while UC-Q9's `missing` list omitted both names. Both joins flipped to EXISTS (J112, J111) on the re-evaluation and the hops now reference the join ids, so the hop states and the missing lists agree; the two rows are retired and their counts are moot.
- The gap-rows owner column keeps the provisional names (the coverage test pins them); the built names are in the table above.

## Delivery packets

Each packet is one repository. Size: S under one day of work, M one to three, L more; a packet lands on its own with its gates green. The scion-sdk packets (PK-SDK-1 to PK-SDK-3) landed: the contract registry carries rows `SCION-SOURCE-INGEST-R926.1` to `.21` with the 16 link contracts on main @ 95d0ec4, and the emitters shipped with them.

| Packet | Repository | Depends on | Size | Work |
|---|---|---|---|---|
| `PK-MED-1` | medulla | none | M | the `link-keys-v1` module: `LinkKey`, `hasLinkKey`, key shape; files on the release line by Claude |
| `PK-MED-2` | medulla | none | L | the 13 pending per-contract derived properties with chain axioms, shapes, authority seeds and fixtures: the 11 engine waits plus `tracksTable` (cdc-table-link, M-15) and `sameDevice` (robot-device-link, M-12) |
| `PK-MED-3` | medulla | none | M | robotics vocabulary (prerequisite of `robot-device-link`) |
| `PK-MED-4` | medulla | none | M | land-development and community vocabulary for the UC-Q9 data families |
| `PK-MAN-1` | repository-manager | none | S | name the eight carrier connectors (breakwater-connector, deedline-connector, fieldguide-connector, firmwright-connector, stratigraph-connector, townsquare-connector, tracewright-connector, utilityline-connector) in the workspace manifest so the 19 family joins can be grounded on entries |
| `PK-C-kafka-mcp` | kafka-mcp | none | S | link emission for `cdc-table-link` (the wave-2 packet never landed: rebase conflict) |
| `PK-C-firmwright-connector` | firmwright-connector | none | S | link emission for `robot-device-link` (the board side never landed) |
| `PK-D-arbora` | arbora | PK-MED-5 (unfiled routing part), PK-CITY-1 (unfiled routing part) | L | rows `ARBORA-WORLD-R009` |
| `PK-CAT-1` | .github | each gap's delivery | M | flip the remaining MISSING steps in `questions.md` and `universe.json` as each gap closes (the 15 wave-2 flips landed 2026-12-15) |
| `PK-MED-5` (unfiled routing part) | medulla | none | M | phase re-rank decision row for the land-plan venue |
| `PK-CITY-1` (unfiled routing part) | arbora-city | none | M | `CitySource` mapping for the land-plan venue |

The per-connector emission packets (PK-C-adguard-home-agent through PK-C-wger-agent) and the family delivery packets (PK-D-breakwater-connector through PK-D-utilityline-connector, PK-D-transit-mobility-mcp) are closed on main: every flipped join's evidence in `universe.json` names the repository, the commit, the filed row and the bound test. The remaining emitter work is `PK-C-kafka-mcp` (cdc-table-link) and `PK-C-firmwright-connector` (robot-device-link). The `code-data-link` reference side (the engine's repository index, medulla row M-5) remains optional coverage; no connector packet exists for it.

## Closure checklist per gap

A gap is closed when: the SDK contract row is delivered (`PK-SDK-*`), every emitter packet lands, the medulla rows land, and `PK-CAT-1` has flipped the steps in `questions.md` (join reference `gap:<name>` replaced by the join id, state INFERRABLE or EXISTS, grounding naming the file and function) and the join in `universe.json`. The coverage test then fails if a step is flipped without a ledger entry in state closed, so flip the ledger state in the same change. For the 19 family joins the closure is the workspace manifest naming the carrier (`PK-MAN-1`) and the `PK-CAT-1` flip; the carriers' delivery already landed on main.
