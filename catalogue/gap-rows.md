# Use-case catalogue — proposed gap rows

Every MISSING join the questions expose becomes a row proposed here. **Proposed, NOT
filed** — the owner reviews before filing. Owners and prefixes follow the ecosystem
boundary matrix: connector behavior is `CONN-<REPO>-`, shared connector contracts and
mapping standards are `SCION-`, engine facts are `MEDULLA-`, served operations are
`ARBORA-`. Rows are ranked by how many catalogue questions they unblock.

**37 proposed rows** — 20 connector rows (every data family is an
extension of an existing or queued connector first, or one of the three consolidated
new connectors; see Consolidation below), 16 shared-contract rows, 1 served-venue row.

## Ranked rows

| Rank | Proposed row | Owner | Unblocks | What it proposes |
|---|---|---|---|---|
| 1 | `SCION-INCIDENT-TIMELINE-R001` | scion-sdk | 12 (UC-Q1, UC-Q2, UC-Q5, UC-Q7, UC-Q11, UC-Q17, UC-Q19, UC-Q20, UC-Q21, UC-Q23, UC-Q29, UC-Q30) | **incident-to-timeline link** — An incident or change record links the notification channels and the outreach surfaces that carry its timeline under one contract key. |
| 2 | `SCION-SERVICE-SLO-R001` | scion-sdk | 10 (UC-Q1, UC-Q2, UC-Q3, UC-Q10, UC-Q14, UC-Q18, UC-Q19, UC-Q20, UC-Q23, UC-Q29) | **service-to-SLO link** — A service declares its monitors, SLO targets and dashboards under one contract key, so an impact question walks service to monitor to dashboard. |
| 3 | `SCION-WORKLOAD-INVENTORY-R001` | scion-sdk | 9 (UC-Q1, UC-Q5, UC-Q7, UC-Q10, UC-Q14, UC-Q17, UC-Q21, UC-Q23, UC-Q29) | **workload inventory link** — Two workload inventories (orchestration cluster, container platform, home devices, systems packages) declare the same running thing under one contract key. |
| 4 | `SCION-CUSTOMER-COMMITMENT-R001` | scion-sdk | 8 (UC-Q2, UC-Q3, UC-Q4, UC-Q15, UC-Q18, UC-Q20, UC-Q25, UC-Q28) | **commitment-to-service link** — A contract, SLA or opportunity links the services and changes that can breach it under one contract key. |
| 5 | `SCION-CODE-DATA-R001` | scion-sdk | 6 (UC-Q2, UC-Q4, UC-Q6, UC-Q10, UC-Q19, UC-Q29) | **code-to-data link** — An indexed code entity links the database tables, topics and document collections it reads and writes under one contract key, extending the repository bridge to data. |
| 6 | `SCION-NETWORK-EDGE-R001` | scion-sdk | 6 (UC-Q1, UC-Q10, UC-Q14, UC-Q23, UC-Q29, UC-Q30) | **network edge link** — DNS zones and records, reverse-proxy routes, tunnels and edge operations declare the services and hostnames they expose under one contract key. |
| 7 | `SCION-PROCESS-INSTANCE-R001` | scion-sdk | 6 (UC-Q3, UC-Q4, UC-Q7, UC-Q15, UC-Q17, UC-Q20) | **process-to-instance link** — A process model links its running instances, the calendar load behind them and the application fact sheets they depend on under one contract key. |
| 8 | `SCION-CONTROL-EVIDENCE-R001` | scion-sdk | 5 (UC-Q1, UC-Q4, UC-Q15, UC-Q21, UC-Q30) | **control-to-evidence link** — A control, assessment or compliance issue links the assets, identities and incidents its evidence covers under one contract key. |
| 9 | `CONN-FIRMWRIGHT-R001` | firmwright-connector (queued) | 4 (UC-Q8, UC-Q22, UC-Q24, UC-Q28) | **firmware toolchain runs** — Firmwright extension: firmware build, flash and test toolchain runs, so a board or robot-controller question reaches the build state. |
| 10 | `SCION-IDENTITY-LINKS-R001` | scion-sdk | 4 (UC-Q1, UC-Q7, UC-Q16, UC-Q21) | **identity alias emission** — Connectors emit identity alias links (the aliasOf property) for the same person across their surfaces; a tenant that imports the identity-links module gets owl:sameAs merging by OWL reasoning. No connector emits alias links on main today. |
| 11 | `SCION-SECRET-REPO-REFERENCE-R001` | scion-sdk | 4 (UC-Q1, UC-Q2, UC-Q20, UC-Q30) | **secret-to-repository reference** — One contract key links a code repository to the secret-store entry that holds its deploy credentials and to the scan findings raised on it, so a leak query walks repository to secret to scan in one graph. |
| 12 | `SCION-MEDIA-LIBRARY-R001` | scion-sdk | 3 (UC-Q7, UC-Q13, UC-Q27) | **media-item link** — Acquisition automation, transfer tools and serving libraries declare the same media item under one contract key. |
| 13 | `SCION-ROBOT-DEVICE-R001` | scion-sdk | 3 (UC-Q22, UC-Q23, UC-Q24) | **robot-device link** — One contract key links a physical robot or actuator device to its controller, its sensor telemetry and its mission events, so a fleet question walks device to controller to mission in one hop. Link contracts are shared connector contracts, so the prefix follows SCION-. |
| 14 | `SCION-SOURCE-CITATION-R001` | scion-sdk | 3 (UC-Q6, UC-Q16, UC-Q27) | **citation-to-capture link** — A source citation links the archived capture, the search result or the transcript it rests on under one contract key. |
| 15 | `SCION-WORKLOAD-IDENTITY-R001` | scion-sdk | 3 (UC-Q1, UC-Q4, UC-Q21) | **identity-to-workload link** — One contract key links an identity-provider application to the workloads, hosts and devices it protects, so an access question walks identity to workload in one hop. |
| 16 | `SCION-CDC-TABLE-R001` | scion-sdk | 2 (UC-Q2, UC-Q29) | **table-to-stream link** — A database table links the change-data-capture topics that carry its changes under one contract key. |
| 17 | `SCION-MEAL-NUTRITION-R001` | scion-sdk | 2 (UC-Q7, UC-Q17) | **recipe-to-nutrient link** — A recipe meal plan links the nutrient requirements it satisfies through the nutrition vocabulary's property chain; the recipe connector declares no core mapping today. |
| 18 | `CONN-TRACEWRIGHT-R001` | tracewright-connector (queued) | 2 (UC-Q8, UC-Q28) | **PCB fabrication records** — Tracewright extension: PCB fabrication and assembly records — design rules, quote states and turnaround (tracewright is KiCad plus SPICE simulation; the fab records ride the same design graph). |
| 19 | `CONN-TRANSIT-MOBILITY-MCP-R006` | transit-mobility-mcp (existing repo; R001-R005 filed) | 2 (UC-Q9, UC-Q26) | **traffic counts and planned roads** — Transit-mobility extension: traffic counts and planned road projects (the consolidation rule has the existing transit-mobility connector carry them); the next row after the filed R001-R005. |
| 20 | `CONN-COMMUNITY-DATA-R004` | community-data-connector (new; name provisional) | 1 (UC-Q9) | **broadband availability** — Community-data connector: broadband availability and service area records. |
| 21 | `CONN-COMMUNITY-DATA-R001` | community-data-connector (new; name provisional) | 1 (UC-Q9) | **census and community survey** — Community-data connector: census and community survey statistics by geography. |
| 22 | `CONN-COMMUNITY-DATA-R002` | community-data-connector (new; name provisional) | 1 (UC-Q9) | **crime incidents** — Community-data connector: recorded crime incident feeds with place and time. |
| 23 | `CONN-STRATIGRAPH-R002` | stratigraph-connector (queued) | 1 (UC-Q9) | **elevation and lidar** — Stratigraph extension: elevation, terrain and lidar surfaces at parcel scale. |
| 24 | `CONN-INFRA-SITES-R004` | infra-sites-connector (new; name provisional) | 1 (UC-Q9) | **environmental sites** — Infra-and-regulated-sites connector: environmental cleanup sites and permitted facilities. |
| 25 | `CONN-BREAKWATER-R001` | breakwater-connector (queued) | 1 (UC-Q9) | **flood hazard and gauges** — Breakwater extension: flood hazard zones, live river and wetland gauges, storm-surge output and rainfall frequency, as time series and polygons (the owner's consolidation rule extends breakwater to all water hazards). |
| 26 | `CONN-INFRA-SITES-R002` | infra-sites-connector (new; name provisional) | 1 (UC-Q9) | **groundwater and water districts** — Infra-and-regulated-sites connector: groundwater levels and water district boundaries. |
| 27 | `ARBORA-LIVING-CITY-R001` | arbora | 1 (UC-Q9) | **living-city venue** — A served venue that renders a land plan as a living city and runs it forward: the phased plan becomes a simulated venue whose events re-rank the phases. Served operations are arbora's, so the prefix follows the ecosystem boundary matrix. |
| 28 | `CONN-INFRA-SITES-R003` | infra-sites-connector (new; name provisional) | 1 (UC-Q9) | **wells and pipelines** — Infra-and-regulated-sites connector: oil and gas well and pipeline records from the state regulator. |
| 29 | `CONN-LAND-RECORDS-R001` | land-records-connector (new; name provisional) | 1 (UC-Q9) | **parcel and appraisal records** — Land-records connector: county parcel boundaries, ownership and appraisal records, one record per parcel, mapped onto the core vocabulary (one connector, many county/city sources of the same shape). |
| 30 | `CONN-LAND-RECORDS-R003` | land-records-connector (new; name provisional) | 1 (UC-Q9) | **permits and sales comparables** — Land-records connector: building permits and property sales comparables. |
| 31 | `CONN-INFRA-SITES-R001` | infra-sites-connector (new; name provisional) | 1 (UC-Q9) | **power grid and interconnection** — Infra-and-regulated-sites connector: power grid assets, the interconnection queue and utility service areas. |
| 32 | `CONN-FIELDGUIDE-R001` | fieldguide-connector (queued) | 1 (UC-Q9) | **protected species ranges** — Fieldguide extension: protected species ranges and survey windows (the consolidation rule has fieldguide carry protected species ranges). |
| 33 | `CONN-COMMUNITY-DATA-R003` | community-data-connector (new; name provisional) | 1 (UC-Q9) | **school districts** — Community-data connector: school district boundaries and performance records. |
| 34 | `CONN-STRATIGRAPH-R001` | stratigraph-connector (queued) | 1 (UC-Q9) | **soils** — Stratigraph extension: soil survey maps and capability classes (the consolidation rule has stratigraph extend to the ground). |
| 35 | `CONN-BREAKWATER-R002` | breakwater-connector (queued) | 1 (UC-Q9) | **storm tracks** — Breakwater extension: hurricane and named-storm track history and inland penetration, complementing the live cyclone advisories. |
| 36 | `CONN-STRATIGRAPH-R003` | stratigraph-connector (queued) | 1 (UC-Q9) | **wetlands** — Stratigraph extension: wetland inventory and jurisdictional determinations. |
| 37 | `CONN-LAND-RECORDS-R002` | land-records-connector (new; name provisional) | 1 (UC-Q9) | **zoning and land-use maps** — Land-records connector: zoning and land-use map layers with parcel-level designations and their permitted uses. |

## Gap name to proposed row

The names the questions mark MISSING, resolved to the proposed rows above. The
coverage test re-derives this mapping from the questions' metadata blocks.

| Gap name | Proposed row | Unblocked |
|---|---|---|
| `broadband` | `CONN-COMMUNITY-DATA-R004` | UC-Q9 |
| `cdc-table-link` | `SCION-CDC-TABLE-R001` | UC-Q2, UC-Q29 |
| `census-community` | `CONN-COMMUNITY-DATA-R001` | UC-Q9 |
| `code-data-link` | `SCION-CODE-DATA-R001` | UC-Q2, UC-Q4, UC-Q6, UC-Q10, UC-Q19, UC-Q29 |
| `control-evidence-link` | `SCION-CONTROL-EVIDENCE-R001` | UC-Q1, UC-Q4, UC-Q15, UC-Q21, UC-Q30 |
| `crime-incidents` | `CONN-COMMUNITY-DATA-R002` | UC-Q9 |
| `customer-commitment-link` | `SCION-CUSTOMER-COMMITMENT-R001` | UC-Q2, UC-Q3, UC-Q4, UC-Q15, UC-Q18, UC-Q20, UC-Q25, UC-Q28 |
| `elevation-lidar` | `CONN-STRATIGRAPH-R002` | UC-Q9 |
| `environmental-sites` | `CONN-INFRA-SITES-R004` | UC-Q9 |
| `firmware-toolchain` | `CONN-FIRMWRIGHT-R001` | UC-Q8, UC-Q22, UC-Q24, UC-Q28 |
| `flood-hazard` | `CONN-BREAKWATER-R001` | UC-Q9 |
| `groundwater` | `CONN-INFRA-SITES-R002` | UC-Q9 |
| `identity-alias-links` | `SCION-IDENTITY-LINKS-R001` | UC-Q1, UC-Q7, UC-Q16, UC-Q21 |
| `incident-timeline-link` | `SCION-INCIDENT-TIMELINE-R001` | UC-Q1, UC-Q2, UC-Q5, UC-Q7, UC-Q11, UC-Q17, UC-Q19, UC-Q20, UC-Q21, UC-Q23, UC-Q29, UC-Q30 |
| `living-city-render` | `ARBORA-LIVING-CITY-R001` | UC-Q9 |
| `meal-nutrition-link` | `SCION-MEAL-NUTRITION-R001` | UC-Q7, UC-Q17 |
| `media-library-link` | `SCION-MEDIA-LIBRARY-R001` | UC-Q7, UC-Q13, UC-Q27 |
| `network-edge-link` | `SCION-NETWORK-EDGE-R001` | UC-Q1, UC-Q10, UC-Q14, UC-Q23, UC-Q29, UC-Q30 |
| `oil-gas-wells` | `CONN-INFRA-SITES-R003` | UC-Q9 |
| `parcel-records` | `CONN-LAND-RECORDS-R001` | UC-Q9 |
| `pcb-fabrication` | `CONN-TRACEWRIGHT-R001` | UC-Q8, UC-Q28 |
| `permits-comparables` | `CONN-LAND-RECORDS-R003` | UC-Q9 |
| `power-grid` | `CONN-INFRA-SITES-R001` | UC-Q9 |
| `process-instance-link` | `SCION-PROCESS-INSTANCE-R001` | UC-Q3, UC-Q4, UC-Q7, UC-Q15, UC-Q17, UC-Q20 |
| `protected-species` | `CONN-FIELDGUIDE-R001` | UC-Q9 |
| `robot-device-link` | `SCION-ROBOT-DEVICE-R001` | UC-Q22, UC-Q23, UC-Q24 |
| `school-districts` | `CONN-COMMUNITY-DATA-R003` | UC-Q9 |
| `secret-repo-reference` | `SCION-SECRET-REPO-REFERENCE-R001` | UC-Q1, UC-Q2, UC-Q20, UC-Q30 |
| `service-slo-link` | `SCION-SERVICE-SLO-R001` | UC-Q1, UC-Q2, UC-Q3, UC-Q10, UC-Q14, UC-Q18, UC-Q19, UC-Q20, UC-Q23, UC-Q29 |
| `soils` | `CONN-STRATIGRAPH-R001` | UC-Q9 |
| `source-citation-link` | `SCION-SOURCE-CITATION-R001` | UC-Q6, UC-Q16, UC-Q27 |
| `storm-tracks` | `CONN-BREAKWATER-R002` | UC-Q9 |
| `traffic-planning` | `CONN-TRANSIT-MOBILITY-MCP-R006` | UC-Q9, UC-Q26 |
| `wetlands` | `CONN-STRATIGRAPH-R003` | UC-Q9 |
| `workload-identity-link` | `SCION-WORKLOAD-IDENTITY-R001` | UC-Q1, UC-Q4, UC-Q21 |
| `workload-inventory-link` | `SCION-WORKLOAD-INVENTORY-R001` | UC-Q1, UC-Q5, UC-Q7, UC-Q10, UC-Q14, UC-Q17, UC-Q21, UC-Q23, UC-Q29 |
| `zoning-land-use` | `CONN-LAND-RECORDS-R002` | UC-Q9 |

## Consolidation: every gap re-expressed first

The owner rule (fewest connectors; overlapping sources share one connector): a missing
data family is re-expressed as an extension of an existing or queued connector before
any new connector is proposed. Round 2 re-expresses every data-family gap this way:
water hazards ride breakwater, the ground rides stratigraph, protected species ranges
ride fieldguide, traffic counts and planned road projects ride the existing
transit-mobility connector, PCB fabrication rides tracewright, firmware toolchains
ride firmwright; the remaining public-data families group into three consolidated new
connectors (land records, community data, infrastructure and regulated sites) instead
of one connector per family. The shared-contract rows stay with scion-sdk, the served
venue with arbora. Queued connectors have briefs but no spec rows yet: their row
numbers below are provisional and the owner's spec tool assigns them at filing.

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
| `traffic-planning` | existing-repo extension | transit-mobility-mcp (existing repo; R001-R005 filed) | `CONN-TRANSIT-MOBILITY-MCP-R006` |
| `wetlands` | queued extension | stratigraph-connector (queued) | `CONN-STRATIGRAPH-R003` |
| `zoning-land-use` | consolidated new connector | land-records-connector (new; name provisional) | `CONN-LAND-RECORDS-R002` |

The 15 shared-contract rows (SCION-), the served-venue row (ARBORA-LIVING-CITY-R001)
and the one new shared-contract row (SCION-ROBOT-DEVICE-R001, the robot-device link)
keep their round-1 owners: connector behavior is owned by connector repositories,
shared connector contracts by scion-sdk, served operations by arbora.

## The UC-Q9 public-data families, consolidated

The land-development flagship question needs these public-data families; none is on
main today. Each family is re-expressed as an extension of an existing or queued
connector or as a row of one of the three consolidated new connectors, described
generically (no third-party names); the owner builds them through the connector
pipeline.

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

### `CONN-TRANSIT-MOBILITY-MCP-R006` — traffic counts and planned roads

- Owner: transit-mobility-mcp (existing repo; R001-R005 filed) (prefix `CONN-`).
- What it proposes: Transit-mobility extension: traffic counts and planned road projects (the consolidation rule has the existing transit-mobility connector carry them); the next row after the filed R001-R005.
- Unblocks: UC-Q9, UC-Q26.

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
| `SCION-SOURCE-INGEST-R926.5` (3a7edf06); medulla: pending Claude | `SCION-INCIDENT-TIMELINE-R001` | incident-timeline-link | open |
| `SCION-SOURCE-INGEST-R926.6` (3a7edf06); medulla: pending Claude | `SCION-SERVICE-SLO-R001` | service-slo-link | open |
| `SCION-SOURCE-INGEST-R926.7` (3a7edf06); medulla: pending Claude | `SCION-WORKLOAD-INVENTORY-R001` | workload-inventory-link | open |
| `SCION-SOURCE-INGEST-R926.8` (3a7edf06); medulla: pending Claude | `SCION-CUSTOMER-COMMITMENT-R001` | customer-commitment-link | open |
| `SCION-SOURCE-INGEST-R926.9` (3a7edf06); medulla: pending Claude | `SCION-CODE-DATA-R001` | code-data-link | open |
| `SCION-SOURCE-INGEST-R926.10` (3a7edf06); medulla: pending Claude | `SCION-NETWORK-EDGE-R001` | network-edge-link | open |
| `SCION-SOURCE-INGEST-R926.11` (3a7edf06); medulla: pending Claude | `SCION-PROCESS-INSTANCE-R001` | process-instance-link | open |
| `SCION-SOURCE-INGEST-R926.12` (3a7edf06); medulla: pending Claude | `SCION-CONTROL-EVIDENCE-R001` | control-evidence-link | open |
| `CONN-FIRMWRIGHT-CONNECTOR-R004` (8060ad8) | `CONN-FIRMWRIGHT-R001` | firmware-toolchain | partly |
| `SCION-SOURCE-INGEST-R926.13` (3a7edf06); medulla: pending Claude | `SCION-IDENTITY-LINKS-R001` | identity-alias-links | open |
| `SCION-SOURCE-INGEST-R926.14` (3a7edf06); medulla: pending Claude | `SCION-SECRET-REPO-REFERENCE-R001` | secret-repo-reference | open |
| `SCION-SOURCE-INGEST-R926.15` (3a7edf06); medulla: pending Claude | `SCION-MEDIA-LIBRARY-R001` | media-library-link | partly |
| `SCION-SOURCE-INGEST-R926.16` (3a7edf06); medulla: pending Claude | `SCION-ROBOT-DEVICE-R001` | robot-device-link | open |
| `SCION-SOURCE-INGEST-R926.17` (3a7edf06); medulla: pending Claude | `SCION-SOURCE-CITATION-R001` | source-citation-link | open |
| `SCION-SOURCE-INGEST-R926.18` (3a7edf06); medulla: pending Claude | `SCION-WORKLOAD-IDENTITY-R001` | workload-identity-link | open |
| `SCION-SOURCE-INGEST-R926.19` (3a7edf06); medulla: pending Claude | `SCION-CDC-TABLE-R001` | cdc-table-link | partly |
| `SCION-SOURCE-INGEST-R926.20` (3a7edf06); medulla: pending Claude | `SCION-MEAL-NUTRITION-R001` | meal-nutrition-link | partly |
| `CONN-TRACEWRIGHT-CONNECTOR-R004` (7ad680a) | `CONN-TRACEWRIGHT-R001` | pcb-fabrication | open |
| `CONN-TRANSIT-MOBILITY-MCP-R006` (d0f8193) | `CONN-TRANSIT-MOBILITY-MCP-R006` | traffic-planning | open |
| `CONN-TOWNSQUARE-CONNECTOR-R006` (625ebad) | `CONN-COMMUNITY-DATA-R004` | broadband | open |
| none: closed on main (see evidence) | `CONN-COMMUNITY-DATA-R001` | census-community | closed |
| `CONN-TOWNSQUARE-CONNECTOR-R004` (625ebad) | `CONN-COMMUNITY-DATA-R002` | crime-incidents | open |
| `CONN-STRATIGRAPH-CONNECTOR-R005` (93273bd) | `CONN-STRATIGRAPH-R002` | elevation-lidar | open |
| `CONN-UTILITYLINE-CONNECTOR-R007` (accaeba) | `CONN-INFRA-SITES-R004` | environmental-sites | open |
| `CONN-BREAKWATER-CONNECTOR-R004` (44351c7) | `CONN-BREAKWATER-R001` | flood-hazard | partly |
| `CONN-UTILITYLINE-CONNECTOR-R005` (accaeba) | `CONN-INFRA-SITES-R002` | groundwater | partly |
| `ARBORA-WORLD-R009` (1a8dd185, not pushed) | `ARBORA-LIVING-CITY-R001` | living-city-render | open |
| `CONN-UTILITYLINE-CONNECTOR-R006` (accaeba) | `CONN-INFRA-SITES-R003` | oil-gas-wells | open |
| `CONN-DEEDLINE-CONNECTOR-R004` (7b29c6b) | `CONN-LAND-RECORDS-R001` | parcel-records | partly |
| `CONN-DEEDLINE-CONNECTOR-R006` (7b29c6b) | `CONN-LAND-RECORDS-R003` | permits-comparables | partly |
| `CONN-UTILITYLINE-CONNECTOR-R004` (accaeba) | `CONN-INFRA-SITES-R001` | power-grid | partly |
| `CONN-FIELDGUIDE-CONNECTOR-R004` (5256733) | `CONN-FIELDGUIDE-R001` | protected-species | open |
| `CONN-TOWNSQUARE-CONNECTOR-R005` (625ebad) | `CONN-COMMUNITY-DATA-R003` | school-districts | open |
| `CONN-STRATIGRAPH-CONNECTOR-R004` (93273bd) | `CONN-STRATIGRAPH-R001` | soils | open |
| `CONN-BREAKWATER-CONNECTOR-R005` (44351c7) | `CONN-BREAKWATER-R002` | storm-tracks | open |
| `CONN-STRATIGRAPH-CONNECTOR-R006` (93273bd) | `CONN-STRATIGRAPH-R003` | wetlands | open |
| `CONN-DEEDLINE-CONNECTOR-R005` (7b29c6b) | `CONN-LAND-RECORDS-R002` | zoning-land-use | partly |
