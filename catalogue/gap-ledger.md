# Use-case catalogue — gap ledger

The tracking ledger and closure plan for every MISSING join of [questions.md](questions.md). It records, for each of the 37 proposed rows of [gap-rows.md](gap-rows.md), who owns it now, whether the code on main already closes it, where the spec row was filed, and the exact work that closes it in dependency order. Later agents implement from the packets at the end of this file.

State vocabulary: **closed** means the operation or mapping that the step needs is on main; **partly** means one side of the join or part of the family is on main (the evidence names what is missing); **open** means nothing on main serves it.

**Counts: 1 closed, 10 partly, 26 open (37 rows).** The 155 MISSING steps of the questions are the hop references to the 16 shared-contract gaps; each maps to exactly one of the 37 rows through the `gap:` name (re-checked by `tests/test_usecase_catalogue.py::test_ledger_resolves_every_missing_reference`). The other 21 rows (20 connector families and the served venue) are sources the questions list as missing without a hop step of their own; they are all in the `missing` lists of UC-Q8, UC-Q9, UC-Q22, UC-Q24, UC-Q26 and UC-Q28.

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
| arbora | not pushed (local branch `oc/arbora-world-r009`, commit `1a8dd185`) | `ARBORA-WORLD-R009`; the pre-push spec-graph gate refuses any push to arbora main because four existing rollups (`ARBORA-FLEET-R027.7`, `ARBORA-HOST-R026`, `ARBORA-HOST-R010.7.2.2`, `ARBORA-HOST-R010.7.2.2.2`) are RETIRED over live children; the row is clean and must land with or after the fix of those rollups |
| medulla | not filed | pending Claude: the rows in [Medulla rows to file](#medulla-rows-to-file) |

The SDK commit and the connector commits carry `Spec: none (specs-only lane; ...)`: the `spec-trailers` gate refuses a row ID with no bound test in the tree, and the rows carry planned bound tests. The implementing commits carry the real `Spec:` trailer.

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
| `broadband` | `CONN-COMMUNITY-DATA-R004` | (no hop step; listed in UC-Q9) | townsquare-connector | `CONN-TOWNSQUARE-CONNECTOR-R006` (625ebad) | open |
| `cdc-table-link` | `SCION-CDC-TABLE-R001` | UC-Q2#6, UC-Q29#4 | scion-sdk | `SCION-SOURCE-INGEST-R926.19` (3a7edf06); medulla: pending Claude | partly |
| `census-community` | `CONN-COMMUNITY-DATA-R001` | (no hop step; listed in UC-Q9) | townsquare-connector | none: closed on main (see evidence) | closed |
| `code-data-link` | `SCION-CODE-DATA-R001` | UC-Q2#5, UC-Q4#11, UC-Q6#10, UC-Q10#3, UC-Q10#10, UC-Q19#6, UC-Q29#5, UC-Q29#8 | scion-sdk | `SCION-SOURCE-INGEST-R926.9` (3a7edf06); medulla: pending Claude | open |
| `control-evidence-link` | `SCION-CONTROL-EVIDENCE-R001` | UC-Q1#14, UC-Q1#15, UC-Q4#7, UC-Q4#8, UC-Q15#1, UC-Q15#6, UC-Q15#7, UC-Q21#13, UC-Q30#4, UC-Q30#6 | scion-sdk | `SCION-SOURCE-INGEST-R926.12` (3a7edf06); medulla: pending Claude | open |
| `crime-incidents` | `CONN-COMMUNITY-DATA-R002` | (no hop step; listed in UC-Q9) | townsquare-connector | `CONN-TOWNSQUARE-CONNECTOR-R004` (625ebad) | open |
| `customer-commitment-link` | `SCION-CUSTOMER-COMMITMENT-R001` | UC-Q2#12, UC-Q2#13, UC-Q2#15, UC-Q3#5, UC-Q3#13, UC-Q4#10, UC-Q9#31, UC-Q9#32, UC-Q9#35, UC-Q15#8, UC-Q18#2, UC-Q18#5, UC-Q18#6, UC-Q20#15, UC-Q20#21, UC-Q25#4, UC-Q28#4, UC-Q28#7 | scion-sdk | `SCION-SOURCE-INGEST-R926.8` (3a7edf06); medulla: pending Claude | open |
| `elevation-lidar` | `CONN-STRATIGRAPH-R002` | (no hop step; listed in UC-Q9) | stratigraph-connector | `CONN-STRATIGRAPH-CONNECTOR-R005` (93273bd) | open |
| `environmental-sites` | `CONN-INFRA-SITES-R004` | (no hop step; listed in UC-Q9) | utilityline-connector | `CONN-UTILITYLINE-CONNECTOR-R007` (accaeba) | open |
| `firmware-toolchain` | `CONN-FIRMWRIGHT-R001` | (no hop step; listed in UC-Q8, UC-Q22, UC-Q24, UC-Q28) | firmwright-connector | `CONN-FIRMWRIGHT-CONNECTOR-R004` (8060ad8) | partly |
| `flood-hazard` | `CONN-BREAKWATER-R001` | (no hop step; listed in UC-Q9) | breakwater-connector | `CONN-BREAKWATER-CONNECTOR-R004` (44351c7) | partly |
| `groundwater` | `CONN-INFRA-SITES-R002` | (no hop step; listed in UC-Q9) | utilityline-connector | `CONN-UTILITYLINE-CONNECTOR-R005` (accaeba) | partly |
| `identity-alias-links` | `SCION-IDENTITY-LINKS-R001` | UC-Q1#4, UC-Q7#1, UC-Q7#2, UC-Q7#5, UC-Q16#2, UC-Q21#1, UC-Q21#6 | scion-sdk | `SCION-SOURCE-INGEST-R926.13` (3a7edf06); medulla: pending Claude | open |
| `incident-timeline-link` | `SCION-INCIDENT-TIMELINE-R001` | UC-Q1#16, UC-Q1#17, UC-Q2#17, UC-Q5#23, UC-Q7#12, UC-Q9#37, UC-Q11#15, UC-Q17#11, UC-Q19#20, UC-Q20#17, UC-Q21#16, UC-Q23#7, UC-Q29#31, UC-Q30#16, UC-Q30#17, UC-Q30#18, UC-Q30#19 | scion-sdk | `SCION-SOURCE-INGEST-R926.5` (3a7edf06); medulla: pending Claude | open |
| `living-city-render` | `ARBORA-LIVING-CITY-R001` | (no hop step; listed in UC-Q9) | arbora | `ARBORA-WORLD-R009` (1a8dd185, not pushed) | open |
| `meal-nutrition-link` | `SCION-MEAL-NUTRITION-R001` | UC-Q7#3, UC-Q7#4, UC-Q17#1, UC-Q17#2 | scion-sdk | `SCION-SOURCE-INGEST-R926.20` (3a7edf06); medulla: pending Claude | partly |
| `media-library-link` | `SCION-MEDIA-LIBRARY-R001` | UC-Q7#11, UC-Q13#1, UC-Q13#4, UC-Q13#5, UC-Q13#6, UC-Q13#7, UC-Q13#8, UC-Q13#20, UC-Q13#21, UC-Q27#1, UC-Q27#2, UC-Q27#7, UC-Q27#8 | scion-sdk | `SCION-SOURCE-INGEST-R926.15` (3a7edf06); medulla: pending Claude | partly |
| `network-edge-link` | `SCION-NETWORK-EDGE-R001` | UC-Q1#8, UC-Q1#9, UC-Q1#10, UC-Q10#12, UC-Q14#3, UC-Q14#5, UC-Q14#6, UC-Q14#9, UC-Q23#4, UC-Q29#14, UC-Q30#21, UC-Q30#22 | scion-sdk | `SCION-SOURCE-INGEST-R926.10` (3a7edf06); medulla: pending Claude | open |
| `oil-gas-wells` | `CONN-INFRA-SITES-R003` | (no hop step; listed in UC-Q9) | utilityline-connector | `CONN-UTILITYLINE-CONNECTOR-R006` (accaeba) | open |
| `parcel-records` | `CONN-LAND-RECORDS-R001` | (no hop step; listed in UC-Q9) | deedline-connector | `CONN-DEEDLINE-CONNECTOR-R004` (7b29c6b) | partly |
| `pcb-fabrication` | `CONN-TRACEWRIGHT-R001` | (no hop step; listed in UC-Q8, UC-Q28) | tracewright-connector | `CONN-TRACEWRIGHT-CONNECTOR-R004` (7ad680a) | open |
| `permits-comparables` | `CONN-LAND-RECORDS-R003` | (no hop step; listed in UC-Q9) | deedline-connector | `CONN-DEEDLINE-CONNECTOR-R006` (7b29c6b) | partly |
| `power-grid` | `CONN-INFRA-SITES-R001` | (no hop step; listed in UC-Q9) | utilityline-connector | `CONN-UTILITYLINE-CONNECTOR-R004` (accaeba) | partly |
| `process-instance-link` | `SCION-PROCESS-INSTANCE-R001` | UC-Q3#12, UC-Q4#1, UC-Q4#2, UC-Q7#6, UC-Q15#9, UC-Q17#6, UC-Q17#7, UC-Q20#12 | scion-sdk | `SCION-SOURCE-INGEST-R926.11` (3a7edf06); medulla: pending Claude | open |
| `protected-species` | `CONN-FIELDGUIDE-R001` | (no hop step; listed in UC-Q9) | fieldguide-connector | `CONN-FIELDGUIDE-CONNECTOR-R004` (5256733) | open |
| `robot-device-link` | `SCION-ROBOT-DEVICE-R001` | UC-Q22#3, UC-Q23#1, UC-Q24#3 | scion-sdk | `SCION-SOURCE-INGEST-R926.16` (3a7edf06); medulla: pending Claude | open |
| `school-districts` | `CONN-COMMUNITY-DATA-R003` | (no hop step; listed in UC-Q9) | townsquare-connector | `CONN-TOWNSQUARE-CONNECTOR-R005` (625ebad) | open |
| `secret-repo-reference` | `SCION-SECRET-REPO-REFERENCE-R001` | UC-Q1#1, UC-Q1#12, UC-Q2#8, UC-Q20#5, UC-Q30#11 | scion-sdk | `SCION-SOURCE-INGEST-R926.14` (3a7edf06); medulla: pending Claude | open |
| `service-slo-link` | `SCION-SERVICE-SLO-R001` | UC-Q1#13, UC-Q2#9, UC-Q2#10, UC-Q3#10, UC-Q10#1, UC-Q14#10, UC-Q18#7, UC-Q19#7, UC-Q19#9, UC-Q20#19, UC-Q20#20, UC-Q23#5, UC-Q23#6, UC-Q29#9, UC-Q29#10, UC-Q29#32 | scion-sdk | `SCION-SOURCE-INGEST-R926.6` (3a7edf06); medulla: pending Claude | open |
| `soils` | `CONN-STRATIGRAPH-R001` | (no hop step; listed in UC-Q9) | stratigraph-connector | `CONN-STRATIGRAPH-CONNECTOR-R004` (93273bd) | open |
| `source-citation-link` | `SCION-SOURCE-CITATION-R001` | UC-Q6#4, UC-Q6#6, UC-Q16#1, UC-Q16#6, UC-Q16#7, UC-Q16#8, UC-Q16#9, UC-Q27#9, UC-Q27#10, UC-Q27#11 | scion-sdk | `SCION-SOURCE-INGEST-R926.17` (3a7edf06); medulla: pending Claude | open |
| `storm-tracks` | `CONN-BREAKWATER-R002` | (no hop step; listed in UC-Q9) | breakwater-connector | `CONN-BREAKWATER-CONNECTOR-R005` (44351c7) | open |
| `traffic-planning` | `CONN-TRANSIT-MOBILITY-MCP-R006` | (no hop step; listed in UC-Q9, UC-Q26) | transit-mobility-mcp | `CONN-TRANSIT-MOBILITY-MCP-R006` (d0f8193) | open |
| `wetlands` | `CONN-STRATIGRAPH-R003` | (no hop step; listed in UC-Q9) | stratigraph-connector | `CONN-STRATIGRAPH-CONNECTOR-R006` (93273bd) | open |
| `workload-identity-link` | `SCION-WORKLOAD-IDENTITY-R001` | UC-Q1#6, UC-Q4#12, UC-Q21#8 | scion-sdk | `SCION-SOURCE-INGEST-R926.18` (3a7edf06); medulla: pending Claude | open |
| `workload-inventory-link` | `SCION-WORKLOAD-INVENTORY-R001` | UC-Q1#7, UC-Q5#21, UC-Q5#22, UC-Q7#10, UC-Q10#6, UC-Q10#8, UC-Q10#11, UC-Q10#13, UC-Q14#1, UC-Q14#2, UC-Q14#7, UC-Q14#8, UC-Q17#8, UC-Q21#9, UC-Q23#2, UC-Q23#3, UC-Q29#6, UC-Q29#11, UC-Q29#13 | scion-sdk | `SCION-SOURCE-INGEST-R926.7` (3a7edf06); medulla: pending Claude | open |
| `zoning-land-use` | `CONN-LAND-RECORDS-R002` | (no hop step; listed in UC-Q9) | deedline-connector | `CONN-DEEDLINE-CONNECTOR-R005` (7b29c6b) | partly |

## Evidence and closure work

### How a join is declared today (copy this pattern)

An EXISTS step in `questions.md` is grounded in the connector pack and the engine core vocabulary together:

- UC-Q1 steps 2 and 3 (join J052): `openbao-mcp` and `vaultwarden-mcp` declare their credential classes `rdfs:subClassOf core:Server` in their ontology packs (for example `kafka_mcp/ontology/kafka.ttl` shows the form: `:KafkaCluster rdfs:subClassOf core:Server`), and the engine core declares the class in `crates/medulla-core/ontology/core-foundation-v1.ttl`. The SDK ships the declared class set as `scion_sdk/ontology/core_catalog.json` (generated by `scripts/gen_core_catalog.py`) so the pack check can refuse an orphan class.
- UC-Q1 step 5 (J026): `okta-agent` and `keycloak-agent` declare `core:IdentityGroup` subclasses (`identity-v1.ttl`).
- A stream's target class is declared in the connector's `connector_sources.py` through `source_meta(..., ontology_class=...)` (`scion_sdk/ingest/live_declaration.py`), resolved against the core catalog (the geospatial family resolver `scion_sdk/geospatial/mappings.py::resolve_ontology_class` is the worked example, J002).
- An INFERRABLE step is an OWL rule in the engine core: J079 (consecutive fixes join into `:Track` through `:hasFix`, `crates/medulla-core/ontology/geospatial-v1.ttl`) and J080 (`:aliasOf` entails `owl:sameAs`, `crates/medulla-core/ontology/identity-links-v1.ttl`, attached per tenant).
- A cross-connector relation target is declared today only in the declaring connector's pack: `kafka_mcp/ontology/kafka.ttl` declares `tracksTable` with range `core:Table`. The declared shared edge mechanism is `IngestSourceSpec.edges` (`scion_sdk/manifest/sources.py::EdgeSpec`, `SCION-SOURCE-INGEST-R004.36`), emitted by `scion_sdk/ingest/_sync_records.py::_edge`. No connector declares an edge to another connector's record today; the only relationship edges emitted are the intra-pack ones in `kafka_mcp/kg_ingest.py` (`cdcTracksTopic`, `usesReplicationSlot`).

What does not exist on main in scion-sdk for any shared-contract gap: no link-property catalog (the catalog lists classes only), no shared key shape or normalizer, no contract registry, no certification check for a link. Medulla core already declares many link properties (named per gap below); none has a producer.

### The shared design (rows `SCION-SOURCE-INGEST-R926.1` to `.4`)

One contract per join, three parts:

1. **Key.** A key kind, a template and a pure normalizer (for example `repository:{host}/{owner}/{name}`, lower-case, no `.git`). Both sides compute the same key string from their own fields.
2. **Edge.** Each emitting connector declares an edge in `connector_sources.py` with `contract=<name>` and `role=anchor|reference|peer`. `_edge` mints the shared key node `linkkey:<contract>:<key>` and emits `hasLinkKey` (anchor, peer) or the contract's reference relationship (reference).
3. **Derivation.** Medulla declares the derived core property as a property chain over `hasLinkKey` and the reference relationship, so the step becomes INFERRABLE with no per-pair mapping code.

Emitting-connector closure steps are the same for every contract and are listed once here; each packet below names its contract, class and key source.

1. File a `CONN-<REPO>-R###` row in the connector repository's own family with `pipelines-hook spec add-row` (Trigger, Outcome, Refuses, Caller chain, Shape, Depends, planned test).
2. In `<package>/connector_sources.py` add `edges=[{...}]` to the `source_meta(...)` of the record: `relationship`, `target_field` (the field the key is read from), `contract`, `role`.
3. In `<package>/ontology/*.ttl` declare the relationship as an `owl:ObjectProperty` with `rdfs:subPropertyOf` the contract's derived core property, domain the record class and range the key class.
4. Add `tests/test_connector_sources.py::test_<contract>_edge_mints_the_shared_key` over a recorded record and run the repository gates.
5. Bump the scion-sdk pin to the release that carries `SCION-SOURCE-INGEST-R926.3` (the SDK is one version, newest, centralized).

### `incident-timeline-link` — Incident-to-timeline link (`SCION-INCIDENT-TIMELINE-R001`, rank 1)

- Closes MISSING steps: UC-Q1#16, UC-Q1#17, UC-Q2#17, UC-Q5#23, UC-Q7#12, UC-Q9#37, UC-Q11#15, UC-Q17#11, UC-Q19#20, UC-Q20#17, UC-Q21#16, UC-Q23#7, UC-Q29#31, UC-Q30#16, UC-Q30#17, UC-Q30#18, UC-Q30#19.
- Filed: `SCION-SOURCE-INGEST-R926.5` in scion-sdk (3a7edf06); medulla: pending Claude. State: **open**.
- Evidence: No connector emits an incident key; `mattermost_mcp/ontology/mattermost.ttl` declares Channel under core:MessageChannel and `listmonk_api/ontology/listmonk.ttl` declares Campaign under core:EmailCampaign, but neither declares a link to an incident; the servicenow pack declares CMDB classes only.
- Contract: key kind `incident`, key `incident:{number}` — the record number, trimmed and upper-cased (a change record uses the key kind `change` with the same rule). Mode: anchor and reference.
- Core vocabulary: derived property `timelineChannel` — NEW: no core property links an incident to a channel (only `affectsService`, `affectsConfigurationItem`, and `channelOf` for social posts exist).
- Emitters (repository, classes, where the key is read):
  - anchor: `servicenow-api` — Incident, Change (CmdbApplication-bound); the record `number` field.
  - anchor: `microsoft-agent` — SecurityIncident; the incident id field.
  - anchor: `onetrust-api` — PrivacyIncident; the incident reference field (optional third anchor).
  - reference: `mattermost-mcp` — Channel; the incident key carried in the channel name, header or purpose.
  - reference: `listmonk-api` — Campaign, SubscriptionList, TransactionalMessage; the incident key carried in the campaign tag or list name.
- Closure order: (1) PK-SDK-2 adds the `incident-timeline-link` contract entry (`SCION-SOURCE-INGEST-R926.5`); (2) every emitter above ships its packet `PK-C-<repo>`; (3) `PK-MED-2` declares `timelineChannel` over the key; (4) `PK-CAT-1` flips the steps above in `questions.md` to INFERRABLE with the grounding `owl property chain over hasLinkKey in link-keys-v1.ttl; emitters: <repos>` and updates the matching MISSING join in `universe.json` (kind `owl-rule`, endpoints the emitter classes).

### `service-slo-link` — Service-to-SLO link (`SCION-SERVICE-SLO-R001`, rank 2)

- Closes MISSING steps: UC-Q1#13, UC-Q2#9, UC-Q2#10, UC-Q3#10, UC-Q10#1, UC-Q14#10, UC-Q18#7, UC-Q19#7, UC-Q19#9, UC-Q20#19, UC-Q20#20, UC-Q23#5, UC-Q23#6, UC-Q29#9, UC-Q29#10, UC-Q29#32.
- Filed: `SCION-SOURCE-INGEST-R926.6` in scion-sdk (3a7edf06); medulla: pending Claude. State: **open**.
- Evidence: `uptime_kuma_agent` declares `heartbeatOf` and `onStatusPage` inside its own pack only; the grafana pack declares no object property; the clarity pack declares `belongsToProject` only; no connector declares a service key.
- Contract: key kind `service`, key `service:{name}` — the service name as a lower-case DNS label (letters, digits, hyphen; any other run of characters becomes one hyphen). Mode: anchor and reference.
- Core vocabulary: derived property `observesService` — partly existing: it4it_delivery-v1 declares `monitorsItem` (Monitor to ConfigurationItem), `targetsService` (ServiceLevelTarget to BusinessService) and `panelOf`; NEW: `observesService` for dashboards, status pages and observation sources.
- Emitters (repository, classes, where the key is read):
  - anchor: `servicenow-api` — CmdbBusinessService; the business service name.
  - anchor: `leanix-agent` — FactSheet (Application); the fact sheet name.
  - anchor: `container-manager-mcp` — Deployment, K8sService; the workload service name.
  - reference: `uptime-kuma-agent` — UptimeMonitor, StatusPage; the monitor name or tag naming the service.
  - reference: `grafana-mcp` — Dashboard, Panel; the dashboard tag or folder naming the service.
  - reference: `langfuse-agent` — Trace, Generation, Observation; the service name in trace metadata or tags.
  - reference: `clarity-api` — ClarityProject, ClaritySession, BehaviorInsight; the project name or tag naming the service.
- Closure order: (1) PK-SDK-2 adds the `service-slo-link` contract entry (`SCION-SOURCE-INGEST-R926.6`); (2) every emitter above ships its packet `PK-C-<repo>`; (3) `PK-MED-2` declares `observesService` over the key; (4) `PK-CAT-1` flips the steps above in `questions.md` to INFERRABLE with the grounding `owl property chain over hasLinkKey in link-keys-v1.ttl; emitters: <repos>` and updates the matching MISSING join in `universe.json` (kind `owl-rule`, endpoints the emitter classes).

### `workload-inventory-link` — Workload inventory link (`SCION-WORKLOAD-INVENTORY-R001`, rank 3)

- Closes MISSING steps: UC-Q1#7, UC-Q5#21, UC-Q5#22, UC-Q7#10, UC-Q10#6, UC-Q10#8, UC-Q10#11, UC-Q10#13, UC-Q14#1, UC-Q14#2, UC-Q14#7, UC-Q14#8, UC-Q17#8, UC-Q21#9, UC-Q23#2, UC-Q23#3, UC-Q29#6, UC-Q29#11, UC-Q29#13.
- Filed: `SCION-SOURCE-INGEST-R926.7` in scion-sdk (3a7edf06); medulla: pending Claude. State: **open**.
- Evidence: `container_manager_mcp/ontology/container.ttl` declares `hostsResource` and `scheduledOnNode` inside its own pack; portainer declares `deployedFrom`/`runsImage`; no two inventories share a host key, and none of the nine emits `edges`.
- Contract: key kind `host`, key `host:{fqdn}` — the fully qualified host name, lower-case, trailing dot removed; a device with no host name uses key kind `device` with its lower-case hardware address, colons removed. Mode: peer identity (every side declares `hasLinkKey`).
- Core vocabulary: derived property `sameHost` — existing: infrastructure-v1 declares `hostedBy`, `runsOn`, `containerRunsOn`, `serviceRunsOn`, `deployedOn`; NEW: the symmetric derived `sameHost` over the key.
- Emitters (repository, classes, where the key is read):
  - peer: `systems-manager` — HardwareNode, SystemService; the host name the node reports.
  - peer: `container-manager-mcp` — SwarmNode, K8sNode, Container; the node host name.
  - peer: `portainer-agent` — EndpointGroup, Stack, Container; the endpoint host name.
  - peer: `ansible-tower-mcp` — Host, Job; the inventory host name.
  - peer: `home-assistant-agent` — Device, Area; the device hardware address.
  - peer: `frigate-mcp` — FrigateCamera, FrigateEvent; the camera device hardware address or host.
  - peer: `fan-manager` — ManagedHost; the managed host name.
  - peer: `spark-mcp` — SparkApplication; the driver host name.
  - peer: `objectstore-mcp` — ObjectStore, Bucket; the endpoint host name.
- Closure order: (1) PK-SDK-2 adds the `workload-inventory-link` contract entry (`SCION-SOURCE-INGEST-R926.7`); (2) every emitter above ships its packet `PK-C-<repo>`; (3) `PK-MED-2` declares `sameHost` over the key; (4) `PK-CAT-1` flips the steps above in `questions.md` to INFERRABLE with the grounding `owl property chain over hasLinkKey in link-keys-v1.ttl; emitters: <repos>` and updates the matching MISSING join in `universe.json` (kind `owl-rule`, endpoints the emitter classes).

### `customer-commitment-link` — Commitment-to-service link (`SCION-CUSTOMER-COMMITMENT-R001`, rank 4)

- Closes MISSING steps: UC-Q2#12, UC-Q2#13, UC-Q2#15, UC-Q3#5, UC-Q3#13, UC-Q4#10, UC-Q9#31, UC-Q9#32, UC-Q9#35, UC-Q15#8, UC-Q18#2, UC-Q18#5, UC-Q18#6, UC-Q20#15, UC-Q20#21, UC-Q25#4, UC-Q28#4, UC-Q28#7.
- Filed: `SCION-SOURCE-INGEST-R926.8` in scion-sdk (3a7edf06); medulla: pending Claude. State: **open**.
- Evidence: `salesforce_agent` declares Contract under core:CustomerContract, but no connector emits a service reference from a contract; medulla's `coversService` has no producer on main.
- Contract: key kind `service`, key `service:{name}` — the service key of the service-to-SLO contract (the same normalization); the customer side adds key kind `customer` = `customer:{domain}`, the primary web domain lower-case. Mode: anchor and reference.
- Core vocabulary: derived property `coversService` — existing: commercial-v1 declares `coversService`, `contractCustomer`, `opportunityCustomer` and `affectsService`; the gap is the emission, not the vocabulary.
- Emitters (repository, classes, where the key is read):
  - anchor: `servicenow-api` — CmdbBusinessService; the business service name (the same anchor as the service-to-SLO contract).
  - anchor: `leanix-agent` — FactSheet (Application); the fact sheet name.
  - reference: `salesforce-agent` — Contract, Account, Opportunity, Case; a service name field on the contract; the account website domain for the customer key.
  - reference: `twenty-mcp` — Opportunity, Company, PipelineStage; the opportunity service field; the company domain for the customer key.
  - reference: `atlassian-agent` — ConfluencePage; the service label on the commitment or runbook page.
  - reference: `nextcloud-agent` — File, OfficeDocument; the service tag on the commitment document.
  - reference: `bellwether-mcp` — MarketDataSyncRun (MacroPanel); the panel series the commitment prices against, keyed by series id.
- Closure order: (1) PK-SDK-2 adds the `customer-commitment-link` contract entry (`SCION-SOURCE-INGEST-R926.8`); (2) every emitter above ships its packet `PK-C-<repo>`; (3) `PK-MED-2` declares `coversService` over the key; (4) `PK-CAT-1` flips the steps above in `questions.md` to INFERRABLE with the grounding `owl property chain over hasLinkKey in link-keys-v1.ttl; emitters: <repos>` and updates the matching MISSING join in `universe.json` (kind `owl-rule`, endpoints the emitter classes).

### `code-data-link` — Code-to-data link (`SCION-CODE-DATA-R001`, rank 5)

- Closes MISSING steps: UC-Q2#5, UC-Q4#11, UC-Q6#10, UC-Q10#3, UC-Q10#10, UC-Q19#6, UC-Q29#5, UC-Q29#8.
- Filed: `SCION-SOURCE-INGEST-R926.9` in scion-sdk (3a7edf06); medulla: pending Claude. State: **open**.
- Evidence: `sql_mcp/kg_ingest.py` mints `database:table:{connection}.{label}.{name}` ids that embed a connection label, so no other connector can name the same table; no code-side producer exists in any connector.
- Contract: key kind `table`, key `table:{database}.{schema}.{table}` — lower-case; the database is the logical database name, never a host, so the key survives a host move; a topic uses key kind `topic` = `topic:{topic}` and a collection `collection:{store}.{name}`. Mode: anchor and reference.
- Core vocabulary: derived property `readsData` — NEW: dataplatform-v1 has `readsDataset`/`writesDataset` for transformation runs only; no core property links a code symbol to data.
- Emitters (repository, classes, where the key is read):
  - anchor: `sql-mcp` — DatabaseTable, DatabaseSchema; `database:table:...` record id parts (connection label, schema, name) normalized to the logical key.
  - anchor: `vector-mcp` — VectorBackend (VectorCollection, VectorChunk); the collection name.
  - anchor: `data-science-mcp` — Dataset; the dataset name and store.
  - reference: `medulla repository index (not a connector)` — CodeSymbol; the symbol-to-table reference the index extracts; owned by medulla, listed so the code side is explicit.
- Closure order: (1) PK-SDK-3 adds the `code-data-link` contract entry (`SCION-SOURCE-INGEST-R926.9`); (2) every emitter above ships its packet `PK-C-<repo>`; (3) `PK-MED-2` declares `readsData` over the key; (4) `PK-CAT-1` flips the steps above in `questions.md` to INFERRABLE with the grounding `owl property chain over hasLinkKey in link-keys-v1.ttl; emitters: <repos>` and updates the matching MISSING join in `universe.json` (kind `owl-rule`, endpoints the emitter classes).

### `network-edge-link` — Network edge link (`SCION-NETWORK-EDGE-R001`, rank 6)

- Closes MISSING steps: UC-Q1#8, UC-Q1#9, UC-Q1#10, UC-Q10#12, UC-Q14#3, UC-Q14#5, UC-Q14#6, UC-Q14#9, UC-Q23#4, UC-Q29#14, UC-Q30#21, UC-Q30#22.
- Filed: `SCION-SOURCE-INGEST-R926.10` in scion-sdk (3a7edf06); medulla: pending Claude. State: **open**.
- Evidence: `caddy_mcp` declares `routesToUpstream` and `proxiesTo` inside its pack; `technitium_dns_mcp` declares `recordInZone`; `cloudflare_mcp` declares `cloudflareRelatedTo`; none declares a shared hostname key.
- Contract: key kind `hostname`, key `hostname:{fqdn}` — lower-case fully qualified name, trailing dot removed, wildcard labels kept literally. Mode: peer identity (every side declares `hasLinkKey`).
- Core vocabulary: derived property `sameHostname` — existing: infrastructure-v1 declares `routesTo`, `resolvesDNSFor`, `managesDNSFor`, `servesEndpoint`; NEW: the symmetric derived `sameHostname`.
- Emitters (repository, classes, where the key is read):
  - peer: `caddy-mcp` — Route, ReverseProxy, Upstream; the route host matcher.
  - peer: `cloudflare-mcp` — CloudflareOperation (DNS and proxy records); the record name.
  - peer: `technitium-dns-mcp` — DnsRecord; the record name with its zone.
  - peer: `adguard-home-agent` — AdGuardRewrite; the rewrite domain.
  - peer: `tunnel-manager` — HostGroup, Operation (tunnel); the tunnel public hostname.
- Closure order: (1) PK-SDK-2 adds the `network-edge-link` contract entry (`SCION-SOURCE-INGEST-R926.10`); (2) every emitter above ships its packet `PK-C-<repo>`; (3) `PK-MED-2` declares `sameHostname` over the key; (4) `PK-CAT-1` flips the steps above in `questions.md` to INFERRABLE with the grounding `owl property chain over hasLinkKey in link-keys-v1.ttl; emitters: <repos>` and updates the matching MISSING join in `universe.json` (kind `owl-rule`, endpoints the emitter classes).

### `process-instance-link` — Process-to-instance link (`SCION-PROCESS-INSTANCE-R001`, rank 7)

- Closes MISSING steps: UC-Q3#12, UC-Q4#1, UC-Q4#2, UC-Q7#6, UC-Q15#9, UC-Q17#6, UC-Q17#7, UC-Q20#12.
- Filed: `SCION-SOURCE-INGEST-R926.11` in scion-sdk (3a7edf06); medulla: pending Claude. State: **open**.
- Evidence: `leanix_agent` declares `relatesTo` between fact sheets only; archimate declares ArchiMate element classes; the microsoft pack declares `DriveItem`, `sentBy`, `organizedBy` and no calendar link; no connector emits a process key.
- Contract: key kind `process`, key `process:{definition}` — the process definition key, lower-case; an application uses key kind `app` = `app:{name}` (the service-name rule). Mode: anchor and reference.
- Core vocabulary: derived property `loadsProcess` — partly existing: process_intelligence-v1 declares `instanceOfProcessModel` (ProcessInstance to ProcessModelVersion); NEW: `loadsProcess`.
- Emitters (repository, classes, where the key is read):
  - anchor: `camunda-mcp` — ProcessDefinition, ProcessInstance; the process definition key.
  - anchor: `archimate-mcp` — ApplicationService, ApplicationLayerElement; the model element name for the application key.
  - reference: `leanix-agent` — FactSheet (Application), ITComponent; the dependency a fact sheet declares on a process.
  - reference: `microsoft-agent` — Calendar (events); the process key in the event category or subject tag.
  - reference: `nextcloud-agent` — NextcloudCalendar, CalendarEvent; the process key in the event category.
- Closure order: (1) PK-SDK-2 adds the `process-instance-link` contract entry (`SCION-SOURCE-INGEST-R926.11`); (2) every emitter above ships its packet `PK-C-<repo>`; (3) `PK-MED-2` declares `loadsProcess` over the key; (4) `PK-CAT-1` flips the steps above in `questions.md` to INFERRABLE with the grounding `owl property chain over hasLinkKey in link-keys-v1.ttl; emitters: <repos>` and updates the matching MISSING join in `universe.json` (kind `owl-rule`, endpoints the emitter classes).

### `control-evidence-link` — Control-to-evidence link (`SCION-CONTROL-EVIDENCE-R001`, rank 8)

- Closes MISSING steps: UC-Q1#14, UC-Q1#15, UC-Q4#7, UC-Q4#8, UC-Q15#1, UC-Q15#6, UC-Q15#7, UC-Q21#13, UC-Q30#4, UC-Q30#6.
- Filed: `SCION-SOURCE-INGEST-R926.12` in scion-sdk (3a7edf06); medulla: pending Claude. State: **open**.
- Evidence: `ciso_assistant_api` declares `evidencedBy` and `affectsAsset` within its pack; `onetrust_api` declares `assessesInventory` and `concernsDataSubject` within its pack; neither declares a shared control key.
- Contract: key kind `control`, key `control:{framework}:{reference}` — lower-case framework slug and the control reference exactly as the framework publishes it, whitespace removed. Mode: anchor and reference.
- Core vocabulary: derived property `evidencesControl` — partly existing: government-v1 declares `implementsControl`, `assessmentCovers`, `mitigatesRisk`; NEW: `evidencesControl`.
- Emitters (repository, classes, where the key is read):
  - anchor: `ciso-assistant-api` — Control, RiskAssessment, Audit; the control reference id and framework.
  - reference: `onetrust-api` — ComplianceIssue, Inventory, DataSubject, PrivacyIncident; the control reference in the issue or assessment.
  - reference: `global-law-connector` — Provision, Citation (ReferenceTerm); the statute provision a control cites.
  - reference: `servicenow-api` — Incident; the control reference on the incident record (security incidents).
- Closure order: (1) PK-SDK-2 adds the `control-evidence-link` contract entry (`SCION-SOURCE-INGEST-R926.12`); (2) every emitter above ships its packet `PK-C-<repo>`; (3) `PK-MED-2` declares `evidencesControl` over the key; (4) `PK-CAT-1` flips the steps above in `questions.md` to INFERRABLE with the grounding `owl property chain over hasLinkKey in link-keys-v1.ttl; emitters: <repos>` and updates the matching MISSING join in `universe.json` (kind `owl-rule`, endpoints the emitter classes).

### `identity-alias-links` — Identity alias emission (`SCION-IDENTITY-LINKS-R001`, rank 10)

- Closes MISSING steps: UC-Q1#4, UC-Q7#1, UC-Q7#2, UC-Q7#5, UC-Q16#2, UC-Q21#1, UC-Q21#6.
- Filed: `SCION-SOURCE-INGEST-R926.13` in scion-sdk (3a7edf06); medulla: pending Claude. State: **open**.
- Evidence: `medulla-core/ontology/identity-links-v1.ttl` declares `:aliasOf` as a sub-property of owl:sameAs and is attached per tenant; `git grep aliasOf` over the six emitters on main finds no emission; the keycloak User is core:Person and the immich user is core:IdentityUser, with no link between them.
- Contract: key kind `person`, key `person:{digest}` — the keyed digest (HMAC-SHA256 with the tenant pseudonymization key, hex) of the primary email address lower-cased and trimmed; a record with no address emits no key and is left to medulla entity resolution. Mode: peer identity (every side declares `hasLinkKey`).
- Core vocabulary: derived property `aliasOf` — existing: core-foundation-v1 and identity-links-v1 declare `:aliasOf` (the latter entails owl:sameAs and is attached per tenant only); no connector emits it.
- Emitters (repository, classes, where the key is read):
  - peer: `microsoft-agent` — User; the user principal name / mail.
  - peer: `keycloak-agent` — User; the user email.
  - peer: `github-agent` — Person (user, author); the public or verified commit email.
  - peer: `nextcloud-agent` — AddressBook, ContactCard; the contact email.
  - peer: `immich-api` — ImmichPersonRecord, ImmichAsset; the linked user email where present.
  - peer: `gramps-mcp` — Person; an owner-approved contact email attribute; no email means no key.
- Closure order: (1) PK-SDK-3 adds the `identity-alias-links` contract entry (`SCION-SOURCE-INGEST-R926.13`); (2) every emitter above ships its packet `PK-C-<repo>`; (3) `PK-MED-2` declares `aliasOf` over the key; (4) `PK-CAT-1` flips the steps above in `questions.md` to INFERRABLE with the grounding `owl property chain over hasLinkKey in link-keys-v1.ttl; emitters: <repos>` and updates the matching MISSING join in `universe.json` (kind `owl-rule`, endpoints the emitter classes).

### `secret-repo-reference` — Secret-to-repository reference (`SCION-SECRET-REPO-REFERENCE-R001`, rank 11)

- Closes MISSING steps: UC-Q1#1, UC-Q1#12, UC-Q2#8, UC-Q20#5, UC-Q30#11.
- Filed: `SCION-SOURCE-INGEST-R926.14` in scion-sdk (3a7edf06); medulla: pending Claude. State: **open**.
- Evidence: `github_agent` declares `belongsToRepository` inside its pack; the lgtm pack declares `DataSource` with no object property; the secret-store packs declare no repository reference.
- Contract: key kind `repository`, key `repository:{host}/{owner}/{name}` — lower-case host, owner and name from the canonical clone URL, scheme, credentials, port, `.git` suffix and trailing slash removed. Mode: anchor and reference.
- Core vocabulary: derived property `securesRepository` — partly existing: software-v1 declares Repository and hr-v1 Credential; NEW: `securesRepository`.
- Emitters (repository, classes, where the key is read):
  - anchor: `github-agent` — Repository (PullRequest, CheckRun); the repository full name on the host.
  - reference: `lgtm-mcp` — DataSource, Alert; the repository URL the scanned data source records.
  - reference: `openbao-mcp` — SecretMount entry (third side named in the gap text); the repository custom metadata key of the entry.
  - reference: `vaultwarden-mcp` — VaultwardenCardItem (third side named in the gap text); the repository URI field of the item.
- Closure order: (1) PK-SDK-2 adds the `secret-repo-reference` contract entry (`SCION-SOURCE-INGEST-R926.14`); (2) every emitter above ships its packet `PK-C-<repo>`; (3) `PK-MED-2` declares `securesRepository` over the key; (4) `PK-CAT-1` flips the steps above in `questions.md` to INFERRABLE with the grounding `owl property chain over hasLinkKey in link-keys-v1.ttl; emitters: <repos>` and updates the matching MISSING join in `universe.json` (kind `owl-rule`, endpoints the emitter classes).

### `media-library-link` — Media-item link (`SCION-MEDIA-LIBRARY-R001`, rank 12)

- Closes MISSING steps: UC-Q7#11, UC-Q13#1, UC-Q13#4, UC-Q13#5, UC-Q13#6, UC-Q13#7, UC-Q13#8, UC-Q13#20, UC-Q13#21, UC-Q27#1, UC-Q27#2, UC-Q27#7, UC-Q27#8.
- Filed: `SCION-SOURCE-INGEST-R926.15` in scion-sdk (3a7edf06); medulla: pending Claude. State: **partly**.
- Evidence: `jellyfin_mcp/ontology/media.ttl` declares `managedBy` (MediaItem to MediaLibrary) and `immich_api` declares ImmichLibrary under core:MediaLibrary, so library membership exists inside two packs; no connector emits an item key, so the same item in two libraries is two nodes.
- Contract: key kind `media`, key `media:{digest}` — the SHA-256 of the file content when the connector holds the file, otherwise the SHA-256 of `kind|normalized title|year` (title lower-cased, punctuation removed). Mode: peer identity (every side declares `hasLinkKey`).
- Core vocabulary: derived property `sameMediaItem` — existing: media-v1 declares `inLibrary`, `transfersMedia`, `requestsMedia`; NEW: the symmetric derived `sameMediaItem`.
- Emitters (repository, classes, where the key is read):
  - peer: `jellyfin-mcp` — MediaLibrary items (MediaItem); item provider ids or file path digest.
  - peer: `audiobookshelf-mcp` — Library items (Book, Podcast); item file digest or title key.
  - peer: `immich-api` — ImmichAsset, ImmichLibrary; the asset checksum.
  - peer: `nextcloud-agent` — File; the file checksum.
  - peer: `media-downloader` — MediaItem, MediaArtifact; the downloaded artifact checksum.
  - peer: `hdhomerun-mcp` — Recording, MediaItem; the recording title key.
  - peer: `owncast-agent` — Stream archive (MediaItem); the archive file checksum.
  - peer: `rom-manager` — GameCollection, Firmware; the ROM checksum.
- Closure order: (1) PK-SDK-3 adds the `media-library-link` contract entry (`SCION-SOURCE-INGEST-R926.15`); (2) every emitter above ships its packet `PK-C-<repo>`; (3) `PK-MED-2` declares `sameMediaItem` over the key; (4) `PK-CAT-1` flips the steps above in `questions.md` to INFERRABLE with the grounding `owl property chain over hasLinkKey in link-keys-v1.ttl; emitters: <repos>` and updates the matching MISSING join in `universe.json` (kind `owl-rule`, endpoints the emitter classes).

### `robot-device-link` — Robot-device link (`SCION-ROBOT-DEVICE-R001`, rank 13)

- Closes MISSING steps: UC-Q22#3, UC-Q23#1, UC-Q24#3.
- Filed: `SCION-SOURCE-INGEST-R926.16` in scion-sdk (3a7edf06); medulla: pending Claude. State: **open**.
- Evidence: `home_assistant_agent` declares `onDevice`/`inArea` only; `firmwright_connector` serves `board_list` records with no ontology link; medulla core has no robotics vocabulary.
- Contract: key kind `device`, key `device:{id}` — the lower-case hardware identifier (serial number or hardware address, separators removed). Mode: peer identity (every side declares `hasLinkKey`).
- Core vocabulary: derived property `sameDevice` — NEW: medulla core declares no robot, controller or mission class (`machine-v1` covers servers only); a robotics vocabulary row is a prerequisite on the medulla side.
- Emitters (repository, classes, where the key is read):
  - peer: `home-assistant-agent` — Device, SensorReading, Area; the device identifiers connection tuple (hardware address).
  - peer: `firmwright-connector` — BoardInventory (board_list result); the board serial number from `board_list`.
- Closure order: (1) PK-SDK-3 adds the `robot-device-link` contract entry (`SCION-SOURCE-INGEST-R926.16`); (2) every emitter above ships its packet `PK-C-<repo>`; (3) `PK-MED-2` declares `sameDevice` over the key; (4) `PK-CAT-1` flips the steps above in `questions.md` to INFERRABLE with the grounding `owl property chain over hasLinkKey in link-keys-v1.ttl; emitters: <repos>` and updates the matching MISSING join in `universe.json` (kind `owl-rule`, endpoints the emitter classes).

### `source-citation-link` — Citation-to-capture link (`SCION-SOURCE-CITATION-R001`, rank 14)

- Closes MISSING steps: UC-Q6#4, UC-Q6#6, UC-Q16#1, UC-Q16#6, UC-Q16#7, UC-Q16#8, UC-Q16#9, UC-Q27#9, UC-Q27#10, UC-Q27#11.
- Filed: `SCION-SOURCE-INGEST-R926.17` in scion-sdk (3a7edf06); medulla: pending Claude. State: **open**.
- Evidence: `webarchiver` classes are core:WebCapture subtypes and `archivebox_api` declares `archivedAs`; `gramps_mcp` declares Source with `heldByRepository`; no citation or search result carries a capture key.
- Contract: key kind `url`, key `url:{digest}` — the SHA-256 of the canonical URL: scheme and host lower-case, default port, fragment and tracking parameters removed, trailing slash removed. Mode: anchor and reference.
- Core vocabulary: derived property `citesCapture` — partly existing: retrieval-v1 declares Citation and WebCapture and documentation-v1 `hasArchiveResult`; NEW: `citesCapture`.
- Emitters (repository, classes, where the key is read):
  - anchor: `webarchiver` — WebCapture (RenderedWebPage, WebPageScreenshot, FetchedWebPage); the fetched URL.
  - anchor: `archivebox-api` — WebSnapshot (ArchiveCrawl); the snapshot URL.
  - reference: `gramps-mcp` — Source (citation), MediaAsset; the source URL or URI field.
  - reference: `lucerna-mcp` — SearchResult; the result URL.
  - reference: `pulselink-mcp` — SearchResult; the result URL.
- Closure order: (1) PK-SDK-3 adds the `source-citation-link` contract entry (`SCION-SOURCE-INGEST-R926.17`); (2) every emitter above ships its packet `PK-C-<repo>`; (3) `PK-MED-2` declares `citesCapture` over the key; (4) `PK-CAT-1` flips the steps above in `questions.md` to INFERRABLE with the grounding `owl property chain over hasLinkKey in link-keys-v1.ttl; emitters: <repos>` and updates the matching MISSING join in `universe.json` (kind `owl-rule`, endpoints the emitter classes).

### `workload-identity-link` — Identity-to-workload link (`SCION-WORKLOAD-IDENTITY-R001`, rank 15)

- Closes MISSING steps: UC-Q1#6, UC-Q4#12, UC-Q21#8.
- Filed: `SCION-SOURCE-INGEST-R926.18` in scion-sdk (3a7edf06); medulla: pending Claude. State: **open**.
- Evidence: `keycloak_agent` declares `inRealm`/`federatesIdentityProvider` within its pack; `container_manager_mcp` declares Deployment under core:Deployment with no identity reference; no connector emits an application id on a workload.
- Contract: key kind `app`, key `app:{client}` — the client or application id as the identity provider issues it, lower-case. Mode: anchor and reference.
- Core vocabulary: derived property `protectedByApp` — partly existing: identity-v1 declares `assignedApp`, `hasRole`, `roleGrantsAccessTo`; NEW: `protectedByApp`.
- Emitters (repository, classes, where the key is read):
  - anchor: `keycloak-agent` — Client, IdentityProvider; the client id.
  - anchor: `okta-agent` — App (IdentityApp); the application id.
  - reference: `container-manager-mcp` — Deployment, Ingress; the application id in the workload label or annotation.
  - reference: `microsoft-agent` — Account (application registration); the application (client) id.
  - reference: `portainer-agent` — Stack; the application id in the stack environment label.
- Closure order: (1) PK-SDK-2 adds the `workload-identity-link` contract entry (`SCION-SOURCE-INGEST-R926.18`); (2) every emitter above ships its packet `PK-C-<repo>`; (3) `PK-MED-2` declares `protectedByApp` over the key; (4) `PK-CAT-1` flips the steps above in `questions.md` to INFERRABLE with the grounding `owl property chain over hasLinkKey in link-keys-v1.ttl; emitters: <repos>` and updates the matching MISSING join in `universe.json` (kind `owl-rule`, endpoints the emitter classes).

### `cdc-table-link` — Table-to-stream link (`SCION-CDC-TABLE-R001`, rank 16)

- Closes MISSING steps: UC-Q2#6, UC-Q29#4.
- Filed: `SCION-SOURCE-INGEST-R926.19` in scion-sdk (3a7edf06); medulla: pending Claude. State: **partly**.
- Evidence: `kafka_mcp/ontology/kafka.ttl` declares `tracksTable` (range core:Table) and `kafka_mcp/kg_ingest.py::ingest_cdc_connectors` emits `cdcTracksTopic` and `usesReplicationSlot` edges only, so the table edge is declared but never emitted; `sql_mcp/kg_ingest.py` ids embed the connection label, so the target cannot be named from the Kafka side.
- Contract: key kind `table`, key `table:{database}.{schema}.{table}` — the key of the code-to-data contract (the same normalization); a topic uses `topic:{topic}`. Mode: anchor and reference.
- Core vocabulary: derived property `tracksTable` — existing in the connector: `kafka_mcp/ontology/kafka.ttl` declares `tracksTable` with range core:Table; dataplatform-v1 declares Table.
- Emitters (repository, classes, where the key is read):
  - anchor: `sql-mcp` — DatabaseTable; the logical table key (shared with the code-to-data contract).
  - reference: `kafka-mcp` — CdcConnector, Topic; the connector's `table.include.list` entries, one edge per table.
- Closure order: (1) PK-SDK-3 adds the `cdc-table-link` contract entry (`SCION-SOURCE-INGEST-R926.19`); (2) every emitter above ships its packet `PK-C-<repo>`; (3) `PK-MED-2` declares `tracksTable` over the key; (4) `PK-CAT-1` flips the steps above in `questions.md` to INFERRABLE with the grounding `owl property chain over hasLinkKey in link-keys-v1.ttl; emitters: <repos>` and updates the matching MISSING join in `universe.json` (kind `owl-rule`, endpoints the emitter classes).

### `meal-nutrition-link` — Recipe-to-nutrient link (`SCION-MEAL-NUTRITION-R001`, rank 17)

- Closes MISSING steps: UC-Q7#3, UC-Q7#4, UC-Q17#1, UC-Q17#2.
- Filed: `SCION-SOURCE-INGEST-R926.20` in scion-sdk (3a7edf06); medulla: pending Claude. State: **partly**.
- Evidence: `wger_agent` declares MealEntry under core:MealPlanEntry, NutritionTarget under core:Goal and Ingredient under core:Food; the `mealie_mcp` pack declares Ingredient, MealPlan and others with no `rdfs:subClassOf` to a core class, so the recipe side has no core mapping.
- Contract: key kind `nutrient`, key `nutrient:{name}` — the nutrition-v1 nutrient name, lower-case, spaces replaced by hyphens (protein, vitamin-d, sodium). Mode: peer identity (every side declares `hasLinkKey`).
- Core vocabulary: derived property `requiresNutrient` — existing: nutrition-v1 declares `requirementForNutrient` and the chain `requiresNutrient`; the gap is that the recipe connector declares no core mapping.
- Emitters (repository, classes, where the key is read):
  - peer: `mealie-mcp` — MealPlan, Ingredient (Recipe nutrition); the recipe nutrition block keys.
  - peer: `wger-agent` — MealEntry, DailyNutrientSummary, NutritionTarget; the nutrient profile keys.
- Closure order: (1) PK-SDK-3 adds the `meal-nutrition-link` contract entry (`SCION-SOURCE-INGEST-R926.20`); (2) every emitter above ships its packet `PK-C-<repo>`; (3) `PK-MED-2` declares `requiresNutrient` over the key; (4) `PK-CAT-1` flips the steps above in `questions.md` to INFERRABLE with the grounding `owl property chain over hasLinkKey in link-keys-v1.ttl; emitters: <repos>` and updates the matching MISSING join in `universe.json` (kind `owl-rule`, endpoints the emitter classes).

### Data families and the venue

#### `broadband` — `CONN-COMMUNITY-DATA-R004` (townsquare-connector)

- State: **open**. Used by: UC-Q9.
- Evidence: No operation, source or class for broadband on main; the brief marks the surface blocked at verification time.
- Filed: `CONN-TOWNSQUARE-CONNECTOR-R006` (625ebad).
- Closure work: `PK-D-townsquare-connector` implements the filed row (operations or vectors, contract steps with declared refusals, source declarations, ontology class), then `PK-CAT-1` flips the entry in UC-Q9 (or its question) and `universe.json` (the family's MISSING join) to EXISTS with the file and function as grounding.

#### `census-community` — `CONN-COMMUNITY-DATA-R001` (townsquare-connector)

- State: **closed**. Used by: UC-Q9.
- Evidence: `townsquare_connector/api_client.py::CensusApi.acs5_data` (ACS 5-year data by geography through the `get` and `for` parameters) and `acs5_variables`; `connector_sources.py` declares `census_census_data` (record type `CensusData`) and `townsquare_connector/ontology/townsquare.ttl` declares `CensusData` with its region join properties. Decennial tables are not served; UC-Q9 needs demand and workforce, which the 5-year survey carries. Note: the operation text says the key refusal is unverified end to end.
- Closure work: none. `PK-CAT-1` marks the `census-community` entry of UC-Q9 closed in the question text and `universe.json` J089, citing the file and function above.

#### `crime-incidents` — `CONN-COMMUNITY-DATA-R002` (townsquare-connector)

- State: **open**. Used by: UC-Q9.
- Evidence: No operation, source or class for incidents on main; the connector brief marks the surface blocked or dead at verification time.
- Filed: `CONN-TOWNSQUARE-CONNECTOR-R004` (625ebad).
- Closure work: `PK-D-townsquare-connector` implements the filed row (operations or vectors, contract steps with declared refusals, source declarations, ontology class), then `PK-CAT-1` flips the entry in UC-Q9 (or its question) and `universe.json` (the family's MISSING join) to EXISTS with the file and function as grounding.

#### `elevation-lidar` — `CONN-STRATIGRAPH-R002` (stratigraph-connector)

- State: **open**. Used by: UC-Q9.
- Evidence: `stratigraph_connector/api_client.py` serves Macrostrat units and columns and the MRDS deposit feature only; no elevation or lidar operation (brief: blocked or pending).
- Filed: `CONN-STRATIGRAPH-CONNECTOR-R005` (93273bd).
- Closure work: `PK-D-stratigraph-connector` implements the filed row (operations or vectors, contract steps with declared refusals, source declarations, ontology class), then `PK-CAT-1` flips the entry in UC-Q9 (or its question) and `universe.json` (the family's MISSING join) to EXISTS with the file and function as grounding.

#### `environmental-sites` — `CONN-INFRA-SITES-R004` (utilityline-connector)

- State: **open**. Used by: UC-Q9.
- Evidence: No operation or class for cleanup sites or permitted facilities on main (brief: blocked or pending).
- Filed: `CONN-UTILITYLINE-CONNECTOR-R007` (accaeba).
- Closure work: `PK-D-utilityline-connector` implements the filed row (operations or vectors, contract steps with declared refusals, source declarations, ontology class), then `PK-CAT-1` flips the entry in UC-Q9 (or its question) and `universe.json` (the family's MISSING join) to EXISTS with the file and function as grounding.

#### `firmware-toolchain` — `CONN-FIRMWRIGHT-R001` (firmwright-connector)

- State: **partly**. Used by: UC-Q8, UC-Q22, UC-Q24, UC-Q28.
- Evidence: `firmwright_connector/api_client.py` serves `compile_sketch`, `board_list`, `board_listall` and `upload_sketch` for one toolchain; no test-run vector and no second toolchain.
- Filed: `CONN-FIRMWRIGHT-CONNECTOR-R004` (8060ad8).
- Closure work: `PK-D-firmwright-connector` implements the filed row (operations or vectors, contract steps with declared refusals, source declarations, ontology class), then `PK-CAT-1` flips the entry in UC-Q9 (or its question) and `universe.json` (the family's MISSING join) to EXISTS with the file and function as grounding.

#### `flood-hazard` — `CONN-BREAKWATER-R001` (breakwater-connector)

- State: **partly**. Used by: UC-Q9.
- Evidence: `FemaNfhlApi.flood_boundary_query` (flood hazard polygons) and `bfe_query` (base flood elevations), and the USGS gauge operations `instantaneous_values`, `daily_values`, `continuous_items` and `monitoring_locations` are on main in `breakwater_connector/api_client.py`; storm-surge output and rainfall frequency have no operation (brief: pending sources).
- Filed: `CONN-BREAKWATER-CONNECTOR-R004` (44351c7).
- Closure work: `PK-D-breakwater-connector` implements the filed row (operations or vectors, contract steps with declared refusals, source declarations, ontology class), then `PK-CAT-1` flips the entry in UC-Q9 (or its question) and `universe.json` (the family's MISSING join) to EXISTS with the file and function as grounding.

#### `groundwater` — `CONN-INFRA-SITES-R002` (utilityline-connector)

- State: **partly**. Used by: UC-Q9.
- Evidence: `UsgsGwApi.groundwater_continuous`, `latest_groundwater`, `groundwater_peaks` and `monitoring_wells` serve groundwater levels; water district boundaries have no operation.
- Filed: `CONN-UTILITYLINE-CONNECTOR-R005` (accaeba).
- Closure work: `PK-D-utilityline-connector` implements the filed row (operations or vectors, contract steps with declared refusals, source declarations, ontology class), then `PK-CAT-1` flips the entry in UC-Q9 (or its question) and `universe.json` (the family's MISSING join) to EXISTS with the file and function as grounding.

#### `living-city-render` — `ARBORA-LIVING-CITY-R001` (arbora)

- State: **open**. Used by: UC-Q9.
- Evidence: No served venue operation: `arbora/world/queries.py` serves `world.bbox`, `world.nearby`, `world.track`, `world.timeline`, `world.layers.rollup` and `world.entity.resolve` over the geospatial model only; the city engine (arbora-city) holds the render and simulation specs, not a land-plan source.
- Filed: `ARBORA-WORLD-R009` (1a8dd185, not pushed).
- Closure work: `PK-D-arbora` implements the filed row (operations or vectors, contract steps with declared refusals, source declarations, ontology class), then `PK-CAT-1` flips the entry in UC-Q9 (or its question) and `universe.json` (the family's MISSING join) to EXISTS with the file and function as grounding.

#### `oil-gas-wells` — `CONN-INFRA-SITES-R003` (utilityline-connector)

- State: **open**. Used by: UC-Q9.
- Evidence: No operation or class for wells or pipelines on main (brief: blocked or pending).
- Filed: `CONN-UTILITYLINE-CONNECTOR-R006` (accaeba).
- Closure work: `PK-D-utilityline-connector` implements the filed row (operations or vectors, contract steps with declared refusals, source declarations, ontology class), then `PK-CAT-1` flips the entry in UC-Q9 (or its question) and `universe.json` (the family's MISSING join) to EXISTS with the file and function as grounding.

#### `parcel-records` — `CONN-LAND-RECORDS-R001` (deedline-connector)

- State: **partly**. Used by: UC-Q9.
- Evidence: `deedline_connector/api_client.py` serves `SocrataApi.dataset_rows`, `soda3_query` and `ArcgisApi.feature_query`, which reach any county or city parcel dataset or layer; `deedline_connector/ontology/deedline.ttl` declares `parcelRecords`, `parcelGeometry` and `appraisalRoll`. No source declares a typed parcel record and no jurisdiction table exists (`connector_sources.py` holds only `SocrataDataset`, `SocrataCatalogHit` and `ArcgisFeature`).
- Filed: `CONN-DEEDLINE-CONNECTOR-R004` (7b29c6b).
- Closure work: `PK-D-deedline-connector` implements the filed row (operations or vectors, contract steps with declared refusals, source declarations, ontology class), then `PK-CAT-1` flips the entry in UC-Q9 (or its question) and `universe.json` (the family's MISSING join) to EXISTS with the file and function as grounding.

#### `pcb-fabrication` — `CONN-TRACEWRIGHT-R001` (tracewright-connector)

- State: **open**. Used by: UC-Q8, UC-Q28.
- Evidence: `tracewright_connector/api_client.py` serves ERC, DRC, netlist, BOM, Gerber, drill, position, STEP and glTF vectors; no fabrication check or quote vector exists.
- Filed: `CONN-TRACEWRIGHT-CONNECTOR-R004` (7ad680a).
- Closure work: `PK-D-tracewright-connector` implements the filed row (operations or vectors, contract steps with declared refusals, source declarations, ontology class), then `PK-CAT-1` flips the entry in UC-Q9 (or its question) and `universe.json` (the family's MISSING join) to EXISTS with the file and function as grounding.

#### `permits-comparables` — `CONN-LAND-RECORDS-R003` (deedline-connector)

- State: **partly**. Used by: UC-Q9.
- Evidence: `SocrataApi.dataset_rows` reaches permit and sale datasets and the ontology declares `permitRecords` and `salesComparable`; `connector_sources.py` holds no permit or sale source.
- Filed: `CONN-DEEDLINE-CONNECTOR-R006` (7b29c6b).
- Closure work: `PK-D-deedline-connector` implements the filed row (operations or vectors, contract steps with declared refusals, source declarations, ontology class), then `PK-CAT-1` flips the entry in UC-Q9 (or its question) and `universe.json` (the family's MISSING join) to EXISTS with the file and function as grounding.

#### `power-grid` — `CONN-INFRA-SITES-R001` (utilityline-connector)

- State: **partly**. Used by: UC-Q9.
- Evidence: `EiaApi.electricity_retail_sales`, `rto_fuel_fossil_generation`, `natural_gas_storage` and `sector_facets` serve grid-level series; the interconnection queue and utility service areas have no operation (brief: blocked or pending).
- Filed: `CONN-UTILITYLINE-CONNECTOR-R004` (accaeba).
- Closure work: `PK-D-utilityline-connector` implements the filed row (operations or vectors, contract steps with declared refusals, source declarations, ontology class), then `PK-CAT-1` flips the entry in UC-Q9 (or its question) and `universe.json` (the family's MISSING join) to EXISTS with the file and function as grounding.

#### `protected-species` — `CONN-FIELDGUIDE-R001` (fieldguide-connector)

- State: **open**. Used by: UC-Q9.
- Evidence: `GbifSpeciesApi.species_search` takes only `query`, `limit` and `offset` and `GbifOccurrenceApi.occurrence_search` only `limit` and `offset`; no operation filters by threat status, returns a range or a month histogram. The brief summary claims protected ranges, but no code serves them.
- Filed: `CONN-FIELDGUIDE-CONNECTOR-R004` (5256733).
- Closure work: `PK-D-fieldguide-connector` implements the filed row (operations or vectors, contract steps with declared refusals, source declarations, ontology class), then `PK-CAT-1` flips the entry in UC-Q9 (or its question) and `universe.json` (the family's MISSING join) to EXISTS with the file and function as grounding.

#### `school-districts` — `CONN-COMMUNITY-DATA-R003` (townsquare-connector)

- State: **open**. Used by: UC-Q9.
- Evidence: No operation, source or class for school districts on main; the brief marks the surface blocked or dead at verification time.
- Filed: `CONN-TOWNSQUARE-CONNECTOR-R005` (625ebad).
- Closure work: `PK-D-townsquare-connector` implements the filed row (operations or vectors, contract steps with declared refusals, source declarations, ontology class), then `PK-CAT-1` flips the entry in UC-Q9 (or its question) and `universe.json` (the family's MISSING join) to EXISTS with the file and function as grounding.

#### `soils` — `CONN-STRATIGRAPH-R001` (stratigraph-connector)

- State: **open**. Used by: UC-Q9.
- Evidence: No soil operation on main (brief: blocked or pending).
- Filed: `CONN-STRATIGRAPH-CONNECTOR-R004` (93273bd).
- Closure work: `PK-D-stratigraph-connector` implements the filed row (operations or vectors, contract steps with declared refusals, source declarations, ontology class), then `PK-CAT-1` flips the entry in UC-Q9 (or its question) and `universe.json` (the family's MISSING join) to EXISTS with the file and function as grounding.

#### `storm-tracks` — `CONN-BREAKWATER-R002` (breakwater-connector)

- State: **open**. Used by: UC-Q9.
- Evidence: `NhcApi.current_storms` (`breakwater_connector/api_client.py:406`) serves active storms only; no history or inland penetration operation.
- Filed: `CONN-BREAKWATER-CONNECTOR-R005` (44351c7).
- Closure work: `PK-D-breakwater-connector` implements the filed row (operations or vectors, contract steps with declared refusals, source declarations, ontology class), then `PK-CAT-1` flips the entry in UC-Q9 (or its question) and `universe.json` (the family's MISSING join) to EXISTS with the file and function as grounding.

#### `traffic-planning` — `CONN-TRANSIT-MOBILITY-MCP-R006` (transit-mobility-mcp)

- State: **open**. Used by: UC-Q9, UC-Q26.
- Evidence: `transit_mobility_mcp/api_client.py` serves `get_station_information` and `get_station_status` (bikeshare feeds) only; `SOURCES = ()` by CONN-TRANSIT-MOBILITY-MCP-R002.
- Filed: `CONN-TRANSIT-MOBILITY-MCP-R006` (d0f8193).
- Closure work: `PK-D-transit-mobility-mcp` implements the filed row (operations or vectors, contract steps with declared refusals, source declarations, ontology class), then `PK-CAT-1` flips the entry in UC-Q9 (or its question) and `universe.json` (the family's MISSING join) to EXISTS with the file and function as grounding.

#### `wetlands` — `CONN-STRATIGRAPH-R003` (stratigraph-connector)

- State: **open**. Used by: UC-Q9.
- Evidence: No wetland operation on main (brief: blocked or pending).
- Filed: `CONN-STRATIGRAPH-CONNECTOR-R006` (93273bd).
- Closure work: `PK-D-stratigraph-connector` implements the filed row (operations or vectors, contract steps with declared refusals, source declarations, ontology class), then `PK-CAT-1` flips the entry in UC-Q9 (or its question) and `universe.json` (the family's MISSING join) to EXISTS with the file and function as grounding.

#### `zoning-land-use` — `CONN-LAND-RECORDS-R002` (deedline-connector)

- State: **partly**. Used by: UC-Q9.
- Evidence: `ArcgisApi.feature_query` reaches any zoning layer and the ontology declares `zoningDistrict` (range core:Region); `connector_sources.py` holds no zoning source, so no designation or permitted-use field is mapped.
- Filed: `CONN-DEEDLINE-CONNECTOR-R005` (7b29c6b).
- Closure work: `PK-D-deedline-connector` implements the filed row (operations or vectors, contract steps with declared refusals, source declarations, ontology class), then `PK-CAT-1` flips the entry in UC-Q9 (or its question) and `universe.json` (the family's MISSING join) to EXISTS with the file and function as grounding.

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

### M-4 `customer-commitment-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.8`)

**Commitment-to-service link: derive `coversService` over the shared `service` key.** Stage: ontology and query. The engine must declare `coversService` (domain: CustomerContract; range: infra:Service) as a property chain over `hasLinkKey` and the reference relationship `commitsService`. Core vocabulary state: existing: commercial-v1 declares `coversService`, `contractCustomer`, `opportunityCustomer` and `affectsService`; the gap is the emission, not the vocabulary. The row adds a shape that requires the key node id to match `linkkey:customer-commitment-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (servicenow-api, leanix-agent) and the reference sources (salesforce-agent, twenty-mcp, atlassian-agent, nextcloud-agent, bellwether-mcp) emit. Trigger: When a query asks for `coversService` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_customer_commitment.rs::customer_commitment_chain_joins_both_sides` (planned).

### M-5 `code-data-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.9`)

**Code-to-data link: derive `readsData` over the shared `table` key.** Stage: ontology and query. The engine must declare `readsData` (domain: CodeSymbol; range: Table, Topic or Collection) as a property chain over `hasLinkKey` and the reference relationship `readsData`. Core vocabulary state: NEW: dataplatform-v1 has `readsDataset`/`writesDataset` for transformation runs only; no core property links a code symbol to data. The row adds a shape that requires the key node id to match `linkkey:code-data-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (sql-mcp, vector-mcp, data-science-mcp) and the reference sources (medulla repository index (not a connector)) emit. Trigger: When a query asks for `readsData` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_code_data.rs::code_data_chain_joins_both_sides` (planned).

### M-6 `network-edge-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.10`)

**Network edge link: derive `sameHostname` over the shared `hostname` key.** Stage: ontology and query. The engine must declare `sameHostname` (domain: ProxyRoute, DnsRecord, DNSRewrite, Tunnel; range: the same) as a property chain over `hasLinkKey` and the reference relationship `hasLinkKey`. Core vocabulary state: existing: infrastructure-v1 declares `routesTo`, `resolvesDNSFor`, `managesDNSFor`, `servesEndpoint`; NEW: the symmetric derived `sameHostname`. The row adds a shape that requires the key node id to match `linkkey:network-edge-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (caddy-mcp, cloudflare-mcp, technitium-dns-mcp, adguard-home-agent, tunnel-manager) and the reference sources (none) emit. Trigger: When a query asks for `sameHostname` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_network_edge.rs::network_edge_chain_joins_both_sides` (planned).

### M-7 `process-instance-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.11`)

**Process-to-instance link: derive `loadsProcess` over the shared `process` key.** Stage: ontology and query. The engine must declare `loadsProcess` (domain: CalendarEvent or Application; range: ProcessModel) as a property chain over `hasLinkKey` and the reference relationship `loadsProcess`. Core vocabulary state: partly existing: process_intelligence-v1 declares `instanceOfProcessModel` (ProcessInstance to ProcessModelVersion); NEW: `loadsProcess`. The row adds a shape that requires the key node id to match `linkkey:process-instance-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (camunda-mcp, archimate-mcp) and the reference sources (leanix-agent, microsoft-agent, nextcloud-agent) emit. Trigger: When a query asks for `loadsProcess` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_process_instance.rs::process_instance_chain_joins_both_sides` (planned).

### M-8 `control-evidence-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.12`)

**Control-to-evidence link: derive `evidencesControl` over the shared `control` key.** Stage: ontology and query. The engine must declare `evidencesControl` (domain: Incident, ComplianceIssue, Inventory or Asset; range: SecurityControl) as a property chain over `hasLinkKey` and the reference relationship `evidencesControl`. Core vocabulary state: partly existing: government-v1 declares `implementsControl`, `assessmentCovers`, `mitigatesRisk`; NEW: `evidencesControl`. The row adds a shape that requires the key node id to match `linkkey:control-evidence-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (ciso-assistant-api) and the reference sources (onetrust-api, global-law-connector, servicenow-api) emit. Trigger: When a query asks for `evidencesControl` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_control_evidence.rs::control_evidence_chain_joins_both_sides` (planned).

### M-9 `identity-alias-links` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.13`)

**Identity alias emission: derive `aliasOf` over the shared `person` key.** Stage: ontology and query. The engine must declare `aliasOf` (domain: Person, IdentityUser; range: Person) as a property chain over `hasLinkKey` and the reference relationship `aliasOf`. Core vocabulary state: existing: core-foundation-v1 and identity-links-v1 declare `:aliasOf` (the latter entails owl:sameAs and is attached per tenant only); no connector emits it. The row adds a shape that requires the key node id to match `linkkey:identity-alias-links:` plus the normalized key, and one authority seed per class that the anchor and peer sources (microsoft-agent, keycloak-agent, github-agent, nextcloud-agent, immich-api, gramps-mcp) and the reference sources (none) emit. Trigger: When a query asks for `aliasOf` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_identity_alias.rs::identity_alias_chain_joins_both_sides` (planned).

### M-10 `secret-repo-reference` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.14`)

**Secret-to-repository reference: derive `securesRepository` over the shared `repository` key.** Stage: ontology and query. The engine must declare `securesRepository` (domain: Credential or Alert; range: Repository) as a property chain over `hasLinkKey` and the reference relationship `securesRepository`. Core vocabulary state: partly existing: software-v1 declares Repository and hr-v1 Credential; NEW: `securesRepository`. The row adds a shape that requires the key node id to match `linkkey:secret-repo-reference:` plus the normalized key, and one authority seed per class that the anchor and peer sources (github-agent) and the reference sources (lgtm-mcp, openbao-mcp, vaultwarden-mcp) emit. Trigger: When a query asks for `securesRepository` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_secret_repo.rs::secret_repo_chain_joins_both_sides` (planned).

### M-11 `media-library-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.15`)

**Media-item link: derive `sameMediaItem` over the shared `media` key.** Stage: ontology and query. The engine must declare `sameMediaItem` (domain: MediaItem; range: MediaItem) as a property chain over `hasLinkKey` and the reference relationship `hasLinkKey`. Core vocabulary state: existing: media-v1 declares `inLibrary`, `transfersMedia`, `requestsMedia`; NEW: the symmetric derived `sameMediaItem`. The row adds a shape that requires the key node id to match `linkkey:media-library-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (jellyfin-mcp, audiobookshelf-mcp, immich-api, nextcloud-agent, media-downloader, hdhomerun-mcp, owncast-agent, rom-manager) and the reference sources (none) emit. Trigger: When a query asks for `sameMediaItem` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_media_library.rs::media_library_chain_joins_both_sides` (planned).

### M-12 `robot-device-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.16`)

**Robot-device link: derive `sameDevice` over the shared `device` key.** Stage: ontology and query. The engine must declare `sameDevice` (domain: Device, Controller; range: the same) as a property chain over `hasLinkKey` and the reference relationship `hasLinkKey`. Core vocabulary state: NEW: medulla core declares no robot, controller or mission class (`machine-v1` covers servers only); a robotics vocabulary row is a prerequisite on the medulla side. The row adds a shape that requires the key node id to match `linkkey:robot-device-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (home-assistant-agent, firmwright-connector) and the reference sources (none) emit. Trigger: When a query asks for `sameDevice` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_robot_device.rs::robot_device_chain_joins_both_sides` (planned).

### M-13 `source-citation-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.17`)

**Citation-to-capture link: derive `citesCapture` over the shared `url` key.** Stage: ontology and query. The engine must declare `citesCapture` (domain: Citation, SearchHit or Source; range: WebCapture) as a property chain over `hasLinkKey` and the reference relationship `citesCapture`. Core vocabulary state: partly existing: retrieval-v1 declares Citation and WebCapture and documentation-v1 `hasArchiveResult`; NEW: `citesCapture`. The row adds a shape that requires the key node id to match `linkkey:source-citation-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (webarchiver, archivebox-api) and the reference sources (gramps-mcp, lucerna-mcp, pulselink-mcp) emit. Trigger: When a query asks for `citesCapture` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_source_citation.rs::source_citation_chain_joins_both_sides` (planned).

### M-14 `workload-identity-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.18`)

**Identity-to-workload link: derive `protectedByApp` over the shared `app` key.** Stage: ontology and query. The engine must declare `protectedByApp` (domain: Deployment, Stack, ProxyRoute or Account; range: App (identity-provider application)) as a property chain over `hasLinkKey` and the reference relationship `protectedByApp`. Core vocabulary state: partly existing: identity-v1 declares `assignedApp`, `hasRole`, `roleGrantsAccessTo`; NEW: `protectedByApp`. The row adds a shape that requires the key node id to match `linkkey:workload-identity-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (keycloak-agent, okta-agent) and the reference sources (container-manager-mcp, microsoft-agent, portainer-agent) emit. Trigger: When a query asks for `protectedByApp` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_workload_identity.rs::workload_identity_chain_joins_both_sides` (planned).

### M-15 `cdc-table-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.19`)

**Table-to-stream link: derive `tracksTable` over the shared `table` key.** Stage: ontology and query. The engine must declare `tracksTable` (domain: CdcConnector; range: Table) as a property chain over `hasLinkKey` and the reference relationship `tracksTable`. Core vocabulary state: existing in the connector: `kafka_mcp/ontology/kafka.ttl` declares `tracksTable` with range core:Table; dataplatform-v1 declares Table. The row adds a shape that requires the key node id to match `linkkey:cdc-table-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (sql-mcp) and the reference sources (kafka-mcp) emit. Trigger: When a query asks for `tracksTable` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_cdc_table.rs::cdc_table_chain_joins_both_sides` (planned).

### M-16 `meal-nutrition-link` (packet PK-MED-2; seam to `SCION-SOURCE-INGEST-R926.20`)

**Recipe-to-nutrient link: derive `requiresNutrient` over the shared `nutrient` key.** Stage: ontology and query. The engine must declare `requiresNutrient` (domain: Person or MealPlanEntry; range: Nutrient) as a property chain over `hasLinkKey` and the reference relationship `hasLinkKey`. Core vocabulary state: existing: nutrition-v1 declares `requirementForNutrient` and the chain `requiresNutrient`; the gap is that the recipe connector declares no core mapping. The row adds a shape that requires the key node id to match `linkkey:meal-nutrition-link:` plus the normalized key, and one authority seed per class that the anchor and peer sources (mealie-mcp, wger-agent) and the reference sources (none) emit. Trigger: When a query asks for `requiresNutrient` over one connected anchor side and one connected reference side. Outcome: The query returns the joined records with the source of each side. Refuses: none (an unconnected side abstains with `Unconnected` per the source-authority rows). Caller chain: served `Method::Uql` → the virtual-graph source selection → `crates/medulla-core/ontology/link-keys-v1.ttl` (planned). Shape: the property declaration and chain axiom in `link-keys-v1.ttl`, its shape in `link-keys-v1.shapes.ttl`, one authority seed per class, one virtual-mapping fixture pair in `crates/medulla-rdf/tests/fixtures/` (all planned). Depends: the link-keys foundation row (PK-MED-1), the seam contract naming SCION-SOURCE-INGEST-R926 (cross-repo seam: the contract names both rows). Bound test: `crates/medulla-rdf/tests/link_keys_meal_nutrition.rs::meal_nutrition_chain_joins_both_sides` (planned).

### M-17 robotics vocabulary (packet PK-MED-3)

**Robotics vocabulary.** Stage: ontology. The engine must declare `Robot`, `Controller` and `Mission` classes with `controlledBy`, `reportsTelemetryFor` and `performsMission` properties in a new module. `machine-v1.ttl` covers servers and holds no robot class. Trigger: When a connector declares a robot device class under the module. Outcome: The class has a core parent. Refuses: ONTOLOGY_ORPHAN. Caller chain: connector pack load → the catalog orphan check. Shape: `crates/medulla-core/ontology/robotics-v1.ttl` and shapes (planned). Depends: none. Bound test: `crates/medulla-core/tests/robotics_module.rs::robot_classes_resolve` (planned).

### M-18 land-development and community vocabulary (packet PK-MED-4)

**Land-development and community vocabulary.** Stage: ontology and source authority. The engine must declare `Parcel`, `ZoningDistrict`, `BuildingPermit`, `SaleComparable`, `SoilMapUnit`, `ElevationSurface`, `WetlandFeature`, `ProtectedSpeciesRange`, `FloodHazardZone`, `StormTrackPoint`, `CrimeIncident`, `SchoolDistrict`, `BroadbandServiceArea`, `CensusStatistic`, `EnvironmentalSite`, `RegulatedWell`, `PowerGridAsset`, `WaterDistrict` and `TrafficCount` with their authority seeds. Today `core_catalog.json` in the SDK holds no parcel, zoning, permit or well class; the data-family rows map onto generic parents (`core:Feature`, `core:Region`, `core:Document`, `core:Place`, `core:Observation`). Trigger: When a data-family connector declares its record class. Outcome: The class has a typed core parent and an authority row. Refuses: ONTOLOGY_ORPHAN. Caller chain: connector pack load → the catalog orphan check; served `Method::SourceCoverage`. Shape: `crates/medulla-core/ontology/land_development-v1.ttl` and shapes (planned). Depends: none. Bound test: `crates/medulla-core/tests/land_development_module.rs::classes_resolve_with_authority_rows` (planned).

## Routing parts not filed here

`living-city-render` splits across three owners by the ecosystem boundary matrix. `ARBORA-WORLD-R009` is the served-operation part. Two parts remain to be filed by Claude: (a) in arbora-city, a `CITY-` row for a land-plan `CitySource` mapping (the engine renders the envelope; the host reads only through arbora); (b) in medulla, a decision row that re-ranks the plan phases after each venue event (Decide point; arbora and the city hold no ranking). They are listed as `PK-CITY-1` and `PK-MED-5` and the arbora packet depends on both.

## Known catalogue discrepancies

- UC-Q9 hops 31, 32, 35 and 37 reference `customer-commitment-link` and `incident-timeline-link`, but UC-Q9's `missing` list omits both names; the ranked counts (8 and 12) therefore exclude UC-Q9. The ledger counts steps from the hops; the gap-rows counts stay as published until the owner decides to widen the `missing` list.
- The gap-rows owner column keeps the provisional names (the coverage test pins them); the built names are in the table above.

## Delivery packets

Each packet is one repository. Size: S under one day of work, M one to three, L more; a packet lands on its own with its gates green. Connector packets depend on the scion-sdk release that carries `PK-SDK-1`.

| Packet | Repository | Depends on | Size | Work |
|---|---|---|---|---|
| `PK-SDK-1` | scion-sdk | none | L | R926.1 registry and normalizers, R926.2 core property catalog, R926.3 `EdgeSpec` contract and `_edge` wiring, R926.4 certification, R926.21 hot-path proof |
| `PK-SDK-2` | scion-sdk | PK-SDK-1 | M | contract entries, key normalizers and fixture pairs for `incident-timeline-link`, `service-slo-link`, `workload-inventory-link`, `customer-commitment-link`, `network-edge-link`, `process-instance-link`, `control-evidence-link`, `secret-repo-reference`, `workload-identity-link` |
| `PK-SDK-3` | scion-sdk | PK-SDK-1 | M | contract entries, key normalizers and fixture pairs for `code-data-link`, `cdc-table-link`, `identity-alias-links`, `media-library-link`, `source-citation-link`, `meal-nutrition-link`, `robot-device-link` |
| `PK-MED-1` | medulla | none | M | the `link-keys-v1` module: `LinkKey`, `hasLinkKey`, key shape; files on the release line by Claude |
| `PK-MED-2` | medulla | PK-MED-1, PK-SDK-2, PK-SDK-3 | L | the 16 per-contract derived properties with chain axioms, shapes, authority seeds and fixtures |
| `PK-MED-3` | medulla | none | M | robotics vocabulary (prerequisite of `robot-device-link`) |
| `PK-MED-4` | medulla | none | M | land-development and community vocabulary for the UC-Q9 data families |
| `PK-C-adguard-home-agent` | adguard-home-agent | PK-SDK-1, PK-SDK-2 | S | link emission for `network-edge-link` |
| `PK-C-ansible-tower-mcp` | ansible-tower-mcp | PK-SDK-1, PK-SDK-2 | S | link emission for `workload-inventory-link` |
| `PK-C-archimate-mcp` | archimate-mcp | PK-SDK-1, PK-SDK-2 | S | link emission for `process-instance-link` |
| `PK-C-archivebox-api` | archivebox-api | PK-SDK-1, PK-SDK-3 | S | link emission for `source-citation-link` |
| `PK-C-atlassian-agent` | atlassian-agent | PK-SDK-1, PK-SDK-2 | S | link emission for `customer-commitment-link` |
| `PK-C-audiobookshelf-mcp` | audiobookshelf-mcp | PK-SDK-1, PK-SDK-3 | S | link emission for `media-library-link` |
| `PK-C-bellwether-mcp` | bellwether-mcp | PK-SDK-1, PK-SDK-2 | S | link emission for `customer-commitment-link` |
| `PK-C-caddy-mcp` | caddy-mcp | PK-SDK-1, PK-SDK-2 | S | link emission for `network-edge-link` |
| `PK-C-camunda-mcp` | camunda-mcp | PK-SDK-1, PK-SDK-2 | S | link emission for `process-instance-link` |
| `PK-C-ciso-assistant-api` | ciso-assistant-api | PK-SDK-1, PK-SDK-2 | S | link emission for `control-evidence-link` |
| `PK-C-clarity-api` | clarity-api | PK-SDK-1, PK-SDK-2 | S | link emission for `service-slo-link` |
| `PK-C-cloudflare-mcp` | cloudflare-mcp | PK-SDK-1, PK-SDK-2 | S | link emission for `network-edge-link` |
| `PK-C-container-manager-mcp` | container-manager-mcp | PK-SDK-1, PK-SDK-2 | M | link emission for `service-slo-link`, `workload-identity-link`, `workload-inventory-link` |
| `PK-C-data-science-mcp` | data-science-mcp | PK-SDK-1, PK-SDK-3 | S | link emission for `code-data-link` |
| `PK-C-fan-manager` | fan-manager | PK-SDK-1, PK-SDK-2 | S | link emission for `workload-inventory-link` |
| `PK-C-firmwright-connector` | firmwright-connector | PK-SDK-1, PK-SDK-3 | S | link emission for `robot-device-link` |
| `PK-C-frigate-mcp` | frigate-mcp | PK-SDK-1, PK-SDK-2 | S | link emission for `workload-inventory-link` |
| `PK-C-github-agent` | github-agent | PK-SDK-1, PK-SDK-2, PK-SDK-3 | M | link emission for `identity-alias-links`, `secret-repo-reference` |
| `PK-C-global-law-connector` | global-law-connector | PK-SDK-1, PK-SDK-2 | S | link emission for `control-evidence-link` |
| `PK-C-grafana-mcp` | grafana-mcp | PK-SDK-1, PK-SDK-2 | S | link emission for `service-slo-link` |
| `PK-C-gramps-mcp` | gramps-mcp | PK-SDK-1, PK-SDK-3 | M | link emission for `identity-alias-links`, `source-citation-link` |
| `PK-C-hdhomerun-mcp` | hdhomerun-mcp | PK-SDK-1, PK-SDK-3 | S | link emission for `media-library-link` |
| `PK-C-home-assistant-agent` | home-assistant-agent | PK-SDK-1, PK-SDK-2, PK-SDK-3 | M | link emission for `robot-device-link`, `workload-inventory-link` |
| `PK-C-immich-api` | immich-api | PK-SDK-1, PK-SDK-3 | M | link emission for `identity-alias-links`, `media-library-link` |
| `PK-C-jellyfin-mcp` | jellyfin-mcp | PK-SDK-1, PK-SDK-3 | S | link emission for `media-library-link` |
| `PK-C-kafka-mcp` | kafka-mcp | PK-SDK-1, PK-SDK-3 | S | link emission for `cdc-table-link` |
| `PK-C-keycloak-agent` | keycloak-agent | PK-SDK-1, PK-SDK-2, PK-SDK-3 | M | link emission for `identity-alias-links`, `workload-identity-link` |
| `PK-C-langfuse-agent` | langfuse-agent | PK-SDK-1, PK-SDK-2 | S | link emission for `service-slo-link` |
| `PK-C-leanix-agent` | leanix-agent | PK-SDK-1, PK-SDK-2 | M | link emission for `customer-commitment-link`, `process-instance-link`, `service-slo-link` |
| `PK-C-lgtm-mcp` | lgtm-mcp | PK-SDK-1, PK-SDK-2 | S | link emission for `secret-repo-reference` |
| `PK-C-listmonk-api` | listmonk-api | PK-SDK-1, PK-SDK-2 | S | link emission for `incident-timeline-link` |
| `PK-C-lucerna-mcp` | lucerna-mcp | PK-SDK-1, PK-SDK-3 | S | link emission for `source-citation-link` |
| `PK-C-mattermost-mcp` | mattermost-mcp | PK-SDK-1, PK-SDK-2 | S | link emission for `incident-timeline-link` |
| `PK-C-mealie-mcp` | mealie-mcp | PK-SDK-1, PK-SDK-3 | S | link emission for `meal-nutrition-link` |
| `PK-C-media-downloader` | media-downloader | PK-SDK-1, PK-SDK-3 | S | link emission for `media-library-link` |
| `PK-C-microsoft-agent` | microsoft-agent | PK-SDK-1, PK-SDK-2, PK-SDK-3 | M | link emission for `identity-alias-links`, `incident-timeline-link`, `process-instance-link`, `workload-identity-link` |
| `PK-C-nextcloud-agent` | nextcloud-agent | PK-SDK-1, PK-SDK-2, PK-SDK-3 | M | link emission for `customer-commitment-link`, `identity-alias-links`, `media-library-link`, `process-instance-link` |
| `PK-C-objectstore-mcp` | objectstore-mcp | PK-SDK-1, PK-SDK-2 | S | link emission for `workload-inventory-link` |
| `PK-C-okta-agent` | okta-agent | PK-SDK-1, PK-SDK-2 | S | link emission for `workload-identity-link` |
| `PK-C-onetrust-api` | onetrust-api | PK-SDK-1, PK-SDK-2 | M | link emission for `control-evidence-link`, `incident-timeline-link` |
| `PK-C-openbao-mcp` | openbao-mcp | PK-SDK-1, PK-SDK-2 | S | link emission for `secret-repo-reference` |
| `PK-C-owncast-agent` | owncast-agent | PK-SDK-1, PK-SDK-3 | S | link emission for `media-library-link` |
| `PK-C-portainer-agent` | portainer-agent | PK-SDK-1, PK-SDK-2 | M | link emission for `workload-identity-link`, `workload-inventory-link` |
| `PK-C-pulselink-mcp` | pulselink-mcp | PK-SDK-1, PK-SDK-3 | S | link emission for `source-citation-link` |
| `PK-C-rom-manager` | rom-manager | PK-SDK-1, PK-SDK-3 | S | link emission for `media-library-link` |
| `PK-C-salesforce-agent` | salesforce-agent | PK-SDK-1, PK-SDK-2 | S | link emission for `customer-commitment-link` |
| `PK-C-servicenow-api` | servicenow-api | PK-SDK-1, PK-SDK-2 | M | link emission for `control-evidence-link`, `customer-commitment-link`, `incident-timeline-link`, `service-slo-link` |
| `PK-C-spark-mcp` | spark-mcp | PK-SDK-1, PK-SDK-2 | S | link emission for `workload-inventory-link` |
| `PK-C-sql-mcp` | sql-mcp | PK-SDK-1, PK-SDK-3 | M | link emission for `cdc-table-link`, `code-data-link` |
| `PK-C-systems-manager` | systems-manager | PK-SDK-1, PK-SDK-2 | S | link emission for `workload-inventory-link` |
| `PK-C-technitium-dns-mcp` | technitium-dns-mcp | PK-SDK-1, PK-SDK-2 | S | link emission for `network-edge-link` |
| `PK-C-tunnel-manager` | tunnel-manager | PK-SDK-1, PK-SDK-2 | S | link emission for `network-edge-link` |
| `PK-C-twenty-mcp` | twenty-mcp | PK-SDK-1, PK-SDK-2 | S | link emission for `customer-commitment-link` |
| `PK-C-uptime-kuma-agent` | uptime-kuma-agent | PK-SDK-1, PK-SDK-2 | S | link emission for `service-slo-link` |
| `PK-C-vaultwarden-mcp` | vaultwarden-mcp | PK-SDK-1, PK-SDK-2 | S | link emission for `secret-repo-reference` |
| `PK-C-vector-mcp` | vector-mcp | PK-SDK-1, PK-SDK-3 | S | link emission for `code-data-link` |
| `PK-C-webarchiver` | webarchiver | PK-SDK-1, PK-SDK-3 | S | link emission for `source-citation-link` |
| `PK-C-wger-agent` | wger-agent | PK-SDK-1, PK-SDK-3 | S | link emission for `meal-nutrition-link` |
| `PK-D-arbora` | arbora | PK-MED-5 (unfiled routing part), PK-CITY-1 (unfiled routing part) | L | rows `ARBORA-WORLD-R009` |
| `PK-D-breakwater-connector` | breakwater-connector | none | M | rows `CONN-BREAKWATER-CONNECTOR-R004`, `CONN-BREAKWATER-CONNECTOR-R005` |
| `PK-D-deedline-connector` | deedline-connector | none | M | rows `CONN-DEEDLINE-CONNECTOR-R004`, `CONN-DEEDLINE-CONNECTOR-R005`, `CONN-DEEDLINE-CONNECTOR-R006` |
| `PK-D-fieldguide-connector` | fieldguide-connector | none | S | rows `CONN-FIELDGUIDE-CONNECTOR-R004` |
| `PK-D-firmwright-connector` | firmwright-connector | none | M | rows `CONN-FIRMWRIGHT-CONNECTOR-R004` |
| `PK-D-stratigraph-connector` | stratigraph-connector | none | M | rows `CONN-STRATIGRAPH-CONNECTOR-R005`, `CONN-STRATIGRAPH-CONNECTOR-R004`, `CONN-STRATIGRAPH-CONNECTOR-R006` |
| `PK-D-townsquare-connector` | townsquare-connector | none | M | rows `CONN-TOWNSQUARE-CONNECTOR-R004`, `CONN-TOWNSQUARE-CONNECTOR-R005`, `CONN-TOWNSQUARE-CONNECTOR-R006` |
| `PK-D-tracewright-connector` | tracewright-connector | none | S | rows `CONN-TRACEWRIGHT-CONNECTOR-R004` |
| `PK-D-transit-mobility-mcp` | transit-mobility-mcp | none | S | rows `CONN-TRANSIT-MOBILITY-MCP-R006` |
| `PK-D-utilityline-connector` | utilityline-connector | none | L | rows `CONN-UTILITYLINE-CONNECTOR-R004`, `CONN-UTILITYLINE-CONNECTOR-R005`, `CONN-UTILITYLINE-CONNECTOR-R006`, `CONN-UTILITYLINE-CONNECTOR-R007` |
| `PK-CAT-1` | .github | each gap's emitters, SDK contract and medulla rows | M | flip the MISSING steps in `questions.md` and `universe.json` as each gap closes |
| `PK-MED-5` (unfiled routing part) | medulla | none | M | phase re-rank decision row for the land-plan venue |
| `PK-CITY-1` (unfiled routing part) | arbora-city | none | M | `CitySource` mapping for the land-plan venue |

### Connector emission packets

#### `PK-C-adguard-home-agent`

- `network-edge-link` (SCION-SOURCE-INGEST-R926.10), role **peer**, classes: AdGuardRewrite; key `hostname:{fqdn}` read from the rewrite domain; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameHostname`; closes 12 steps

#### `PK-C-ansible-tower-mcp`

- `workload-inventory-link` (SCION-SOURCE-INGEST-R926.7), role **peer**, classes: Host, Job; key `host:{fqdn}` read from the inventory host name; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameHost`; closes 19 steps

#### `PK-C-archimate-mcp`

- `process-instance-link` (SCION-SOURCE-INGEST-R926.11), role **anchor**, classes: ApplicationService, ApplicationLayerElement; key `process:{definition}` read from the model element name for the application key; relationship `loadsProcess`; property `rdfs:subPropertyOf core:loadsProcess`; closes 8 steps

#### `PK-C-archivebox-api`

- `source-citation-link` (SCION-SOURCE-INGEST-R926.17), role **anchor**, classes: WebSnapshot (ArchiveCrawl); key `url:{digest}` read from the snapshot URL; relationship `citesCapture`; property `rdfs:subPropertyOf core:citesCapture`; closes 10 steps

#### `PK-C-atlassian-agent`

- `customer-commitment-link` (SCION-SOURCE-INGEST-R926.8), role **reference**, classes: ConfluencePage; key `service:{name}` read from the service label on the commitment or runbook page; relationship `commitsService`; property `rdfs:subPropertyOf core:coversService`; closes 18 steps

#### `PK-C-audiobookshelf-mcp`

- `media-library-link` (SCION-SOURCE-INGEST-R926.15), role **peer**, classes: Library items (Book, Podcast); key `media:{digest}` read from item file digest or title key; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameMediaItem`; closes 13 steps

#### `PK-C-bellwether-mcp`

- `customer-commitment-link` (SCION-SOURCE-INGEST-R926.8), role **reference**, classes: MarketDataSyncRun (MacroPanel); key `service:{name}` read from the panel series the commitment prices against, keyed by series id; relationship `commitsService`; property `rdfs:subPropertyOf core:coversService`; closes 18 steps

#### `PK-C-caddy-mcp`

- `network-edge-link` (SCION-SOURCE-INGEST-R926.10), role **peer**, classes: Route, ReverseProxy, Upstream; key `hostname:{fqdn}` read from the route host matcher; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameHostname`; closes 12 steps

#### `PK-C-camunda-mcp`

- `process-instance-link` (SCION-SOURCE-INGEST-R926.11), role **anchor**, classes: ProcessDefinition, ProcessInstance; key `process:{definition}` read from the process definition key; relationship `loadsProcess`; property `rdfs:subPropertyOf core:loadsProcess`; closes 8 steps

#### `PK-C-ciso-assistant-api`

- `control-evidence-link` (SCION-SOURCE-INGEST-R926.12), role **anchor**, classes: Control, RiskAssessment, Audit; key `control:{framework}:{reference}` read from the control reference id and framework; relationship `evidencesControl`; property `rdfs:subPropertyOf core:evidencesControl`; closes 10 steps

#### `PK-C-clarity-api`

- `service-slo-link` (SCION-SOURCE-INGEST-R926.6), role **reference**, classes: ClarityProject, ClaritySession, BehaviorInsight; key `service:{name}` read from the project name or tag naming the service; relationship `observesService`; property `rdfs:subPropertyOf core:observesService`; closes 16 steps

#### `PK-C-cloudflare-mcp`

- `network-edge-link` (SCION-SOURCE-INGEST-R926.10), role **peer**, classes: CloudflareOperation (DNS and proxy records); key `hostname:{fqdn}` read from the record name; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameHostname`; closes 12 steps

#### `PK-C-container-manager-mcp`

- `service-slo-link` (SCION-SOURCE-INGEST-R926.6), role **anchor**, classes: Deployment, K8sService; key `service:{name}` read from the workload service name; relationship `observesService`; property `rdfs:subPropertyOf core:observesService`; closes 16 steps
- `workload-inventory-link` (SCION-SOURCE-INGEST-R926.7), role **peer**, classes: SwarmNode, K8sNode, Container; key `host:{fqdn}` read from the node host name; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameHost`; closes 19 steps
- `workload-identity-link` (SCION-SOURCE-INGEST-R926.18), role **reference**, classes: Deployment, Ingress; key `app:{client}` read from the application id in the workload label or annotation; relationship `protectedByApp`; property `rdfs:subPropertyOf core:protectedByApp`; closes 3 steps

#### `PK-C-data-science-mcp`

- `code-data-link` (SCION-SOURCE-INGEST-R926.9), role **anchor**, classes: Dataset; key `table:{database}.{schema}.{table}` read from the dataset name and store; relationship `readsData`; property `rdfs:subPropertyOf core:readsData`; closes 8 steps

#### `PK-C-fan-manager`

- `workload-inventory-link` (SCION-SOURCE-INGEST-R926.7), role **peer**, classes: ManagedHost; key `host:{fqdn}` read from the managed host name; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameHost`; closes 19 steps

#### `PK-C-firmwright-connector`

- `robot-device-link` (SCION-SOURCE-INGEST-R926.16), role **peer**, classes: BoardInventory (board_list result); key `device:{id}` read from the board serial number from `board_list`; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameDevice`; closes 3 steps

#### `PK-C-frigate-mcp`

- `workload-inventory-link` (SCION-SOURCE-INGEST-R926.7), role **peer**, classes: FrigateCamera, FrigateEvent; key `host:{fqdn}` read from the camera device hardware address or host; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameHost`; closes 19 steps

#### `PK-C-github-agent`

- `identity-alias-links` (SCION-SOURCE-INGEST-R926.13), role **peer**, classes: Person (user, author); key `person:{digest}` read from the public or verified commit email; relationship `aliasOf`; property `rdfs:subPropertyOf core:aliasOf`; closes 7 steps
- `secret-repo-reference` (SCION-SOURCE-INGEST-R926.14), role **anchor**, classes: Repository (PullRequest, CheckRun); key `repository:{host}/{owner}/{name}` read from the repository full name on the host; relationship `securesRepository`; property `rdfs:subPropertyOf core:securesRepository`; closes 5 steps

#### `PK-C-global-law-connector`

- `control-evidence-link` (SCION-SOURCE-INGEST-R926.12), role **reference**, classes: Provision, Citation (ReferenceTerm); key `control:{framework}:{reference}` read from the statute provision a control cites; relationship `evidencesControl`; property `rdfs:subPropertyOf core:evidencesControl`; closes 10 steps

#### `PK-C-grafana-mcp`

- `service-slo-link` (SCION-SOURCE-INGEST-R926.6), role **reference**, classes: Dashboard, Panel; key `service:{name}` read from the dashboard tag or folder naming the service; relationship `observesService`; property `rdfs:subPropertyOf core:observesService`; closes 16 steps

#### `PK-C-gramps-mcp`

- `identity-alias-links` (SCION-SOURCE-INGEST-R926.13), role **peer**, classes: Person; key `person:{digest}` read from an owner-approved contact email attribute; no email means no key; relationship `aliasOf`; property `rdfs:subPropertyOf core:aliasOf`; closes 7 steps
- `source-citation-link` (SCION-SOURCE-INGEST-R926.17), role **reference**, classes: Source (citation), MediaAsset; key `url:{digest}` read from the source URL or URI field; relationship `citesCapture`; property `rdfs:subPropertyOf core:citesCapture`; closes 10 steps

#### `PK-C-hdhomerun-mcp`

- `media-library-link` (SCION-SOURCE-INGEST-R926.15), role **peer**, classes: Recording, MediaItem; key `media:{digest}` read from the recording title key; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameMediaItem`; closes 13 steps

#### `PK-C-home-assistant-agent`

- `workload-inventory-link` (SCION-SOURCE-INGEST-R926.7), role **peer**, classes: Device, Area; key `host:{fqdn}` read from the device hardware address; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameHost`; closes 19 steps
- `robot-device-link` (SCION-SOURCE-INGEST-R926.16), role **peer**, classes: Device, SensorReading, Area; key `device:{id}` read from the device identifiers connection tuple (hardware address); relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameDevice`; closes 3 steps

#### `PK-C-immich-api`

- `identity-alias-links` (SCION-SOURCE-INGEST-R926.13), role **peer**, classes: ImmichPersonRecord, ImmichAsset; key `person:{digest}` read from the linked user email where present; relationship `aliasOf`; property `rdfs:subPropertyOf core:aliasOf`; closes 7 steps
- `media-library-link` (SCION-SOURCE-INGEST-R926.15), role **peer**, classes: ImmichAsset, ImmichLibrary; key `media:{digest}` read from the asset checksum; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameMediaItem`; closes 13 steps

#### `PK-C-jellyfin-mcp`

- `media-library-link` (SCION-SOURCE-INGEST-R926.15), role **peer**, classes: MediaLibrary items (MediaItem); key `media:{digest}` read from item provider ids or file path digest; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameMediaItem`; closes 13 steps

#### `PK-C-kafka-mcp`

- `cdc-table-link` (SCION-SOURCE-INGEST-R926.19), role **reference**, classes: CdcConnector, Topic; key `table:{database}.{schema}.{table}` read from the connector's `table.include.list` entries, one edge per table; relationship `tracksTable`; property `rdfs:subPropertyOf core:tracksTable`; closes 2 steps

#### `PK-C-keycloak-agent`

- `identity-alias-links` (SCION-SOURCE-INGEST-R926.13), role **peer**, classes: User; key `person:{digest}` read from the user email; relationship `aliasOf`; property `rdfs:subPropertyOf core:aliasOf`; closes 7 steps
- `workload-identity-link` (SCION-SOURCE-INGEST-R926.18), role **anchor**, classes: Client, IdentityProvider; key `app:{client}` read from the client id; relationship `protectedByApp`; property `rdfs:subPropertyOf core:protectedByApp`; closes 3 steps

#### `PK-C-langfuse-agent`

- `service-slo-link` (SCION-SOURCE-INGEST-R926.6), role **reference**, classes: Trace, Generation, Observation; key `service:{name}` read from the service name in trace metadata or tags; relationship `observesService`; property `rdfs:subPropertyOf core:observesService`; closes 16 steps

#### `PK-C-leanix-agent`

- `service-slo-link` (SCION-SOURCE-INGEST-R926.6), role **anchor**, classes: FactSheet (Application); key `service:{name}` read from the fact sheet name; relationship `observesService`; property `rdfs:subPropertyOf core:observesService`; closes 16 steps
- `customer-commitment-link` (SCION-SOURCE-INGEST-R926.8), role **anchor**, classes: FactSheet (Application); key `service:{name}` read from the fact sheet name; relationship `commitsService`; property `rdfs:subPropertyOf core:coversService`; closes 18 steps
- `process-instance-link` (SCION-SOURCE-INGEST-R926.11), role **reference**, classes: FactSheet (Application), ITComponent; key `process:{definition}` read from the dependency a fact sheet declares on a process; relationship `loadsProcess`; property `rdfs:subPropertyOf core:loadsProcess`; closes 8 steps

#### `PK-C-lgtm-mcp`

- `secret-repo-reference` (SCION-SOURCE-INGEST-R926.14), role **reference**, classes: DataSource, Alert; key `repository:{host}/{owner}/{name}` read from the repository URL the scanned data source records; relationship `securesRepository`; property `rdfs:subPropertyOf core:securesRepository`; closes 5 steps

#### `PK-C-listmonk-api`

- `incident-timeline-link` (SCION-SOURCE-INGEST-R926.5), role **reference**, classes: Campaign, SubscriptionList, TransactionalMessage; key `incident:{number}` read from the incident key carried in the campaign tag or list name; relationship `timelineOf`; property `rdfs:subPropertyOf core:timelineChannel`; closes 17 steps

#### `PK-C-lucerna-mcp`

- `source-citation-link` (SCION-SOURCE-INGEST-R926.17), role **reference**, classes: SearchResult; key `url:{digest}` read from the result URL; relationship `citesCapture`; property `rdfs:subPropertyOf core:citesCapture`; closes 10 steps

#### `PK-C-mattermost-mcp`

- `incident-timeline-link` (SCION-SOURCE-INGEST-R926.5), role **reference**, classes: Channel; key `incident:{number}` read from the incident key carried in the channel name, header or purpose; relationship `timelineOf`; property `rdfs:subPropertyOf core:timelineChannel`; closes 17 steps

#### `PK-C-mealie-mcp`

- `meal-nutrition-link` (SCION-SOURCE-INGEST-R926.20), role **peer**, classes: MealPlan, Ingredient (Recipe nutrition); key `nutrient:{name}` read from the recipe nutrition block keys; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:requiresNutrient`; closes 4 steps

#### `PK-C-media-downloader`

- `media-library-link` (SCION-SOURCE-INGEST-R926.15), role **peer**, classes: MediaItem, MediaArtifact; key `media:{digest}` read from the downloaded artifact checksum; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameMediaItem`; closes 13 steps

#### `PK-C-microsoft-agent`

- `incident-timeline-link` (SCION-SOURCE-INGEST-R926.5), role **anchor**, classes: SecurityIncident; key `incident:{number}` read from the incident id field; relationship `timelineOf`; property `rdfs:subPropertyOf core:timelineChannel`; closes 17 steps
- `process-instance-link` (SCION-SOURCE-INGEST-R926.11), role **reference**, classes: Calendar (events); key `process:{definition}` read from the process key in the event category or subject tag; relationship `loadsProcess`; property `rdfs:subPropertyOf core:loadsProcess`; closes 8 steps
- `identity-alias-links` (SCION-SOURCE-INGEST-R926.13), role **peer**, classes: User; key `person:{digest}` read from the user principal name / mail; relationship `aliasOf`; property `rdfs:subPropertyOf core:aliasOf`; closes 7 steps
- `workload-identity-link` (SCION-SOURCE-INGEST-R926.18), role **reference**, classes: Account (application registration); key `app:{client}` read from the application (client) id; relationship `protectedByApp`; property `rdfs:subPropertyOf core:protectedByApp`; closes 3 steps

#### `PK-C-nextcloud-agent`

- `customer-commitment-link` (SCION-SOURCE-INGEST-R926.8), role **reference**, classes: File, OfficeDocument; key `service:{name}` read from the service tag on the commitment document; relationship `commitsService`; property `rdfs:subPropertyOf core:coversService`; closes 18 steps
- `process-instance-link` (SCION-SOURCE-INGEST-R926.11), role **reference**, classes: NextcloudCalendar, CalendarEvent; key `process:{definition}` read from the process key in the event category; relationship `loadsProcess`; property `rdfs:subPropertyOf core:loadsProcess`; closes 8 steps
- `identity-alias-links` (SCION-SOURCE-INGEST-R926.13), role **peer**, classes: AddressBook, ContactCard; key `person:{digest}` read from the contact email; relationship `aliasOf`; property `rdfs:subPropertyOf core:aliasOf`; closes 7 steps
- `media-library-link` (SCION-SOURCE-INGEST-R926.15), role **peer**, classes: File; key `media:{digest}` read from the file checksum; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameMediaItem`; closes 13 steps

#### `PK-C-objectstore-mcp`

- `workload-inventory-link` (SCION-SOURCE-INGEST-R926.7), role **peer**, classes: ObjectStore, Bucket; key `host:{fqdn}` read from the endpoint host name; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameHost`; closes 19 steps

#### `PK-C-okta-agent`

- `workload-identity-link` (SCION-SOURCE-INGEST-R926.18), role **anchor**, classes: App (IdentityApp); key `app:{client}` read from the application id; relationship `protectedByApp`; property `rdfs:subPropertyOf core:protectedByApp`; closes 3 steps

#### `PK-C-onetrust-api`

- `incident-timeline-link` (SCION-SOURCE-INGEST-R926.5), role **anchor**, classes: PrivacyIncident; key `incident:{number}` read from the incident reference field (optional third anchor); relationship `timelineOf`; property `rdfs:subPropertyOf core:timelineChannel`; closes 17 steps
- `control-evidence-link` (SCION-SOURCE-INGEST-R926.12), role **reference**, classes: ComplianceIssue, Inventory, DataSubject, PrivacyIncident; key `control:{framework}:{reference}` read from the control reference in the issue or assessment; relationship `evidencesControl`; property `rdfs:subPropertyOf core:evidencesControl`; closes 10 steps

#### `PK-C-openbao-mcp`

- `secret-repo-reference` (SCION-SOURCE-INGEST-R926.14), role **reference**, classes: SecretMount entry (third side named in the gap text); key `repository:{host}/{owner}/{name}` read from the repository custom metadata key of the entry; relationship `securesRepository`; property `rdfs:subPropertyOf core:securesRepository`; closes 5 steps

#### `PK-C-owncast-agent`

- `media-library-link` (SCION-SOURCE-INGEST-R926.15), role **peer**, classes: Stream archive (MediaItem); key `media:{digest}` read from the archive file checksum; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameMediaItem`; closes 13 steps

#### `PK-C-portainer-agent`

- `workload-inventory-link` (SCION-SOURCE-INGEST-R926.7), role **peer**, classes: EndpointGroup, Stack, Container; key `host:{fqdn}` read from the endpoint host name; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameHost`; closes 19 steps
- `workload-identity-link` (SCION-SOURCE-INGEST-R926.18), role **reference**, classes: Stack; key `app:{client}` read from the application id in the stack environment label; relationship `protectedByApp`; property `rdfs:subPropertyOf core:protectedByApp`; closes 3 steps

#### `PK-C-pulselink-mcp`

- `source-citation-link` (SCION-SOURCE-INGEST-R926.17), role **reference**, classes: SearchResult; key `url:{digest}` read from the result URL; relationship `citesCapture`; property `rdfs:subPropertyOf core:citesCapture`; closes 10 steps

#### `PK-C-rom-manager`

- `media-library-link` (SCION-SOURCE-INGEST-R926.15), role **peer**, classes: GameCollection, Firmware; key `media:{digest}` read from the ROM checksum; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameMediaItem`; closes 13 steps

#### `PK-C-salesforce-agent`

- `customer-commitment-link` (SCION-SOURCE-INGEST-R926.8), role **reference**, classes: Contract, Account, Opportunity, Case; key `service:{name}` read from a service name field on the contract; the account website domain for the customer key; relationship `commitsService`; property `rdfs:subPropertyOf core:coversService`; closes 18 steps

#### `PK-C-servicenow-api`

- `incident-timeline-link` (SCION-SOURCE-INGEST-R926.5), role **anchor**, classes: Incident, Change (CmdbApplication-bound); key `incident:{number}` read from the record `number` field; relationship `timelineOf`; property `rdfs:subPropertyOf core:timelineChannel`; closes 17 steps
- `service-slo-link` (SCION-SOURCE-INGEST-R926.6), role **anchor**, classes: CmdbBusinessService; key `service:{name}` read from the business service name; relationship `observesService`; property `rdfs:subPropertyOf core:observesService`; closes 16 steps
- `customer-commitment-link` (SCION-SOURCE-INGEST-R926.8), role **anchor**, classes: CmdbBusinessService; key `service:{name}` read from the business service name (the same anchor as the service-to-SLO contract); relationship `commitsService`; property `rdfs:subPropertyOf core:coversService`; closes 18 steps
- `control-evidence-link` (SCION-SOURCE-INGEST-R926.12), role **reference**, classes: Incident; key `control:{framework}:{reference}` read from the control reference on the incident record (security incidents); relationship `evidencesControl`; property `rdfs:subPropertyOf core:evidencesControl`; closes 10 steps

#### `PK-C-spark-mcp`

- `workload-inventory-link` (SCION-SOURCE-INGEST-R926.7), role **peer**, classes: SparkApplication; key `host:{fqdn}` read from the driver host name; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameHost`; closes 19 steps

#### `PK-C-sql-mcp`

- `code-data-link` (SCION-SOURCE-INGEST-R926.9), role **anchor**, classes: DatabaseTable, DatabaseSchema; key `table:{database}.{schema}.{table}` read from `database:table:...` record id parts (connection label, schema, name) normalized to the logical key; relationship `readsData`; property `rdfs:subPropertyOf core:readsData`; closes 8 steps
- `cdc-table-link` (SCION-SOURCE-INGEST-R926.19), role **anchor**, classes: DatabaseTable; key `table:{database}.{schema}.{table}` read from the logical table key (shared with the code-to-data contract); relationship `tracksTable`; property `rdfs:subPropertyOf core:tracksTable`; closes 2 steps

#### `PK-C-systems-manager`

- `workload-inventory-link` (SCION-SOURCE-INGEST-R926.7), role **peer**, classes: HardwareNode, SystemService; key `host:{fqdn}` read from the host name the node reports; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameHost`; closes 19 steps

#### `PK-C-technitium-dns-mcp`

- `network-edge-link` (SCION-SOURCE-INGEST-R926.10), role **peer**, classes: DnsRecord; key `hostname:{fqdn}` read from the record name with its zone; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameHostname`; closes 12 steps

#### `PK-C-tunnel-manager`

- `network-edge-link` (SCION-SOURCE-INGEST-R926.10), role **peer**, classes: HostGroup, Operation (tunnel); key `hostname:{fqdn}` read from the tunnel public hostname; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:sameHostname`; closes 12 steps

#### `PK-C-twenty-mcp`

- `customer-commitment-link` (SCION-SOURCE-INGEST-R926.8), role **reference**, classes: Opportunity, Company, PipelineStage; key `service:{name}` read from the opportunity service field; the company domain for the customer key; relationship `commitsService`; property `rdfs:subPropertyOf core:coversService`; closes 18 steps

#### `PK-C-uptime-kuma-agent`

- `service-slo-link` (SCION-SOURCE-INGEST-R926.6), role **reference**, classes: UptimeMonitor, StatusPage; key `service:{name}` read from the monitor name or tag naming the service; relationship `observesService`; property `rdfs:subPropertyOf core:observesService`; closes 16 steps

#### `PK-C-vaultwarden-mcp`

- `secret-repo-reference` (SCION-SOURCE-INGEST-R926.14), role **reference**, classes: VaultwardenCardItem (third side named in the gap text); key `repository:{host}/{owner}/{name}` read from the repository URI field of the item; relationship `securesRepository`; property `rdfs:subPropertyOf core:securesRepository`; closes 5 steps

#### `PK-C-vector-mcp`

- `code-data-link` (SCION-SOURCE-INGEST-R926.9), role **anchor**, classes: VectorBackend (VectorCollection, VectorChunk); key `table:{database}.{schema}.{table}` read from the collection name; relationship `readsData`; property `rdfs:subPropertyOf core:readsData`; closes 8 steps

#### `PK-C-webarchiver`

- `source-citation-link` (SCION-SOURCE-INGEST-R926.17), role **anchor**, classes: WebCapture (RenderedWebPage, WebPageScreenshot, FetchedWebPage); key `url:{digest}` read from the fetched URL; relationship `citesCapture`; property `rdfs:subPropertyOf core:citesCapture`; closes 10 steps

#### `PK-C-wger-agent`

- `meal-nutrition-link` (SCION-SOURCE-INGEST-R926.20), role **peer**, classes: MealEntry, DailyNutrientSummary, NutritionTarget; key `nutrient:{name}` read from the nutrient profile keys; relationship `hasLinkKey`; property `rdfs:subPropertyOf core:requiresNutrient`; closes 4 steps

`code-data-link` also needs the engine's repository index to emit the reference side (medulla row M-5); no connector packet exists for it.

## Closure checklist per gap

A gap is closed when: the SDK contract row is delivered (`PK-SDK-*`), every emitter packet lands, the medulla rows land, and `PK-CAT-1` has flipped the steps in `questions.md` (join reference `gap:<name>` replaced by the join id, state INFERRABLE or EXISTS, grounding naming the file and function) and the join in `universe.json`. The coverage test then fails if a step is flipped without a ledger entry in state closed, so flip the ledger state in the same change.
