# Use-case catalogue — proposed gap rows

Every MISSING join the questions expose becomes a row proposed here. **Proposed, NOT
filed** — the owner reviews before filing. Owners and prefixes follow the ecosystem
boundary matrix: connector behavior is `CONN-<REPO>-`, shared connector contracts and
mapping standards are `SCION-`, engine facts are `MEDULLA-`, served operations are
`ARBORA-`. Rows are ranked by how many catalogue questions they unblock.

**22 proposed rows** — 19 connector rows (every data family is an
extension of an existing or queued connector first, or one of the three consolidated
new connectors; see Consolidation below), 2 shared-contract rows, 1 served-venue row.
The 15 rows retired when the wave-2 delivery landed on main are listed under
Retired rows below; the delivery states live in [gap-ledger.md](gap-ledger.md).

## Ranked rows

| Rank | Proposed row | Owner | Unblocks | What it proposes |
|---|---|---|---|---|
| 1 | `CONN-FIRMWRIGHT-R001` | firmwright-connector (queued) | 4 (UC-Q8, UC-Q22, UC-Q24, UC-Q28) | **firmware toolchain runs** — Firmwright extension: firmware build, flash and test toolchain runs, so a board or robot-controller question reaches the build state. |
| 2 | `SCION-ROBOT-DEVICE-R001` | scion-sdk | 3 (UC-Q22, UC-Q23, UC-Q24) | **robot-device link** — One contract key links a physical robot or actuator device to its controller, its sensor telemetry and its mission events, so a fleet question walks device to controller to mission in one hop. Link contracts are shared connector contracts, so the prefix follows SCION-. |
| 3 | `SCION-CDC-TABLE-R001` | scion-sdk | 2 (UC-Q2, UC-Q29) | **table-to-stream link** — A database table links the change-data-capture topics that carry its changes under one contract key. |
| 4 | `CONN-TRACEWRIGHT-R001` | tracewright-connector (queued) | 2 (UC-Q8, UC-Q28) | **PCB fabrication records** — Tracewright extension: PCB fabrication and assembly records — design rules, quote states and turnaround (tracewright is KiCad plus SPICE simulation; the fab records ride the same design graph). |
| 5 | `CONN-COMMUNITY-DATA-R004` | community-data-connector (new; name provisional) | 1 (UC-Q9) | **broadband availability** — Community-data connector: broadband availability and service area records. |
| 6 | `CONN-COMMUNITY-DATA-R001` | community-data-connector (new; name provisional) | 1 (UC-Q9) | **census and community survey** — Community-data connector: census and community survey statistics by geography. |
| 7 | `CONN-COMMUNITY-DATA-R002` | community-data-connector (new; name provisional) | 1 (UC-Q9) | **crime incidents** — Community-data connector: recorded crime incident feeds with place and time. |
| 8 | `CONN-STRATIGRAPH-R002` | stratigraph-connector (queued) | 1 (UC-Q9) | **elevation and lidar** — Stratigraph extension: elevation, terrain and lidar surfaces at parcel scale. |
| 9 | `CONN-INFRA-SITES-R004` | infra-sites-connector (new; name provisional) | 1 (UC-Q9) | **environmental sites** — Infra-and-regulated-sites connector: environmental cleanup sites and permitted facilities. |
| 10 | `CONN-BREAKWATER-R001` | breakwater-connector (queued) | 1 (UC-Q9) | **flood hazard and gauges** — Breakwater extension: flood hazard zones, live river and wetland gauges, storm-surge output and rainfall frequency, as time series and polygons (the owner's consolidation rule extends breakwater to all water hazards). |
| 11 | `CONN-INFRA-SITES-R002` | infra-sites-connector (new; name provisional) | 1 (UC-Q9) | **groundwater and water districts** — Infra-and-regulated-sites connector: groundwater levels and water district boundaries. |
| 12 | `ARBORA-LIVING-CITY-R001` | arbora | 1 (UC-Q9) | **living-city venue** — A served venue that renders a land plan as a living city and runs it forward: the phased plan becomes a simulated venue whose events re-rank the phases. Served operations are arbora's, so the prefix follows the ecosystem boundary matrix. |
| 13 | `CONN-INFRA-SITES-R003` | infra-sites-connector (new; name provisional) | 1 (UC-Q9) | **wells and pipelines** — Infra-and-regulated-sites connector: oil and gas well and pipeline records from the state regulator. |
| 14 | `CONN-LAND-RECORDS-R001` | land-records-connector (new; name provisional) | 1 (UC-Q9) | **parcel and appraisal records** — Land-records connector: county parcel boundaries, ownership and appraisal records, one record per parcel, mapped onto the core vocabulary (one connector, many county/city sources of the same shape). |
| 15 | `CONN-LAND-RECORDS-R003` | land-records-connector (new; name provisional) | 1 (UC-Q9) | **permits and sales comparables** — Land-records connector: building permits and property sales comparables. |
| 16 | `CONN-INFRA-SITES-R001` | infra-sites-connector (new; name provisional) | 1 (UC-Q9) | **power grid and interconnection** — Infra-and-regulated-sites connector: power grid assets, the interconnection queue and utility service areas. |
| 17 | `CONN-FIELDGUIDE-R001` | fieldguide-connector (queued) | 1 (UC-Q9) | **protected species ranges** — Fieldguide extension: protected species ranges and survey windows (the consolidation rule has fieldguide carry protected species ranges). |
| 18 | `CONN-COMMUNITY-DATA-R003` | community-data-connector (new; name provisional) | 1 (UC-Q9) | **school districts** — Community-data connector: school district boundaries and performance records. |
| 19 | `CONN-STRATIGRAPH-R001` | stratigraph-connector (queued) | 1 (UC-Q9) | **soils** — Stratigraph extension: soil survey maps and capability classes (the consolidation rule has stratigraph extend to the ground). |
| 20 | `CONN-BREAKWATER-R002` | breakwater-connector (queued) | 1 (UC-Q9) | **storm tracks** — Breakwater extension: hurricane and named-storm track history and inland penetration, complementing the live cyclone advisories. |
| 21 | `CONN-STRATIGRAPH-R003` | stratigraph-connector (queued) | 1 (UC-Q9) | **wetlands** — Stratigraph extension: wetland inventory and jurisdictional determinations. |
| 22 | `CONN-LAND-RECORDS-R002` | land-records-connector (new; name provisional) | 1 (UC-Q9) | **zoning and land-use maps** — Land-records connector: zoning and land-use map layers with parcel-level designations and their permitted uses. |

## Gap name to proposed row

The names the questions mark MISSING, resolved to the proposed rows above. The
coverage test re-derives this mapping from the questions' metadata blocks.

| Gap name | Proposed row | Unblocked |
|---|---|---|
| `broadband` | `CONN-COMMUNITY-DATA-R004` | UC-Q9 |
| `cdc-table-link` | `SCION-CDC-TABLE-R001` | UC-Q2, UC-Q29 |
| `census-community` | `CONN-COMMUNITY-DATA-R001` | UC-Q9 |
| `crime-incidents` | `CONN-COMMUNITY-DATA-R002` | UC-Q9 |
| `elevation-lidar` | `CONN-STRATIGRAPH-R002` | UC-Q9 |
| `environmental-sites` | `CONN-INFRA-SITES-R004` | UC-Q9 |
| `firmware-toolchain` | `CONN-FIRMWRIGHT-R001` | UC-Q8, UC-Q22, UC-Q24, UC-Q28 |
| `flood-hazard` | `CONN-BREAKWATER-R001` | UC-Q9 |
| `groundwater` | `CONN-INFRA-SITES-R002` | UC-Q9 |
| `living-city-render` | `ARBORA-LIVING-CITY-R001` | UC-Q9 |
| `oil-gas-wells` | `CONN-INFRA-SITES-R003` | UC-Q9 |
| `parcel-records` | `CONN-LAND-RECORDS-R001` | UC-Q9 |
| `pcb-fabrication` | `CONN-TRACEWRIGHT-R001` | UC-Q8, UC-Q28 |
| `permits-comparables` | `CONN-LAND-RECORDS-R003` | UC-Q9 |
| `power-grid` | `CONN-INFRA-SITES-R001` | UC-Q9 |
| `protected-species` | `CONN-FIELDGUIDE-R001` | UC-Q9 |
| `robot-device-link` | `SCION-ROBOT-DEVICE-R001` | UC-Q22, UC-Q23, UC-Q24 |
| `school-districts` | `CONN-COMMUNITY-DATA-R003` | UC-Q9 |
| `soils` | `CONN-STRATIGRAPH-R001` | UC-Q9 |
| `storm-tracks` | `CONN-BREAKWATER-R002` | UC-Q9 |
| `wetlands` | `CONN-STRATIGRAPH-R003` | UC-Q9 |
| `zoning-land-use` | `CONN-LAND-RECORDS-R002` | UC-Q9 |

## Proposed prompt rows (ORG-CATALOGUE-R009.1)

An agent a question names is a served prompt; a narrative role no served prompt
covers becomes a proposed prompt row in its owner repository, shown as planned.
Five arbora out-of-the-box agent prompts are proposed here — proposed, NOT
filed; arbora reviews before filing. Each row proposes one served prompt blueprint
in arbora's `prompts/`; until it is filed the questions show the role as planned.

| Proposed prompt | Proposed row | Owner | Roles it covers | Questions |
|---|---|---|---|---|
| `arbora/prompts/builtin-decision-rank` | `ARBORA-DECISION-RANK-PROMPT-R001` | arbora | decision-rank agent: rank the options under hard constraints and seal the outcome (human approval gate) — the decision, decide, verdict, optimiser, board, treasury, record and seal roles | UC-Q3, UC-Q5, UC-Q6, UC-Q9, UC-Q18, UC-Q20, UC-Q22, UC-Q23, UC-Q24, UC-Q25, UC-Q29 |
| `arbora/prompts/builtin-risk-exposure` | `ARBORA-RISK-EXPOSURE-PROMPT-R001` | arbora | risk-exposure agent: compute flood, storm, heat, closure and window exposure over the connected feeds | UC-Q9, UC-Q26 |
| `arbora/prompts/builtin-watch` | `ARBORA-WATCH-PROMPT-R001` | arbora | watch agent: re-rank the plan when new evidence lands | UC-Q9, UC-Q22, UC-Q26 |
| `arbora/prompts/builtin-policy` | `ARBORA-POLICY-PROMPT-R001` | arbora | policy agent: enforce the mandate constraints over a decision | UC-Q18 |
| `arbora/prompts/builtin-data-federation` | `ARBORA-DATA-FED-PROMPT-R001` | arbora | data-federation agent: keep the virtual graph over many sources live while a question is served | UC-Q9 |

## Retired rows: the 15 joins delivered on main

The 2026-12-15 re-evaluation found the wave-2 delivery on main: the shared-contract
registry (`scion_sdk/links/entries.py` at 95d0ec4), the emitters and their bound
tests are on main, so these 15 proposed rows are retired. The joins flipped
MISSING → EXISTS in `universe.json` and `questions.md` (join ids J099 and
J102, J106–J113, J115–J119); each join's evidence names the repository, the commit,
the filed row and the bound test. Eleven contracts wait on an engine property medulla core has not declared yet
(the medulla rows in the ledger); three need no engine row (aliasOf, coversService
and requiresNutrient are declared in medulla core).

- `incident-timeline-link` → join J111, contract `SCION-SOURCE-INGEST-R926.5` in scion-sdk; the engine property timelineChannel is not declared in medulla core yet (row M-1, owner medulla; files on the medulla release line, packet PK-MED-2).
- `service-slo-link` → join J115, contract `SCION-SOURCE-INGEST-R926.6` in scion-sdk; the engine property observesService is not declared in medulla core yet (row M-2, owner medulla; files on the medulla release line, packet PK-MED-2).
- `workload-inventory-link` → join J108, contract `SCION-SOURCE-INGEST-R926.7` in scion-sdk; the engine property sameHost is not declared in medulla core yet (row M-3, owner medulla; files on the medulla release line, packet PK-MED-2).
- `customer-commitment-link` → join J112, contract `SCION-SOURCE-INGEST-R926.8` in scion-sdk; no engine wait: the property is declared in medulla core.
- `code-data-link` → join J113, contract `SCION-SOURCE-INGEST-R926.9` in scion-sdk; the engine property readsData is not declared in medulla core yet (row M-5, owner medulla; files on the medulla release line, packet PK-MED-2).
- `network-edge-link` → join J109, contract `SCION-SOURCE-INGEST-R926.10` in scion-sdk; the engine property sameHostname is not declared in medulla core yet (row M-6, owner medulla; files on the medulla release line, packet PK-MED-2).
- `process-instance-link` → join J116, contract `SCION-SOURCE-INGEST-R926.11` in scion-sdk; the engine property loadsProcess is not declared in medulla core yet (row M-7, owner medulla; files on the medulla release line, packet PK-MED-2).
- `control-evidence-link` → join J110, contract `SCION-SOURCE-INGEST-R926.12` in scion-sdk; the engine property evidencesControl is not declared in medulla core yet (row M-8, owner medulla; files on the medulla release line, packet PK-MED-2).
- `identity-alias-links` → join J102, contract `SCION-SOURCE-INGEST-R926.13` in scion-sdk; no engine wait: the property is declared in medulla core.
- `secret-repo-reference` → join J106, contract `SCION-SOURCE-INGEST-R926.14` in scion-sdk; the engine property securesRepository is not declared in medulla core yet (row M-10, owner medulla; files on the medulla release line, packet PK-MED-2).
- `media-library-link` → join J118, contract `SCION-SOURCE-INGEST-R926.15` in scion-sdk; the engine property sameMediaItem is not declared in medulla core yet (row M-11, owner medulla; files on the medulla release line, packet PK-MED-2).
- `source-citation-link` → join J119, contract `SCION-SOURCE-INGEST-R926.17` in scion-sdk; the engine property citesCapture is not declared in medulla core yet (row M-13, owner medulla; files on the medulla release line, packet PK-MED-2).
- `workload-identity-link` → join J107, contract `SCION-SOURCE-INGEST-R926.18` in scion-sdk; the engine property protectedByApp is not declared in medulla core yet (row M-14, owner medulla; files on the medulla release line, packet PK-MED-2).
- `meal-nutrition-link` → join J117, contract `SCION-SOURCE-INGEST-R926.20` in scion-sdk; no engine wait: the property is declared in medulla core.
- `traffic-planning` → join J099, delivered inside the catalogued entry transit-mobility-mcp (row `CONN-TRANSIT-MOBILITY-MCP-R006`, filed d0f8193); no engine wait.

## Consolidation: every gap re-expressed first

The owner rule (fewest connectors; overlapping sources share one connector): a missing
data family is re-expressed as an extension of an existing or queued connector before
any new connector is proposed. Round 2 re-expresses every data-family gap this way:
water hazards ride breakwater, the ground rides stratigraph, protected species ranges
ride fieldguide, PCB fabrication rides tracewright, firmware toolchains ride
firmwright; the remaining public-data families group into three consolidated new
connectors (land records, community data, infrastructure and regulated sites) instead
of one connector per family. Traffic counts and planned road projects rode the existing
transit-mobility connector and are delivered on main (row
`CONN-TRANSIT-MOBILITY-MCP-R006`, filed d0f8193); its retired row is listed above.
The shared-contract rows stay with scion-sdk, the served venue with arbora. Queued
connectors have briefs but no spec rows yet: their row numbers below are provisional
and the owner's spec tool assigns them at filing.

| Gap | Kind | Owner | Proposed row |
|---|---|---|---|
| `broadband` | consolidated new connector | community-data-connector (new; name provisional) | `CONN-COMMUNITY-DATA-R004` |
| `census-community` | consolidated new connector | community-data-connector (new; name provisional) | `CONN-COMMUNITY-DATA-R001` |
| `crime-incidents` | consolidated new connector | community-data-connector (new; name provisional) | `CONN-COMMUNITY-DATA-R002` |
| `elevation-lidar` | queued extension | stratigraph-connector (queued) | `CONN-STRATIGRAPH-R002` |
| `environmental-sites` | consolidated new connector | infra-sites-connector (new; name provisional) | `CONN-INFRA-SITES-R004` |
| `firmware-toolchain` | queued extension | firmwright-connector (queued) | `CONN-FIRMWRIGHT-R001` |
| `flood-hazard` | queued extension | breakwater-connector (queued) | `CONN-BREAKWATER-R001` |
| `groundwater` | consolidated new connector | infra-sites-connector (new; name provisional) | `CONN-INFRA-SITES-R002` |
| `oil-gas-wells` | consolidated new connector | infra-sites-connector (new; name provisional) | `CONN-INFRA-SITES-R003` |
| `parcel-records` | consolidated new connector | land-records-connector (new; name provisional) | `CONN-LAND-RECORDS-R001` |
| `pcb-fabrication` | queued extension | tracewright-connector (queued) | `CONN-TRACEWRIGHT-R001` |
| `permits-comparables` | consolidated new connector | land-records-connector (new; name provisional) | `CONN-LAND-RECORDS-R003` |
| `power-grid` | consolidated new connector | infra-sites-connector (new; name provisional) | `CONN-INFRA-SITES-R001` |
| `protected-species` | queued extension | fieldguide-connector (queued) | `CONN-FIELDGUIDE-R001` |
| `school-districts` | consolidated new connector | community-data-connector (new; name provisional) | `CONN-COMMUNITY-DATA-R003` |
| `soils` | queued extension | stratigraph-connector (queued) | `CONN-STRATIGRAPH-R001` |
| `storm-tracks` | queued extension | breakwater-connector (queued) | `CONN-BREAKWATER-R002` |
| `wetlands` | queued extension | stratigraph-connector (queued) | `CONN-STRATIGRAPH-R003` |
| `zoning-land-use` | consolidated new connector | land-records-connector (new; name provisional) | `CONN-LAND-RECORDS-R002` |

The two shared-contract rows (SCION-CDC-TABLE-R001 and SCION-ROBOT-DEVICE-R001, the
robot-device link) and the served-venue row (ARBORA-LIVING-CITY-R001) keep their
round-1 owners: connector behavior is owned by connector repositories, shared
connector contracts by scion-sdk, served operations by arbora.

## The UC-Q9 public-data families, consolidated

The land-development flagship question needs these public-data families; the carriers
serve them on main, but the workspace manifest does not name the carriers yet, so the
catalogue cannot ground the joins on entries. Each family is re-expressed as an
extension of an existing or queued connector or as a row of one of the three
consolidated new connectors, described generically (no third-party names); the owner
builds them through the connector pipeline.

### `CONN-LAND-RECORDS-R001` — parcel and appraisal records

- Owner: land-records-connector (new; name provisional) (prefix `CONN-`).
- What it proposes: Land-records connector: county parcel boundaries, ownership and appraisal records, one record per parcel, mapped onto the core vocabulary (one connector, many county/city sources of the same shape).
- Unblocks: UC-Q9.

### `CONN-LAND-RECORDS-R002` — zoning and land-use maps

- Owner: land-records-connector (new; name provisional) (prefix `CONN-`).
- What it proposes: Land-records connector: zoning and land-use map layers with parcel-level designations and their permitted uses.
- Unblocks: UC-Q9.

### `CONN-BREAKWATER-R001` — flood hazard and gauges

- Owner: breakwater-connector (queued) (prefix `CONN-`).
- What it proposes: Breakwater extension: flood hazard zones, live river and wetland gauges, storm-surge output and rainfall frequency, as time series and polygons (the owner's consolidation rule extends breakwater to all water hazards).
- Unblocks: UC-Q9.

### `CONN-BREAKWATER-R002` — storm tracks

- Owner: breakwater-connector (queued) (prefix `CONN-`).
- What it proposes: Breakwater extension: hurricane and named-storm track history and inland penetration, complementing the live cyclone advisories.
- Unblocks: UC-Q9.

### `CONN-COMMUNITY-DATA-R002` — crime incidents

- Owner: community-data-connector (new; name provisional) (prefix `CONN-`).
- What it proposes: Community-data connector: recorded crime incident feeds with place and time.
- Unblocks: UC-Q9.

### `CONN-COMMUNITY-DATA-R001` — census and community survey

- Owner: community-data-connector (new; name provisional) (prefix `CONN-`).
- What it proposes: Community-data connector: census and community survey statistics by geography.
- Unblocks: UC-Q9.

### `CONN-STRATIGRAPH-R001` — soils

- Owner: stratigraph-connector (queued) (prefix `CONN-`).
- What it proposes: Stratigraph extension: soil survey maps and capability classes (the consolidation rule has stratigraph extend to the ground).
- Unblocks: UC-Q9.

### `CONN-STRATIGRAPH-R002` — elevation and lidar

- Owner: stratigraph-connector (queued) (prefix `CONN-`).
- What it proposes: Stratigraph extension: elevation, terrain and lidar surfaces at parcel scale.
- Unblocks: UC-Q9.

### `CONN-STRATIGRAPH-R003` — wetlands

- Owner: stratigraph-connector (queued) (prefix `CONN-`).
- What it proposes: Stratigraph extension: wetland inventory and jurisdictional determinations.
- Unblocks: UC-Q9.

### `CONN-FIELDGUIDE-R001` — protected species ranges

- Owner: fieldguide-connector (queued) (prefix `CONN-`).
- What it proposes: Fieldguide extension: protected species ranges and survey windows (the consolidation rule has fieldguide carry protected species ranges).
- Unblocks: UC-Q9.

### `CONN-INFRA-SITES-R004` — environmental sites

- Owner: infra-sites-connector (new; name provisional) (prefix `CONN-`).
- What it proposes: Infra-and-regulated-sites connector: environmental cleanup sites and permitted facilities.
- Unblocks: UC-Q9.

### `CONN-INFRA-SITES-R003` — wells and pipelines

- Owner: infra-sites-connector (new; name provisional) (prefix `CONN-`).
- What it proposes: Infra-and-regulated-sites connector: oil and gas well and pipeline records from the state regulator.
- Unblocks: UC-Q9.

### `CONN-INFRA-SITES-R001` — power grid and interconnection

- Owner: infra-sites-connector (new; name provisional) (prefix `CONN-`).
- What it proposes: Infra-and-regulated-sites connector: power grid assets, the interconnection queue and utility service areas.
- Unblocks: UC-Q9.

### `CONN-INFRA-SITES-R002` — groundwater and water districts

- Owner: infra-sites-connector (new; name provisional) (prefix `CONN-`).
- What it proposes: Infra-and-regulated-sites connector: groundwater levels and water district boundaries.
- Unblocks: UC-Q9.

### `CONN-COMMUNITY-DATA-R004` — broadband availability

- Owner: community-data-connector (new; name provisional) (prefix `CONN-`).
- What it proposes: Community-data connector: broadband availability and service area records.
- Unblocks: UC-Q9.

### `CONN-COMMUNITY-DATA-R003` — school districts

- Owner: community-data-connector (new; name provisional) (prefix `CONN-`).
- What it proposes: Community-data connector: school district boundaries and performance records.
- Unblocks: UC-Q9.

### `CONN-LAND-RECORDS-R003` — permits and sales comparables

- Owner: land-records-connector (new; name provisional) (prefix `CONN-`).
- What it proposes: Land-records connector: building permits and property sales comparables.
- Unblocks: UC-Q9.

## Filing note

Filing a row means running `pipelines-hook spec add-row` in the owner repository and
filling the readiness clauses (Trigger, Outcome, Refuses, Caller chain, Shape, Depends).
These rows were proposed and unfiled; the filing state of each is in the table below and
in [gap-ledger.md](gap-ledger.md), which also holds the evidence, the closure work and the
delivery packets. The coverage test checks that every MISSING join in the questions resolves
to a row in this file and to an entry in the ledger.

## Where each row was filed

Filed rows live in the owner repository's `specs/`. The provisional names above map to the built connectors (land-records is deedline, community-data is townsquare, infra-sites is utilityline). A row marked `medulla: pending Claude` also needs its engine rows, written out in the ledger.

| Filed row | Proposed row | Gap | State |
|---|---|---|---|
| none: closed on main (see evidence) | `CONN-COMMUNITY-DATA-R004` | broadband | closed |
| `SCION-SOURCE-INGEST-R926.19` (3a7edf06); medulla: pending Claude | `SCION-CDC-TABLE-R001` | cdc-table-link | partly |
| none: closed on main (see evidence) | `CONN-COMMUNITY-DATA-R001` | census-community | closed |
| none: closed on main (see evidence) | `CONN-COMMUNITY-DATA-R002` | crime-incidents | closed |
| none: closed on main (see evidence) | `CONN-STRATIGRAPH-R002` | elevation-lidar | closed |
| none: closed on main (see evidence) | `CONN-INFRA-SITES-R004` | environmental-sites | closed |
| none: closed on main (see evidence) | `CONN-FIRMWRIGHT-R001` | firmware-toolchain | closed |
| none: closed on main (see evidence) | `CONN-BREAKWATER-R001` | flood-hazard | closed |
| none: closed on main (see evidence) | `CONN-INFRA-SITES-R002` | groundwater | closed |
| `ARBORA-WORLD-R009` (1a8dd185, not pushed) | `ARBORA-LIVING-CITY-R001` | living-city-render | open |
| none: closed on main (see evidence) | `CONN-INFRA-SITES-R003` | oil-gas-wells | closed |
| none: closed on main (see evidence) | `CONN-LAND-RECORDS-R001` | parcel-records | closed |
| none: closed on main (see evidence) | `CONN-TRACEWRIGHT-R001` | pcb-fabrication | closed |
| none: closed on main (see evidence) | `CONN-LAND-RECORDS-R003` | permits-comparables | closed |
| none: closed on main (see evidence) | `CONN-INFRA-SITES-R001` | power-grid | closed |
| none: closed on main (see evidence) | `CONN-FIELDGUIDE-R001` | protected-species | closed |
| `SCION-SOURCE-INGEST-R926.16` (3a7edf06); medulla: pending Claude | `SCION-ROBOT-DEVICE-R001` | robot-device-link | partly |
| none: closed on main (see evidence) | `CONN-COMMUNITY-DATA-R003` | school-districts | closed |
| none: closed on main (see evidence) | `CONN-STRATIGRAPH-R001` | soils | closed |
| none: closed on main (see evidence) | `CONN-BREAKWATER-R002` | storm-tracks | closed |
| none: closed on main (see evidence) | `CONN-STRATIGRAPH-R003` | wetlands | closed |
| none: closed on main (see evidence) | `CONN-LAND-RECORDS-R002` | zoning-land-use | closed |
