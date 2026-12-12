# Use-case catalogue — proposed gap rows

Every MISSING join the questions expose becomes a row proposed here. **Proposed, NOT
filed** — the owner reviews before filing. Owners and prefixes follow the ecosystem
boundary matrix: connector behavior is `CONN-<REPO>-`, shared connector contracts and
mapping standards are `SCION-`, engine facts are `MEDULLA-`, served operations are
`ARBORA-`. Rows are ranked by how many catalogue questions they unblock.

**36 proposed rows** — 20 proposed connectors, 15 shared-contract rows, 1 served-venue row.

## Ranked rows

| Rank | Proposed row | Owner | Unblocks | What it proposes |
|---|---|---|---|---|
| 1 | `SCION-INCIDENT-TIMELINE-R001` | scion-sdk | 8 (UC-Q1, UC-Q2, UC-Q5, UC-Q7, UC-Q11, UC-Q17, UC-Q19, UC-Q20) | **incident-to-timeline link** — An incident or change record links the notification channels and the outreach surfaces that carry its timeline under one contract key. |
| 2 | `SCION-SERVICE-SLO-R001` | scion-sdk | 8 (UC-Q1, UC-Q2, UC-Q3, UC-Q10, UC-Q14, UC-Q18, UC-Q19, UC-Q20) | **service-to-SLO link** — A service declares its monitors, SLO targets and dashboards under one contract key, so an impact question walks service to monitor to dashboard. |
| 3 | `SCION-CUSTOMER-COMMITMENT-R001` | scion-sdk | 6 (UC-Q2, UC-Q3, UC-Q4, UC-Q15, UC-Q18, UC-Q20) | **commitment-to-service link** — A contract, SLA or opportunity links the services and changes that can breach it under one contract key. |
| 4 | `SCION-PROCESS-INSTANCE-R001` | scion-sdk | 6 (UC-Q3, UC-Q4, UC-Q7, UC-Q15, UC-Q17, UC-Q20) | **process-to-instance link** — A process model links its running instances, the calendar load behind them and the application fact sheets they depend on under one contract key. |
| 5 | `SCION-WORKLOAD-INVENTORY-R001` | scion-sdk | 6 (UC-Q1, UC-Q5, UC-Q7, UC-Q10, UC-Q14, UC-Q17) | **workload inventory link** — Two workload inventories (orchestration cluster, container platform, home devices, systems packages) declare the same running thing under one contract key. |
| 6 | `SCION-CODE-DATA-R001` | scion-sdk | 5 (UC-Q2, UC-Q4, UC-Q6, UC-Q10, UC-Q19) | **code-to-data link** — An indexed code entity links the database tables, topics and document collections it reads and writes under one contract key, extending the repository bridge to data. |
| 7 | `SCION-CONTROL-EVIDENCE-R001` | scion-sdk | 3 (UC-Q1, UC-Q4, UC-Q15) | **control-to-evidence link** — A control, assessment or compliance issue links the assets, identities and incidents its evidence covers under one contract key. |
| 8 | `SCION-IDENTITY-LINKS-R001` | scion-sdk | 3 (UC-Q1, UC-Q7, UC-Q16) | **identity alias emission** — Connectors emit identity alias links (the aliasOf property) for the same person across their surfaces; a tenant that imports the identity-links module gets owl:sameAs merging by OWL reasoning. No connector emits alias links on main today. |
| 9 | `SCION-NETWORK-EDGE-R001` | scion-sdk | 3 (UC-Q1, UC-Q10, UC-Q14) | **network edge link** — DNS zones and records, reverse-proxy routes, tunnels and edge operations declare the services and hostnames they expose under one contract key. |
| 10 | `SCION-SECRET-REPO-REFERENCE-R001` | scion-sdk | 3 (UC-Q1, UC-Q2, UC-Q20) | **secret-to-repository reference** — One contract key links a code repository to the secret-store entry that holds its deploy credentials and to the scan findings raised on it, so a leak query walks repository to secret to scan in one graph. |
| 11 | `SCION-MEAL-NUTRITION-R001` | scion-sdk | 2 (UC-Q7, UC-Q17) | **recipe-to-nutrient link** — A recipe meal plan links the nutrient requirements it satisfies through the nutrition vocabulary's property chain; the recipe connector declares no core mapping today. |
| 12 | `SCION-MEDIA-LIBRARY-R001` | scion-sdk | 2 (UC-Q7, UC-Q13) | **media-item link** — Acquisition automation, transfer tools and serving libraries declare the same media item under one contract key. |
| 13 | `SCION-SOURCE-CITATION-R001` | scion-sdk | 2 (UC-Q6, UC-Q16) | **citation-to-capture link** — A source citation links the archived capture, the search result or the transcript it rests on under one contract key. |
| 14 | `SCION-WORKLOAD-IDENTITY-R001` | scion-sdk | 2 (UC-Q1, UC-Q4) | **identity-to-workload link** — One contract key links an identity-provider application to the workloads, hosts and devices it protects, so an access question walks identity to workload in one hop. |
| 15 | `CONN-BROADBAND-R001` | broadband-mcp (proposed) | 1 (UC-Q9) | **broadband availability** — A public-data connector for broadband availability and service area records. |
| 16 | `SCION-CDC-TABLE-R001` | scion-sdk | 1 (UC-Q2) | **table-to-stream link** — A database table links the change-data-capture topics that carry its changes under one contract key. |
| 17 | `CONN-CENSUS-COMMUNITY-R001` | census-community-mcp (proposed) | 1 (UC-Q9) | **census and community survey** — A public-data connector for census and community survey statistics by geography. |
| 18 | `CONN-CRIME-INCIDENTS-R001` | crime-incidents-mcp (proposed) | 1 (UC-Q9) | **crime incidents** — A public-data connector for recorded crime incident feeds with place and time. |
| 19 | `CONN-ELEVATION-LIDAR-R001` | elevation-lidar-mcp (proposed) | 1 (UC-Q9) | **elevation and lidar** — A public-data connector for elevation, terrain and lidar surfaces at parcel scale. |
| 20 | `CONN-ENVIRONMENTAL-SITES-R001` | environmental-sites-mcp (proposed) | 1 (UC-Q9) | **environmental sites** — A public-data connector for environmental cleanup sites and permitted facilities. |
| 21 | `CONN-FIRMWARE-TOOLCHAIN-R001` | firmware-toolchain-mcp (proposed) | 1 (UC-Q8) | **firmware toolchain runs** — A connector for firmware build, flash and test toolchain runs, so a board question reaches the build state. |
| 22 | `CONN-FLOOD-HAZARD-R001` | flood-hazard-mcp (proposed) | 1 (UC-Q9) | **flood hazard and gauges** — A public-data connector for flood hazard zones, live river and wetland gauges, storm-surge output and rainfall frequency, as time series and polygons. |
| 23 | `CONN-GROUNDWATER-R001` | groundwater-mcp (proposed) | 1 (UC-Q9) | **groundwater and water districts** — A public-data connector for groundwater levels and water district boundaries. |
| 24 | `ARBORA-LIVING-CITY-R001` | arbora | 1 (UC-Q9) | **living-city venue** — A served venue that renders a land plan as a living city and runs it forward: the phased plan becomes a simulated venue whose events re-rank the phases. Served operations are arbora's, so the prefix follows the ecosystem boundary matrix. |
| 25 | `CONN-OIL-GAS-WELLS-R001` | oil-gas-wells-mcp (proposed) | 1 (UC-Q9) | **wells and pipelines** — A public-data connector for oil and gas well and pipeline records from the state regulator. |
| 26 | `CONN-PARCEL-RECORDS-R001` | parcel-records-mcp (proposed) | 1 (UC-Q9) | **parcel and appraisal records** — A public-data connector for county parcel boundaries, ownership and appraisal records, one record per parcel, mapped onto the core vocabulary. |
| 27 | `CONN-PCB-FABRICATION-R001` | pcb-fabrication-mcp (proposed) | 1 (UC-Q8) | **PCB fabrication records** — A connector for PCB fabrication and assembly records: design rules, quote states and turnaround, so a design question reaches the fab without leaving the graph. |
| 28 | `CONN-PERMITS-COMPARABLES-R001` | permits-comparables-mcp (proposed) | 1 (UC-Q9) | **permits and sales comparables** — A public-data connector for building permits and property sales comparables. |
| 29 | `CONN-POWER-GRID-R001` | power-grid-mcp (proposed) | 1 (UC-Q9) | **power grid and interconnection** — A public-data connector for power grid assets, the interconnection queue and utility service areas. |
| 30 | `CONN-PROTECTED-SPECIES-R001` | protected-species-mcp (proposed) | 1 (UC-Q9) | **protected species ranges** — A public-data connector for protected species ranges and survey windows. |
| 31 | `CONN-SCHOOL-DISTRICTS-R001` | school-districts-mcp (proposed) | 1 (UC-Q9) | **school districts** — A public-data connector for school district boundaries and performance records. |
| 32 | `CONN-SOILS-R001` | soils-mcp (proposed) | 1 (UC-Q9) | **soils** — A public-data connector for soil survey maps and capability classes. |
| 33 | `CONN-STORM-TRACKS-R001` | storm-tracks-mcp (proposed) | 1 (UC-Q9) | **storm tracks** — A public-data connector for hurricane and named-storm track history and inland penetration, complementing the live cyclone advisories. |
| 34 | `CONN-TRAFFIC-PLANNING-R001` | traffic-planning-mcp (proposed) | 1 (UC-Q9) | **traffic counts and planned roads** — A public-data connector for traffic counts and planned road projects. |
| 35 | `CONN-WETLANDS-R001` | wetlands-mcp (proposed) | 1 (UC-Q9) | **wetlands** — A public-data connector for wetland inventory and jurisdictional determinations. |
| 36 | `CONN-ZONING-LAND-USE-R001` | zoning-land-use-mcp (proposed) | 1 (UC-Q9) | **zoning and land-use maps** — A public-data connector for zoning and land-use map layers with parcel-level designations and their permitted uses. |

## Gap name to proposed row

The names the questions mark MISSING, resolved to the proposed rows above. The
coverage test re-derives this mapping from the questions' metadata blocks.

| Gap name | Proposed row | Unblocked |
|---|---|---|
| `broadband` | `CONN-BROADBAND-R001` | UC-Q9 |
| `cdc-table-link` | `SCION-CDC-TABLE-R001` | UC-Q2 |
| `census-community` | `CONN-CENSUS-COMMUNITY-R001` | UC-Q9 |
| `code-data-link` | `SCION-CODE-DATA-R001` | UC-Q2, UC-Q4, UC-Q6, UC-Q10, UC-Q19 |
| `control-evidence-link` | `SCION-CONTROL-EVIDENCE-R001` | UC-Q1, UC-Q4, UC-Q15 |
| `crime-incidents` | `CONN-CRIME-INCIDENTS-R001` | UC-Q9 |
| `customer-commitment-link` | `SCION-CUSTOMER-COMMITMENT-R001` | UC-Q2, UC-Q3, UC-Q4, UC-Q15, UC-Q18, UC-Q20 |
| `elevation-lidar` | `CONN-ELEVATION-LIDAR-R001` | UC-Q9 |
| `environmental-sites` | `CONN-ENVIRONMENTAL-SITES-R001` | UC-Q9 |
| `firmware-toolchain` | `CONN-FIRMWARE-TOOLCHAIN-R001` | UC-Q8 |
| `flood-hazard` | `CONN-FLOOD-HAZARD-R001` | UC-Q9 |
| `groundwater` | `CONN-GROUNDWATER-R001` | UC-Q9 |
| `identity-alias-links` | `SCION-IDENTITY-LINKS-R001` | UC-Q1, UC-Q7, UC-Q16 |
| `incident-timeline-link` | `SCION-INCIDENT-TIMELINE-R001` | UC-Q1, UC-Q2, UC-Q5, UC-Q7, UC-Q11, UC-Q17, UC-Q19, UC-Q20 |
| `living-city-render` | `ARBORA-LIVING-CITY-R001` | UC-Q9 |
| `meal-nutrition-link` | `SCION-MEAL-NUTRITION-R001` | UC-Q7, UC-Q17 |
| `media-library-link` | `SCION-MEDIA-LIBRARY-R001` | UC-Q7, UC-Q13 |
| `network-edge-link` | `SCION-NETWORK-EDGE-R001` | UC-Q1, UC-Q10, UC-Q14 |
| `oil-gas-wells` | `CONN-OIL-GAS-WELLS-R001` | UC-Q9 |
| `parcel-records` | `CONN-PARCEL-RECORDS-R001` | UC-Q9 |
| `pcb-fabrication` | `CONN-PCB-FABRICATION-R001` | UC-Q8 |
| `permits-comparables` | `CONN-PERMITS-COMPARABLES-R001` | UC-Q9 |
| `power-grid` | `CONN-POWER-GRID-R001` | UC-Q9 |
| `process-instance-link` | `SCION-PROCESS-INSTANCE-R001` | UC-Q3, UC-Q4, UC-Q7, UC-Q15, UC-Q17, UC-Q20 |
| `protected-species` | `CONN-PROTECTED-SPECIES-R001` | UC-Q9 |
| `school-districts` | `CONN-SCHOOL-DISTRICTS-R001` | UC-Q9 |
| `secret-repo-reference` | `SCION-SECRET-REPO-REFERENCE-R001` | UC-Q1, UC-Q2, UC-Q20 |
| `service-slo-link` | `SCION-SERVICE-SLO-R001` | UC-Q1, UC-Q2, UC-Q3, UC-Q10, UC-Q14, UC-Q18, UC-Q19, UC-Q20 |
| `soils` | `CONN-SOILS-R001` | UC-Q9 |
| `source-citation-link` | `SCION-SOURCE-CITATION-R001` | UC-Q6, UC-Q16 |
| `storm-tracks` | `CONN-STORM-TRACKS-R001` | UC-Q9 |
| `traffic-planning` | `CONN-TRAFFIC-PLANNING-R001` | UC-Q9 |
| `wetlands` | `CONN-WETLANDS-R001` | UC-Q9 |
| `workload-identity-link` | `SCION-WORKLOAD-IDENTITY-R001` | UC-Q1, UC-Q4 |
| `workload-inventory-link` | `SCION-WORKLOAD-INVENTORY-R001` | UC-Q1, UC-Q5, UC-Q7, UC-Q10, UC-Q14, UC-Q17 |
| `zoning-land-use` | `CONN-ZONING-LAND-USE-R001` | UC-Q9 |

## The proposed public-data connectors (UC-Q9)

The land-development flagship question needs these public-data families; none is on main
today. Each is one proposed connector, described generically (no third-party names); the
owner builds them through the connector pipeline.

### `CONN-STORM-TRACKS-R001` — storm tracks

- Owner: storm-tracks-mcp (proposed) (prefix `CONN-`).
- What it proposes: A public-data connector for hurricane and named-storm track history and inland penetration, complementing the live cyclone advisories.
- Unblocks: UC-Q9.

### `CONN-TRAFFIC-PLANNING-R001` — traffic counts and planned roads

- Owner: traffic-planning-mcp (proposed) (prefix `CONN-`).
- What it proposes: A public-data connector for traffic counts and planned road projects.
- Unblocks: UC-Q9.

### `CONN-PARCEL-RECORDS-R001` — parcel and appraisal records

- Owner: parcel-records-mcp (proposed) (prefix `CONN-`).
- What it proposes: A public-data connector for county parcel boundaries, ownership and appraisal records, one record per parcel, mapped onto the core vocabulary.
- Unblocks: UC-Q9.

### `CONN-CRIME-INCIDENTS-R001` — crime incidents

- Owner: crime-incidents-mcp (proposed) (prefix `CONN-`).
- What it proposes: A public-data connector for recorded crime incident feeds with place and time.
- Unblocks: UC-Q9.

### `CONN-CENSUS-COMMUNITY-R001` — census and community survey

- Owner: census-community-mcp (proposed) (prefix `CONN-`).
- What it proposes: A public-data connector for census and community survey statistics by geography.
- Unblocks: UC-Q9.

### `CONN-WETLANDS-R001` — wetlands

- Owner: wetlands-mcp (proposed) (prefix `CONN-`).
- What it proposes: A public-data connector for wetland inventory and jurisdictional determinations.
- Unblocks: UC-Q9.

### `CONN-ELEVATION-LIDAR-R001` — elevation and lidar

- Owner: elevation-lidar-mcp (proposed) (prefix `CONN-`).
- What it proposes: A public-data connector for elevation, terrain and lidar surfaces at parcel scale.
- Unblocks: UC-Q9.

### `CONN-PROTECTED-SPECIES-R001` — protected species ranges

- Owner: protected-species-mcp (proposed) (prefix `CONN-`).
- What it proposes: A public-data connector for protected species ranges and survey windows.
- Unblocks: UC-Q9.

### `CONN-ZONING-LAND-USE-R001` — zoning and land-use maps

- Owner: zoning-land-use-mcp (proposed) (prefix `CONN-`).
- What it proposes: A public-data connector for zoning and land-use map layers with parcel-level designations and their permitted uses.
- Unblocks: UC-Q9.

### `CONN-PERMITS-COMPARABLES-R001` — permits and sales comparables

- Owner: permits-comparables-mcp (proposed) (prefix `CONN-`).
- What it proposes: A public-data connector for building permits and property sales comparables.
- Unblocks: UC-Q9.

### `CONN-GROUNDWATER-R001` — groundwater and water districts

- Owner: groundwater-mcp (proposed) (prefix `CONN-`).
- What it proposes: A public-data connector for groundwater levels and water district boundaries.
- Unblocks: UC-Q9.

### `CONN-OIL-GAS-WELLS-R001` — wells and pipelines

- Owner: oil-gas-wells-mcp (proposed) (prefix `CONN-`).
- What it proposes: A public-data connector for oil and gas well and pipeline records from the state regulator.
- Unblocks: UC-Q9.

### `CONN-FLOOD-HAZARD-R001` — flood hazard and gauges

- Owner: flood-hazard-mcp (proposed) (prefix `CONN-`).
- What it proposes: A public-data connector for flood hazard zones, live river and wetland gauges, storm-surge output and rainfall frequency, as time series and polygons.
- Unblocks: UC-Q9.

### `CONN-SOILS-R001` — soils

- Owner: soils-mcp (proposed) (prefix `CONN-`).
- What it proposes: A public-data connector for soil survey maps and capability classes.
- Unblocks: UC-Q9.

### `CONN-BROADBAND-R001` — broadband availability

- Owner: broadband-mcp (proposed) (prefix `CONN-`).
- What it proposes: A public-data connector for broadband availability and service area records.
- Unblocks: UC-Q9.

### `CONN-POWER-GRID-R001` — power grid and interconnection

- Owner: power-grid-mcp (proposed) (prefix `CONN-`).
- What it proposes: A public-data connector for power grid assets, the interconnection queue and utility service areas.
- Unblocks: UC-Q9.

### `CONN-ENVIRONMENTAL-SITES-R001` — environmental sites

- Owner: environmental-sites-mcp (proposed) (prefix `CONN-`).
- What it proposes: A public-data connector for environmental cleanup sites and permitted facilities.
- Unblocks: UC-Q9.

### `CONN-SCHOOL-DISTRICTS-R001` — school districts

- Owner: school-districts-mcp (proposed) (prefix `CONN-`).
- What it proposes: A public-data connector for school district boundaries and performance records.
- Unblocks: UC-Q9.

## Filing note

Filing a row means running `pipelines-hook spec add-row` in the owner repository and
filling the readiness clauses (Trigger, Outcome, Refuses, Caller chain, Shape, Depends).
Until then these rows stay here, proposed and unfiled. The coverage test checks that
every MISSING join in the questions resolves to a row in this file.
