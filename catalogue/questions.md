# Use-case catalogue — questions

Cross-domain questions over the [universe](universe.json): every workspace connector and
every medulla native capability is a first-class hop. Each question chains 5 to 40 hops,
ends in a decision or an action, and marks every join **EXISTS** (a mapping is on main),
**INFERRABLE** (an OWL rule on main would derive it) or **MISSING** (nothing on main links
it; a proposed, unfiled spec row in [gap-rows.md](gap-rows.md) closes it).

The showcase questions (owner direction, 2026-12-11) are UC-Q1 to UC-Q9; UC-Q10 to
UC-Q20 extend the catalogue until every universe entry is exercised (see
[coverage.md](coverage.md)). Each question ends with a machine-readable metadata block
the coverage test re-validates.

**20 questions** — bands: 10 over 20 hops, 3 over 30 hops, showcase UC-Q9 at 34 hops (land development, full depth).

## UC-Q1 — Leaked deploy token: what can it reach, and close it

**Role:** security lead · **Showcase:** 1 · **Hops:** 21

> A deploy token was pushed to a public repository. What can it reach, who and what is exposed, which controls failed, and close it.

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `github-agent` | PullRequest | the leak is a commit comment on a public pull request; the token author is a Person of the Organization | MISSING · gap:secret-repo-reference |
| 2 | `openbao-mcp` | Credential | the same token is a credential under an OpenBao SecretMount for the deploying Service | EXISTS · J052 |
| 3 | `vaultwarden-mcp` | Credential | the credential is also held in a personal vault as a VaultwardenCardItem of an Organization | EXISTS · J052 |
| 4 | `keycloak-agent` | User | the token mints sessions for a Keycloak User inside a Realm | MISSING · gap:identity-alias-links |
| 5 | `okta-agent` | Group | the same user population is federated: both IdPs declare IdentityGroup and GroupRule | EXISTS · J026 |
| 6 | `container-manager-mcp` | Deployment | the token's scopes authorize workload pushes; the cluster runs the affected Deployments | MISSING · gap:workload-identity-link |
| 7 | `portainer-agent` | Container | the platform inventory shows the same Containers on their Endpoints | MISSING · gap:workload-inventory-link |
| 8 | `caddy-mcp` | Route | the exposed hostnames are Caddy Routes to their Upstreams | MISSING · gap:network-edge-link |
| 9 | `cloudflare-mcp` | CloudflareOperation | edge DNS and proxy records for the same hostnames are Cloudflare operations | MISSING · gap:network-edge-link |
| 10 | `technitium-dns-mcp` | DnsRecord | the internal DNS zones resolve the same hostnames; a DnsAdminAccount may hold the token too | MISSING · gap:network-edge-link |
| 11 | `dockerhub-api` | AccessToken | the registry mirror of the token is an AccessToken publishing ContainerImages | EXISTS · J017 |
| 12 | `lgtm-mcp` | Alert | the secret scan raised an Alert on the DataSource for the repository | MISSING · gap:secret-repo-reference |
| 13 | `uptime-kuma-agent` | UptimeMonitor | the exposed services are the ones the UptimeMonitors watch; HeartbeatStat shows what stayed up | MISSING · gap:service-slo-link |
| 14 | `ciso-assistant-api` | Control | the failed controls are the secret-handling and access-review Controls of the Framework | MISSING · gap:control-evidence-link |
| 15 | `onetrust-api` | DataSubject | the exposed dataset decides whether personal data of DataSubjects is in scope | MISSING · gap:control-evidence-link |
| 16 | `servicenow-api` | Incident | the incident record opens a Change on the affected CmdbApplication | MISSING · gap:incident-timeline-link |
| 17 | `mattermost-mcp` | Channel | the incident timeline is posted to the response Channel of the Team | MISSING · gap:incident-timeline-link |
| 18 | `medulla-owl-reasoner` | ClassAssertion | the reachability closure (token to secret to service to hostname to customer) is a transitive access chain | INFERRABLE · engine grounding |
| 19 | `medulla-shacl` | NodeShape | every exposed secret must carry an owner, a rotation and a revocation or the commit-path ICV guard rejects the state | EXISTS · engine grounding |
| 20 | `medulla-prover` | Claim | the rotation order never leaves a running service without a valid credential: the prover checks the claim | EXISTS · engine grounding |
| 21 | `medulla-decision-outcomes` | Outcome | the incident outcome and the control verdicts are sealed as decision outcomes | EXISTS · engine grounding |

### Checks

- **OWL** — transitive reachability through the identity and access vocabulary (identity-v1: roleGrantsAccessTo, assignedApp, memberOfGroup) materialized at query time
- **SHACL** — every exposed secret has an owner, a rotation and a revocation; the commit-path ICV guard rejects a violating state
- **Lean** — the rotation order provably never leaves a running service without a valid credential (medulla-prover claim, checked through the lean-mcp transport)

### Actions (each with its approval step)

1. rotate the token in OpenBao and revoke the vault copies — *approval:* security lead approves each rotation; the vault owner is notified
2. revoke sessions and factor challenges in Keycloak and Okta — *approval:* identity owner approves; service owner co-signs
3. roll the affected containers and re-point the edge routes — *approval:* SRE on-call approves the rollout window
4. open the incident, mark the failed controls and post the timeline — *approval:* compliance officer accepts the control verdicts

### Agent graph

1. triage agent reads the public PR and the scanner alert, then assembles the reachability query
2. secret agent proposes the rotation order and stages the OpenBao writes (human approval gate)
3. identity agent revokes sessions through both IdPs (human approval gate)
4. platform agent rolls workloads and re-points routes (human approval gate)
5. compliance agent files the incident, the control verdicts and the timeline

### Missing joins this question exposes

- `secret-repo-reference` → proposed SCION-SECRET-REPO-REFERENCE-R001 (SCION-scion-sdk): secret-to-repository reference
- `identity-alias-links` → proposed SCION-IDENTITY-LINKS-R001 (SCION-scion-sdk): identity alias emission
- `workload-identity-link` → proposed SCION-WORKLOAD-IDENTITY-R001 (SCION-scion-sdk): identity-to-workload link
- `workload-inventory-link` → proposed SCION-WORKLOAD-INVENTORY-R001 (SCION-scion-sdk): workload inventory link
- `network-edge-link` → proposed SCION-NETWORK-EDGE-R001 (SCION-scion-sdk): network edge link
- `service-slo-link` → proposed SCION-SERVICE-SLO-R001 (SCION-scion-sdk): service-to-SLO link
- `control-evidence-link` → proposed SCION-CONTROL-EVIDENCE-R001 (SCION-scion-sdk): control-to-evidence link
- `incident-timeline-link` → proposed SCION-INCIDENT-TIMELINE-R001 (SCION-scion-sdk): incident-to-timeline link

```json
{
 "id": "UC-Q1",
 "title": "Leaked deploy token: what can it reach, and close it",
 "role": "security lead",
 "showcase": 1,
 "question": "A deploy token was pushed to a public repository. What can it reach, who and what is exposed, which controls failed, and close it.",
 "hops": [
  {
   "node": "github-agent",
   "class": "PullRequest",
   "via": "the leak is a commit comment on a public pull request; the token author is a Person of the Organization",
   "join_state": "MISSING",
   "join_ref": "gap:secret-repo-reference",
   "join_evidence": "One contract key links a code repository to the secret-store entry that holds its deploy credentials and to the scan findings raised on it, so a leak query walks repository to secret to scan in one graph."
  },
  {
   "node": "openbao-mcp",
   "class": "Credential",
   "via": "the same token is a credential under an OpenBao SecretMount for the deploying Service",
   "join_state": "EXISTS",
   "join_ref": "J052",
   "join_evidence": "connector ontology packs subClassOf core:Server (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "vaultwarden-mcp",
   "class": "Credential",
   "via": "the credential is also held in a personal vault as a VaultwardenCardItem of an Organization",
   "join_state": "EXISTS",
   "join_ref": "J052",
   "join_evidence": "connector ontology packs subClassOf core:Server (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "keycloak-agent",
   "class": "User",
   "via": "the token mints sessions for a Keycloak User inside a Realm",
   "join_state": "MISSING",
   "join_ref": "gap:identity-alias-links",
   "join_evidence": "Connectors emit identity alias links (the aliasOf property) for the same person across their surfaces; a tenant that imports the identity-links module gets owl:sameAs merging by OWL reasoning. No connector emits alias links on main today."
  },
  {
   "node": "okta-agent",
   "class": "Group",
   "via": "the same user population is federated: both IdPs declare IdentityGroup and GroupRule",
   "join_state": "EXISTS",
   "join_ref": "J026",
   "join_evidence": "connector ontology packs subClassOf core:IdentityGroup (identity-v1); mapping exists on main"
  },
  {
   "node": "container-manager-mcp",
   "class": "Deployment",
   "via": "the token's scopes authorize workload pushes; the cluster runs the affected Deployments",
   "join_state": "MISSING",
   "join_ref": "gap:workload-identity-link",
   "join_evidence": "One contract key links an identity-provider application to the workloads, hosts and devices it protects, so an access question walks identity to workload in one hop."
  },
  {
   "node": "portainer-agent",
   "class": "Container",
   "via": "the platform inventory shows the same Containers on their Endpoints",
   "join_state": "MISSING",
   "join_ref": "gap:workload-inventory-link",
   "join_evidence": "Two workload inventories (orchestration cluster, container platform, home devices, systems packages) declare the same running thing under one contract key."
  },
  {
   "node": "caddy-mcp",
   "class": "Route",
   "via": "the exposed hostnames are Caddy Routes to their Upstreams",
   "join_state": "MISSING",
   "join_ref": "gap:network-edge-link",
   "join_evidence": "DNS zones and records, reverse-proxy routes, tunnels and edge operations declare the services and hostnames they expose under one contract key."
  },
  {
   "node": "cloudflare-mcp",
   "class": "CloudflareOperation",
   "via": "edge DNS and proxy records for the same hostnames are Cloudflare operations",
   "join_state": "MISSING",
   "join_ref": "gap:network-edge-link",
   "join_evidence": "DNS zones and records, reverse-proxy routes, tunnels and edge operations declare the services and hostnames they expose under one contract key."
  },
  {
   "node": "technitium-dns-mcp",
   "class": "DnsRecord",
   "via": "the internal DNS zones resolve the same hostnames; a DnsAdminAccount may hold the token too",
   "join_state": "MISSING",
   "join_ref": "gap:network-edge-link",
   "join_evidence": "DNS zones and records, reverse-proxy routes, tunnels and edge operations declare the services and hostnames they expose under one contract key."
  },
  {
   "node": "dockerhub-api",
   "class": "AccessToken",
   "via": "the registry mirror of the token is an AccessToken publishing ContainerImages",
   "join_state": "EXISTS",
   "join_ref": "J017",
   "join_evidence": "connector ontology packs subClassOf core:Credential (hr-v1); mapping exists on main"
  },
  {
   "node": "lgtm-mcp",
   "class": "Alert",
   "via": "the secret scan raised an Alert on the DataSource for the repository",
   "join_state": "MISSING",
   "join_ref": "gap:secret-repo-reference",
   "join_evidence": "One contract key links a code repository to the secret-store entry that holds its deploy credentials and to the scan findings raised on it, so a leak query walks repository to secret to scan in one graph."
  },
  {
   "node": "uptime-kuma-agent",
   "class": "UptimeMonitor",
   "via": "the exposed services are the ones the UptimeMonitors watch; HeartbeatStat shows what stayed up",
   "join_state": "MISSING",
   "join_ref": "gap:service-slo-link",
   "join_evidence": "A service declares its monitors, SLO targets and dashboards under one contract key, so an impact question walks service to monitor to dashboard."
  },
  {
   "node": "ciso-assistant-api",
   "class": "Control",
   "via": "the failed controls are the secret-handling and access-review Controls of the Framework",
   "join_state": "MISSING",
   "join_ref": "gap:control-evidence-link",
   "join_evidence": "A control, assessment or compliance issue links the assets, identities and incidents its evidence covers under one contract key."
  },
  {
   "node": "onetrust-api",
   "class": "DataSubject",
   "via": "the exposed dataset decides whether personal data of DataSubjects is in scope",
   "join_state": "MISSING",
   "join_ref": "gap:control-evidence-link",
   "join_evidence": "A control, assessment or compliance issue links the assets, identities and incidents its evidence covers under one contract key."
  },
  {
   "node": "servicenow-api",
   "class": "Incident",
   "via": "the incident record opens a Change on the affected CmdbApplication",
   "join_state": "MISSING",
   "join_ref": "gap:incident-timeline-link",
   "join_evidence": "An incident or change record links the notification channels and the outreach surfaces that carry its timeline under one contract key."
  },
  {
   "node": "mattermost-mcp",
   "class": "Channel",
   "via": "the incident timeline is posted to the response Channel of the Team",
   "join_state": "MISSING",
   "join_ref": "gap:incident-timeline-link",
   "join_evidence": "An incident or change record links the notification channels and the outreach surfaces that carry its timeline under one contract key."
  },
  {
   "node": "medulla-owl-reasoner",
   "class": "ClassAssertion",
   "via": "the reachability closure (token to secret to service to hostname to customer) is a transitive access chain",
   "join_state": "INFERRABLE",
   "join_ref": "identity-v1 declares roleGrantsAccessTo, assignedApp and memberOfGroup; the closure is materialized by query-time OWL reasoning (crates/medulla-reasoner)",
   "join_evidence": "identity-v1 declares roleGrantsAccessTo, assignedApp and memberOfGroup; the closure is materialized by query-time OWL reasoning (crates/medulla-reasoner)"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every exposed secret must carry an owner, a rotation and a revocation or the commit-path ICV guard rejects the state",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl: Method::ShaclValidate and the commit-write guard (docs/capabilities.md)",
   "join_evidence": "crates/medulla-shacl: Method::ShaclValidate and the commit-write guard (docs/capabilities.md)"
  },
  {
   "node": "medulla-prover",
   "class": "Claim",
   "via": "the rotation order never leaves a running service without a valid credential: the prover checks the claim",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-prover: Method::JustifyClaim with the lean-mcp client adapter (specs/lean-justification-engine)",
   "join_evidence": "crates/medulla-prover: Method::JustifyClaim with the lean-mcp client adapter (specs/lean-justification-engine)"
  },
  {
   "node": "medulla-decision-outcomes",
   "class": "Outcome",
   "via": "the incident outcome and the control verdicts are sealed as decision outcomes",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-outcome-types: outcomes, guards and trust marks (specs/decision-engine)",
   "join_evidence": "crates/medulla-decision-outcome-types: outcomes, guards and trust marks (specs/decision-engine)"
  }
 ],
 "hop_count": 21,
 "checks": [
  {
   "layer": "OWL",
   "what": "transitive reachability through the identity and access vocabulary (identity-v1: roleGrantsAccessTo, assignedApp, memberOfGroup) materialized at query time"
  },
  {
   "layer": "SHACL",
   "what": "every exposed secret has an owner, a rotation and a revocation; the commit-path ICV guard rejects a violating state"
  },
  {
   "layer": "Lean",
   "what": "the rotation order provably never leaves a running service without a valid credential (medulla-prover claim, checked through the lean-mcp transport)"
  }
 ],
 "actions": [
  {
   "action": "rotate the token in OpenBao and revoke the vault copies",
   "approval": "security lead approves each rotation; the vault owner is notified"
  },
  {
   "action": "revoke sessions and factor challenges in Keycloak and Okta",
   "approval": "identity owner approves; service owner co-signs"
  },
  {
   "action": "roll the affected containers and re-point the edge routes",
   "approval": "SRE on-call approves the rollout window"
  },
  {
   "action": "open the incident, mark the failed controls and post the timeline",
   "approval": "compliance officer accepts the control verdicts"
  }
 ],
 "agents": [
  "triage agent reads the public PR and the scanner alert, then assembles the reachability query",
  "secret agent proposes the rotation order and stages the OpenBao writes (human approval gate)",
  "identity agent revokes sessions through both IdPs (human approval gate)",
  "platform agent rolls workloads and re-points routes (human approval gate)",
  "compliance agent files the incident, the control verdicts and the timeline"
 ],
 "missing": [
  "secret-repo-reference",
  "identity-alias-links",
  "workload-identity-link",
  "workload-inventory-link",
  "network-edge-link",
  "service-slo-link",
  "control-evidence-link",
  "incident-timeline-link"
 ]
}
```

## UC-Q2 — Which customer commitments does this merge request put at risk

**Role:** engineering manager · **Showcase:** 2 · **Hops:** 22

> Which customer commitments does this merge request put at risk before it ships?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `gitlab-api` | MergeRequest | the change under review is a MergeRequest of a Project | EXISTS · J003 |
| 2 | `github-agent` | PullRequest | the mirrored change and its checks are PullRequests with CheckRuns | EXISTS · J003 |
| 3 | `medulla-repository-index` | CodeEntity | the changed symbols are indexed code entities of the repository | INFERRABLE · J083 |
| 4 | `medulla-repository-ingest` | IngestEnvelope | the index envelope commits the entities and the bridge edges in one scoped write | EXISTS · engine grounding |
| 5 | `sql-mcp` | DatabaseTable | the changed symbols read and write the tables of the service schemas | MISSING · gap:code-data-link |
| 6 | `kafka-mcp` | Topic | the changed code also produces to the topics whose CdcConnector carries table changes | MISSING · gap:cdc-table-link |
| 7 | `documentdb-mcp` | Document | document-store collections touched by the change are served by a DatabaseServer | EXISTS · J052 |
| 8 | `lgtm-mcp` | Alert | the static analysis gate reports Alerts and Traces for the changed files | MISSING · gap:secret-repo-reference |
| 9 | `langfuse-agent` | Generation | the runtime behaviour of the touched services is observed as Generations and Scores | MISSING · gap:service-slo-link |
| 10 | `uptime-kuma-agent` | UptimeMonitor | the SLO monitors of the touched services are UptimeMonitors with StatusPages | MISSING · gap:service-slo-link |
| 11 | `medulla-federation` | FederationPlan | the impact query federates over the code, data and service graphs | EXISTS · engine grounding |
| 12 | `salesforce-agent` | Contract | the accounts with contracted SLAs are the Contract and Account records | MISSING · gap:customer-commitment-link |
| 13 | `twenty-mcp` | Opportunity | open opportunities of the same accounts carry the commercial weight | MISSING · gap:customer-commitment-link |
| 14 | `servicenow-api` | Change | the open escalations and change records of the services are CmdbApplication changes | EXISTS · J021 |
| 15 | `atlassian-agent` | ConfluencePage | the support runbooks and commitment pages are ConfluencePages with Comments | MISSING · gap:customer-commitment-link |
| 16 | `plane-agent` | Issue | the delivery work items of the release cycle are plane Issues in a Cycle | EXISTS · J003 |
| 17 | `mattermost-mcp` | Channel | the account owners are notified in the response channels | MISSING · gap:incident-timeline-link |
| 18 | `medulla-owl-reasoner` | ClassAssertion | the change, service and commitment classes classify onto one vocabulary | EXISTS · engine grounding |
| 19 | `medulla-document` | Document | the commitment pages and the support runbooks are governed documents the verdict cites | EXISTS · J071 |
| 20 | `medulla-sdlc` | ControlGate | the verdict is a ControlGate verdict of the delivery lifecycle | EXISTS · engine grounding |
| 21 | `medulla-decision-rank` | RankedOption | block, stage or ship: the options are ranked under the commitment risk | EXISTS · engine grounding |
| 22 | `medulla-prover` | Claim | the migration preserves the declared schema invariant: the prover checks the claim through the lean-mcp transport | EXISTS · engine grounding |

### Checks

- **Lean** — the migration preserves the declared schema invariant (prover claim, lean-mcp transport)
- **SHACL** — every at-risk commitment maps to an owner and a notification target before the gate opens

### Actions (each with its approval step)

1. block or stage the rollout through the control gate — *approval:* engineering manager decides; account owner of each affected contract is notified
2. open the change record with the commitment list — *approval:* service owner accepts the change record
3. notify account owners and post the decision — *approval:* support lead approves the notification list

### Agent graph

1. change agent reads the merge request and the indexed change set
2. impact agent federates the code-data-service-commitment query
3. gate agent stages the control-gate verdict (human approval gate)
4. comms agent drafts the notifications (human approval gate)

### Missing joins this question exposes

- `code-data-link` → proposed SCION-CODE-DATA-R001 (SCION-scion-sdk): code-to-data link
- `cdc-table-link` → proposed SCION-CDC-TABLE-R001 (SCION-scion-sdk): table-to-stream link
- `secret-repo-reference` → proposed SCION-SECRET-REPO-REFERENCE-R001 (SCION-scion-sdk): secret-to-repository reference
- `service-slo-link` → proposed SCION-SERVICE-SLO-R001 (SCION-scion-sdk): service-to-SLO link
- `customer-commitment-link` → proposed SCION-CUSTOMER-COMMITMENT-R001 (SCION-scion-sdk): commitment-to-service link
- `incident-timeline-link` → proposed SCION-INCIDENT-TIMELINE-R001 (SCION-scion-sdk): incident-to-timeline link

```json
{
 "id": "UC-Q2",
 "title": "Which customer commitments does this merge request put at risk",
 "role": "engineering manager",
 "showcase": 2,
 "question": "Which customer commitments does this merge request put at risk before it ships?",
 "hops": [
  {
   "node": "gitlab-api",
   "class": "MergeRequest",
   "via": "the change under review is a MergeRequest of a Project",
   "join_state": "EXISTS",
   "join_ref": "J003",
   "join_evidence": "source_meta ontology_class hints on main declare Issue"
  },
  {
   "node": "github-agent",
   "class": "PullRequest",
   "via": "the mirrored change and its checks are PullRequests with CheckRuns",
   "join_state": "EXISTS",
   "join_ref": "J003",
   "join_evidence": "source_meta ontology_class hints on main declare Issue"
  },
  {
   "node": "medulla-repository-index",
   "class": "CodeEntity",
   "via": "the changed symbols are indexed code entities of the repository",
   "join_state": "INFERRABLE",
   "join_ref": "J083",
   "join_evidence": "repository hydration links indexed entities into the specification bridge: nine typed relations (governsSpecification, specifiedBy, testedBy, releasedIn, ownedByService ...) committed in one envelope (medulla specs/repository-index-and-ingestion MEDULLA-REPO-INGEST-R009/R009.2); enrichment links routes and IaC resources to their owning service (MEDULLA-REPO-INGEST-R602.3)"
  },
  {
   "node": "medulla-repository-ingest",
   "class": "IngestEnvelope",
   "via": "the index envelope commits the entities and the bridge edges in one scoped write",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-h-ingest-repository: Method::IndexRepository, one envelope, no second writer (specs/repository-index-and-ingestion MEDULLA-REPO-INGEST-R006..R009)",
   "join_evidence": "crates/medulla-h-ingest-repository: Method::IndexRepository, one envelope, no second writer (specs/repository-index-and-ingestion MEDULLA-REPO-INGEST-R006..R009)"
  },
  {
   "node": "sql-mcp",
   "class": "DatabaseTable",
   "via": "the changed symbols read and write the tables of the service schemas",
   "join_state": "MISSING",
   "join_ref": "gap:code-data-link",
   "join_evidence": "An indexed code entity links the database tables, topics and document collections it reads and writes under one contract key, extending the repository bridge to data."
  },
  {
   "node": "kafka-mcp",
   "class": "Topic",
   "via": "the changed code also produces to the topics whose CdcConnector carries table changes",
   "join_state": "MISSING",
   "join_ref": "gap:cdc-table-link",
   "join_evidence": "A database table links the change-data-capture topics that carry its changes under one contract key."
  },
  {
   "node": "documentdb-mcp",
   "class": "Document",
   "via": "document-store collections touched by the change are served by a DatabaseServer",
   "join_state": "EXISTS",
   "join_ref": "J052",
   "join_evidence": "connector ontology packs subClassOf core:Server (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "lgtm-mcp",
   "class": "Alert",
   "via": "the static analysis gate reports Alerts and Traces for the changed files",
   "join_state": "MISSING",
   "join_ref": "gap:secret-repo-reference",
   "join_evidence": "One contract key links a code repository to the secret-store entry that holds its deploy credentials and to the scan findings raised on it, so a leak query walks repository to secret to scan in one graph."
  },
  {
   "node": "langfuse-agent",
   "class": "Generation",
   "via": "the runtime behaviour of the touched services is observed as Generations and Scores",
   "join_state": "MISSING",
   "join_ref": "gap:service-slo-link",
   "join_evidence": "A service declares its monitors, SLO targets and dashboards under one contract key, so an impact question walks service to monitor to dashboard."
  },
  {
   "node": "uptime-kuma-agent",
   "class": "UptimeMonitor",
   "via": "the SLO monitors of the touched services are UptimeMonitors with StatusPages",
   "join_state": "MISSING",
   "join_ref": "gap:service-slo-link",
   "join_evidence": "A service declares its monitors, SLO targets and dashboards under one contract key, so an impact question walks service to monitor to dashboard."
  },
  {
   "node": "medulla-federation",
   "class": "FederationPlan",
   "via": "the impact query federates over the code, data and service graphs",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-federation: federated plans across sources (specs/federated-query-and-reasoning)",
   "join_evidence": "crates/medulla-federation: federated plans across sources (specs/federated-query-and-reasoning)"
  },
  {
   "node": "salesforce-agent",
   "class": "Contract",
   "via": "the accounts with contracted SLAs are the Contract and Account records",
   "join_state": "MISSING",
   "join_ref": "gap:customer-commitment-link",
   "join_evidence": "A contract, SLA or opportunity links the services and changes that can breach it under one contract key."
  },
  {
   "node": "twenty-mcp",
   "class": "Opportunity",
   "via": "open opportunities of the same accounts carry the commercial weight",
   "join_state": "MISSING",
   "join_ref": "gap:customer-commitment-link",
   "join_evidence": "A contract, SLA or opportunity links the services and changes that can breach it under one contract key."
  },
  {
   "node": "servicenow-api",
   "class": "Change",
   "via": "the open escalations and change records of the services are CmdbApplication changes",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "atlassian-agent",
   "class": "ConfluencePage",
   "via": "the support runbooks and commitment pages are ConfluencePages with Comments",
   "join_state": "MISSING",
   "join_ref": "gap:customer-commitment-link",
   "join_evidence": "A contract, SLA or opportunity links the services and changes that can breach it under one contract key."
  },
  {
   "node": "plane-agent",
   "class": "Issue",
   "via": "the delivery work items of the release cycle are plane Issues in a Cycle",
   "join_state": "EXISTS",
   "join_ref": "J003",
   "join_evidence": "source_meta ontology_class hints on main declare Issue"
  },
  {
   "node": "mattermost-mcp",
   "class": "Channel",
   "via": "the account owners are notified in the response channels",
   "join_state": "MISSING",
   "join_ref": "gap:incident-timeline-link",
   "join_evidence": "An incident or change record links the notification channels and the outreach surfaces that carry its timeline under one contract key."
  },
  {
   "node": "medulla-owl-reasoner",
   "class": "ClassAssertion",
   "via": "the change, service and commitment classes classify onto one vocabulary",
   "join_state": "EXISTS",
   "join_ref": "the core mappings on main",
   "join_evidence": "the core mappings on main"
  },
  {
   "node": "medulla-document",
   "class": "Document",
   "via": "the commitment pages and the support runbooks are governed documents the verdict cites",
   "join_state": "EXISTS",
   "join_ref": "J071",
   "join_evidence": "capability classes and connector superclasses both name core:Document on main"
  },
  {
   "node": "medulla-sdlc",
   "class": "ControlGate",
   "via": "the verdict is a ControlGate verdict of the delivery lifecycle",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-sdlc; ontology sdlc_lifecycle-v1 (Approval, ControlGate, MergeRequest, PullRequest, WorkflowStep, EscalationRequest)",
   "join_evidence": "crates/medulla-sdlc; ontology sdlc_lifecycle-v1 (Approval, ControlGate, MergeRequest, PullRequest, WorkflowStep, EscalationRequest)"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "block, stage or ship: the options are ranked under the commitment risk",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank: Method::Decide (specs/decision-engine MEDULLA-DECISION-ENGINE-R001)",
   "join_evidence": "crates/medulla-decision-rank: Method::Decide (specs/decision-engine MEDULLA-DECISION-ENGINE-R001)"
  },
  {
   "node": "medulla-prover",
   "class": "Claim",
   "via": "the migration preserves the declared schema invariant: the prover checks the claim through the lean-mcp transport",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-prover (specs/lean-justification-engine MEDULLA-LEAN-JUSTIFICATION-R001)",
   "join_evidence": "crates/medulla-prover (specs/lean-justification-engine MEDULLA-LEAN-JUSTIFICATION-R001)"
  }
 ],
 "hop_count": 22,
 "checks": [
  {
   "layer": "Lean",
   "what": "the migration preserves the declared schema invariant (prover claim, lean-mcp transport)"
  },
  {
   "layer": "SHACL",
   "what": "every at-risk commitment maps to an owner and a notification target before the gate opens"
  }
 ],
 "actions": [
  {
   "action": "block or stage the rollout through the control gate",
   "approval": "engineering manager decides; account owner of each affected contract is notified"
  },
  {
   "action": "open the change record with the commitment list",
   "approval": "service owner accepts the change record"
  },
  {
   "action": "notify account owners and post the decision",
   "approval": "support lead approves the notification list"
  }
 ],
 "agents": [
  "change agent reads the merge request and the indexed change set",
  "impact agent federates the code-data-service-commitment query",
  "gate agent stages the control-gate verdict (human approval gate)",
  "comms agent drafts the notifications (human approval gate)"
 ],
 "missing": [
  "code-data-link",
  "cdc-table-link",
  "secret-repo-reference",
  "service-slo-link",
  "customer-commitment-link",
  "incident-timeline-link"
 ]
}
```

## UC-Q3 — Why did gross margin drop last quarter

**Role:** CFO · **Showcase:** 3 · **Hops:** 21

> Why did gross margin drop last quarter — trace it to invoices, contracts, vendor price changes and project overruns, and fix what is wrong.

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `firefly-iii-mcp` | Transaction | the household and small-business ledger carries the transactions as LedgerTransactions | EXISTS · J031 |
| 2 | `erpnext-agent` | Invoice | the sales invoices are ERPNext documents with a DocumentLifecycle | EXISTS · J021 |
| 3 | `emerald-exchange` | Account | the market side of the books: accounts, positions and exchange candles | EXISTS · J004 |
| 4 | `medulla-finance` | LedgerTransaction | the finance kernel books both ledgers onto the same core vocabulary | EXISTS · J074 |
| 5 | `salesforce-agent` | Contract | the revenue contracts behind the invoices are Contracts of Accounts | MISSING · gap:customer-commitment-link |
| 6 | `twenty-mcp` | CrmNote | the negotiation notes of the same accounts are CrmNotes (a Document) | EXISTS · J021 |
| 7 | `paperless-ngx-mcp` | PaperlessDocumentReference | the scanned invoices and statements live in the document archive | EXISTS · J021 |
| 8 | `stirlingpdf-agent` | PdfPipeline | the statement PDFs are parsed and normalized through the PDF pipeline | EXISTS · J005 |
| 9 | `medulla-document` | Document | the parsed invoices become governed document spans the queries cite | EXISTS · J071 |
| 10 | `clarity-api` | BehaviorInsight | the usage analytics explain demand-side drops behind the margin | MISSING · gap:service-slo-link |
| 11 | `plane-agent` | Issue | the project overruns are the delivery issues of the cycle | EXISTS · J003 |
| 12 | `microsoft-agent` | Calendar | the meeting and approval load behind the overruns is on the calendars | MISSING · gap:process-instance-link |
| 13 | `nextcloud-agent` | File | the shared budget files and versions are Nextcloud files | MISSING · gap:customer-commitment-link |
| 14 | `data-science-mcp` | Experiment | the margin decomposition runs as reproducible experiments on the dataset | EXISTS · engine grounding |
| 15 | `medulla-tsdb` | TimeSeries | price, volume and cost series are time buckets joined as-of the invoice dates | EXISTS · engine grounding |
| 16 | `medulla-finance-market` | Bar | the vendor price change shows up as bars and quotes of the instrument | EXISTS · J073 |
| 17 | `medulla-mining` | AssociationRule | the co-occurrence of cost spikes with vendor and project events is mined as rules | EXISTS · engine grounding |
| 18 | `medulla-owl-reasoner` | ClassAssertion | invoice, contract and overrun classes are classified onto the core vocabulary so one query spans all three | EXISTS · engine grounding |
| 19 | `medulla-shacl` | NodeShape | every invoice line carries a contract reference and a vendor or the shape rejects it | EXISTS · engine grounding |
| 20 | `medulla-decision-rank` | RankedOption | the fix options (credit notes, renegotiation, scope change) are ranked under uncertainty | EXISTS · engine grounding |
| 21 | `medulla-decision-outcomes` | Outcome | the quarter's decisions and their outcomes are sealed for the next review | EXISTS · engine grounding |

### Checks

- **SHACL** — every invoice line keeps a contract reference and a vendor; every variance explanation cites a document span
- **statistical decision** — the margin decomposition is cross-validated and the fix options are ranked under cost and price uncertainty
- **OWL** — invoice, contract and overrun classification lets one query span the three ledgers

### Actions (each with its approval step)

1. draft credit notes for mis-billed lines — *approval:* CFO approves; the account owner of each contract is notified
2. schedule vendor renegotiation tasks — *approval:* procurement lead accepts the task list
3. file the variance report — *approval:* CFO signs the report; the outcome is sealed

### Agent graph

1. ledger agent joins the two ledgers onto the finance vocabulary
2. evidence agent parses invoices and cites document spans
3. analytics agent runs the decomposition experiment
4. decision agent ranks the fixes (human approval gate)
5. report agent files the variance report (human approval gate)

### Missing joins this question exposes

- `customer-commitment-link` → proposed SCION-CUSTOMER-COMMITMENT-R001 (SCION-scion-sdk): commitment-to-service link
- `service-slo-link` → proposed SCION-SERVICE-SLO-R001 (SCION-scion-sdk): service-to-SLO link
- `process-instance-link` → proposed SCION-PROCESS-INSTANCE-R001 (SCION-scion-sdk): process-to-instance link

```json
{
 "id": "UC-Q3",
 "title": "Why did gross margin drop last quarter",
 "role": "CFO",
 "showcase": 3,
 "question": "Why did gross margin drop last quarter \u2014 trace it to invoices, contracts, vendor price changes and project overruns, and fix what is wrong.",
 "hops": [
  {
   "node": "firefly-iii-mcp",
   "class": "Transaction",
   "via": "the household and small-business ledger carries the transactions as LedgerTransactions",
   "join_state": "EXISTS",
   "join_ref": "J031",
   "join_evidence": "connector ontology packs subClassOf core:LedgerTransaction (finance-v1); mapping exists on main"
  },
  {
   "node": "erpnext-agent",
   "class": "Invoice",
   "via": "the sales invoices are ERPNext documents with a DocumentLifecycle",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "emerald-exchange",
   "class": "Account",
   "via": "the market side of the books: accounts, positions and exchange candles",
   "join_state": "EXISTS",
   "join_ref": "J004",
   "join_evidence": "connector ontology packs subClassOf core:Account (finance-v1); mapping exists on main"
  },
  {
   "node": "medulla-finance",
   "class": "LedgerTransaction",
   "via": "the finance kernel books both ledgers onto the same core vocabulary",
   "join_state": "EXISTS",
   "join_ref": "J074",
   "join_evidence": "capability classes and connector superclasses both name core:LedgerTransaction on main"
  },
  {
   "node": "salesforce-agent",
   "class": "Contract",
   "via": "the revenue contracts behind the invoices are Contracts of Accounts",
   "join_state": "MISSING",
   "join_ref": "gap:customer-commitment-link",
   "join_evidence": "A contract, SLA or opportunity links the services and changes that can breach it under one contract key."
  },
  {
   "node": "twenty-mcp",
   "class": "CrmNote",
   "via": "the negotiation notes of the same accounts are CrmNotes (a Document)",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "paperless-ngx-mcp",
   "class": "PaperlessDocumentReference",
   "via": "the scanned invoices and statements live in the document archive",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "stirlingpdf-agent",
   "class": "PdfPipeline",
   "via": "the statement PDFs are parsed and normalized through the PDF pipeline",
   "join_state": "EXISTS",
   "join_ref": "J005",
   "join_evidence": "connector ontology packs subClassOf core:Action (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "medulla-document",
   "class": "Document",
   "via": "the parsed invoices become governed document spans the queries cite",
   "join_state": "EXISTS",
   "join_ref": "J071",
   "join_evidence": "capability classes and connector superclasses both name core:Document on main"
  },
  {
   "node": "clarity-api",
   "class": "BehaviorInsight",
   "via": "the usage analytics explain demand-side drops behind the margin",
   "join_state": "MISSING",
   "join_ref": "gap:service-slo-link",
   "join_evidence": "A service declares its monitors, SLO targets and dashboards under one contract key, so an impact question walks service to monitor to dashboard."
  },
  {
   "node": "plane-agent",
   "class": "Issue",
   "via": "the project overruns are the delivery issues of the cycle",
   "join_state": "EXISTS",
   "join_ref": "J003",
   "join_evidence": "source_meta ontology_class hints on main declare Issue"
  },
  {
   "node": "microsoft-agent",
   "class": "Calendar",
   "via": "the meeting and approval load behind the overruns is on the calendars",
   "join_state": "MISSING",
   "join_ref": "gap:process-instance-link",
   "join_evidence": "A process model links its running instances, the calendar load behind them and the application fact sheets they depend on under one contract key."
  },
  {
   "node": "nextcloud-agent",
   "class": "File",
   "via": "the shared budget files and versions are Nextcloud files",
   "join_state": "MISSING",
   "join_ref": "gap:customer-commitment-link",
   "join_evidence": "A contract, SLA or opportunity links the services and changes that can breach it under one contract key."
  },
  {
   "node": "data-science-mcp",
   "class": "Experiment",
   "via": "the margin decomposition runs as reproducible experiments on the dataset",
   "join_state": "EXISTS",
   "join_ref": "crates: the experiment is an engine-side workload; the connector serves the dataset and results (data-science-mcp declared classes)",
   "join_evidence": "crates: the experiment is an engine-side workload; the connector serves the dataset and results (data-science-mcp declared classes)"
  },
  {
   "node": "medulla-tsdb",
   "class": "TimeSeries",
   "via": "price, volume and cost series are time buckets joined as-of the invoice dates",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tsdb: time_bucket aggregates and ASOF joins (docs/capabilities.md)",
   "join_evidence": "crates/medulla-tsdb: time_bucket aggregates and ASOF joins (docs/capabilities.md)"
  },
  {
   "node": "medulla-finance-market",
   "class": "Bar",
   "via": "the vendor price change shows up as bars and quotes of the instrument",
   "join_state": "EXISTS",
   "join_ref": "J073",
   "join_evidence": "capability classes and connector superclasses both name core:FinancialInstrument on main"
  },
  {
   "node": "medulla-mining",
   "class": "AssociationRule",
   "via": "the co-occurrence of cost spikes with vendor and project events is mined as rules",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-mining: itemsets, rules and deviations (ontology process_intelligence-v1)",
   "join_evidence": "crates/medulla-mining: itemsets, rules and deviations (ontology process_intelligence-v1)"
  },
  {
   "node": "medulla-owl-reasoner",
   "class": "ClassAssertion",
   "via": "invoice, contract and overrun classes are classified onto the core vocabulary so one query spans all three",
   "join_state": "EXISTS",
   "join_ref": "the core mappings on main: J021 document spine, J031 ledger spine",
   "join_evidence": "the core mappings on main: J021 document spine, J031 ledger spine"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every invoice line carries a contract reference and a vendor or the shape rejects it",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl: shapes and the commit-path guard",
   "join_evidence": "crates/medulla-shacl: shapes and the commit-path guard"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "the fix options (credit notes, renegotiation, scope change) are ranked under uncertainty",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank: Method::Decide",
   "join_evidence": "crates/medulla-decision-rank: Method::Decide"
  },
  {
   "node": "medulla-decision-outcomes",
   "class": "Outcome",
   "via": "the quarter's decisions and their outcomes are sealed for the next review",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-outcome-types",
   "join_evidence": "crates/medulla-decision-outcome-types"
  }
 ],
 "hop_count": 21,
 "checks": [
  {
   "layer": "SHACL",
   "what": "every invoice line keeps a contract reference and a vendor; every variance explanation cites a document span"
  },
  {
   "layer": "statistical decision",
   "what": "the margin decomposition is cross-validated and the fix options are ranked under cost and price uncertainty"
  },
  {
   "layer": "OWL",
   "what": "invoice, contract and overrun classification lets one query span the three ledgers"
  }
 ],
 "actions": [
  {
   "action": "draft credit notes for mis-billed lines",
   "approval": "CFO approves; the account owner of each contract is notified"
  },
  {
   "action": "schedule vendor renegotiation tasks",
   "approval": "procurement lead accepts the task list"
  },
  {
   "action": "file the variance report",
   "approval": "CFO signs the report; the outcome is sealed"
  }
 ],
 "agents": [
  "ledger agent joins the two ledgers onto the finance vocabulary",
  "evidence agent parses invoices and cites document spans",
  "analytics agent runs the decomposition experiment",
  "decision agent ranks the fixes (human approval gate)",
  "report agent files the variance report (human approval gate)"
 ],
 "missing": [
  "customer-commitment-link",
  "service-slo-link",
  "process-instance-link"
 ]
}
```

## UC-Q4 — Retiring an application: what breaks

**Role:** enterprise architect · **Showcase:** 4 · **Hops:** 17

> If we retire this application, which processes, personal-data flows, controls, contracts and people break?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `leanix-agent` | Application | the application to retire is a FactSheet with its ITComponents and Interfaces | MISSING · gap:process-instance-link |
| 2 | `archimate-mcp` | ApplicationService | the services it realizes are ArchiMate elements of the model | MISSING · gap:process-instance-link |
| 3 | `aris-mcp` | EpcApplicationSystem | the same system in the process view is an EPC application system with its EpcDocument | EXISTS · J021 |
| 4 | `egeria-mcp` | CatalogLineageRelationship | the metadata lineage shows what reads and writes its data assets | EXISTS · engine grounding |
| 5 | `camunda-mcp` | BpmnDefinitions | the processes that invoke it are BPMN definitions with their lanes and events | EXISTS · J021 |
| 6 | `servicenow-api` | CmdbBusinessService | the business services it supports are CmdbBusinessServices linked by CIRelationships | EXISTS · J021 |
| 7 | `onetrust-api` | Inventory | the personal-data flows through it are Inventory records with DataElements and ConsentReceipts | MISSING · gap:control-evidence-link |
| 8 | `ciso-assistant-api` | Control | the controls that depend on it are Controls with their Evidence | MISSING · gap:control-evidence-link |
| 9 | `okta-agent` | Application | the federated applications and their GroupRules break with it | EXISTS · J026 |
| 10 | `salesforce-agent` | Account | the customer accounts served by it are Accounts with Cases | MISSING · gap:customer-commitment-link |
| 11 | `sql-mcp` | DatabaseSchema | the schemas it owns are DatabaseSchemas with their tables and views | MISSING · gap:code-data-link |
| 12 | `microsoft-agent` | Account | the mailboxes, sites and shared accounts of its team are Microsoft accounts | MISSING · gap:workload-identity-link |
| 13 | `plane-agent` | ProjectState | the open work items that depend on it are plane ProjectStates | EXISTS · J003 |
| 14 | `medulla-virtual-graph` | VirtualMapping | the decommission query maps over the virtual graphs of every source instead of moving data | EXISTS · engine grounding |
| 15 | `medulla-shacl` | NodeShape | every personal-data flow keeps a lawful basis after the change or the shape rejects the plan | EXISTS · engine grounding |
| 16 | `medulla-decision-policy` | Policy | the decommission order respects hard constraints (no process loses its only executor) | EXISTS · engine grounding |
| 17 | `medulla-sdlc` | Approval | the decommission plan is an Approval workflow with its ControlGates | EXISTS · engine grounding |

### Checks

- **SHACL** — every personal-data flow keeps a lawful basis after the change
- **OWL** — the application, service and process classes classify onto one vocabulary so the breakage query spans EA, process and data

### Actions (each with its approval step)

1. draft the decommission plan with per-step approvals — *approval:* enterprise architect drafts; application owner and compliance officer approve each step
2. re-point the processes and retire the federated applications — *approval:* process owner approves the re-pointing; identity owner approves the retirements

### Agent graph

1. architecture agent walks the EA and lineage graphs
2. privacy agent checks the personal-data flows against the lawful-basis shape
3. planner agent solves the decommission order under constraints (human approval gate)
4. lifecycle agent routes the approvals (human approval gate)

### Missing joins this question exposes

- `process-instance-link` → proposed SCION-PROCESS-INSTANCE-R001 (SCION-scion-sdk): process-to-instance link
- `control-evidence-link` → proposed SCION-CONTROL-EVIDENCE-R001 (SCION-scion-sdk): control-to-evidence link
- `customer-commitment-link` → proposed SCION-CUSTOMER-COMMITMENT-R001 (SCION-scion-sdk): commitment-to-service link
- `code-data-link` → proposed SCION-CODE-DATA-R001 (SCION-scion-sdk): code-to-data link
- `workload-identity-link` → proposed SCION-WORKLOAD-IDENTITY-R001 (SCION-scion-sdk): identity-to-workload link

```json
{
 "id": "UC-Q4",
 "title": "Retiring an application: what breaks",
 "role": "enterprise architect",
 "showcase": 4,
 "question": "If we retire this application, which processes, personal-data flows, controls, contracts and people break?",
 "hops": [
  {
   "node": "leanix-agent",
   "class": "Application",
   "via": "the application to retire is a FactSheet with its ITComponents and Interfaces",
   "join_state": "MISSING",
   "join_ref": "gap:process-instance-link",
   "join_evidence": "A process model links its running instances, the calendar load behind them and the application fact sheets they depend on under one contract key."
  },
  {
   "node": "archimate-mcp",
   "class": "ApplicationService",
   "via": "the services it realizes are ArchiMate elements of the model",
   "join_state": "MISSING",
   "join_ref": "gap:process-instance-link",
   "join_evidence": "A process model links its running instances, the calendar load behind them and the application fact sheets they depend on under one contract key."
  },
  {
   "node": "aris-mcp",
   "class": "EpcApplicationSystem",
   "via": "the same system in the process view is an EPC application system with its EpcDocument",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "egeria-mcp",
   "class": "CatalogLineageRelationship",
   "via": "the metadata lineage shows what reads and writes its data assets",
   "join_state": "EXISTS",
   "join_ref": "crates: lineage is served by the metadata connector; the catalog assets are CatalogDataAssets (egeria-mcp declared classes)",
   "join_evidence": "crates: lineage is served by the metadata connector; the catalog assets are CatalogDataAssets (egeria-mcp declared classes)"
  },
  {
   "node": "camunda-mcp",
   "class": "BpmnDefinitions",
   "via": "the processes that invoke it are BPMN definitions with their lanes and events",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "servicenow-api",
   "class": "CmdbBusinessService",
   "via": "the business services it supports are CmdbBusinessServices linked by CIRelationships",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "onetrust-api",
   "class": "Inventory",
   "via": "the personal-data flows through it are Inventory records with DataElements and ConsentReceipts",
   "join_state": "MISSING",
   "join_ref": "gap:control-evidence-link",
   "join_evidence": "A control, assessment or compliance issue links the assets, identities and incidents its evidence covers under one contract key."
  },
  {
   "node": "ciso-assistant-api",
   "class": "Control",
   "via": "the controls that depend on it are Controls with their Evidence",
   "join_state": "MISSING",
   "join_ref": "gap:control-evidence-link",
   "join_evidence": "A control, assessment or compliance issue links the assets, identities and incidents its evidence covers under one contract key."
  },
  {
   "node": "okta-agent",
   "class": "Application",
   "via": "the federated applications and their GroupRules break with it",
   "join_state": "EXISTS",
   "join_ref": "J026",
   "join_evidence": "connector ontology packs subClassOf core:IdentityGroup (identity-v1); mapping exists on main"
  },
  {
   "node": "salesforce-agent",
   "class": "Account",
   "via": "the customer accounts served by it are Accounts with Cases",
   "join_state": "MISSING",
   "join_ref": "gap:customer-commitment-link",
   "join_evidence": "A contract, SLA or opportunity links the services and changes that can breach it under one contract key."
  },
  {
   "node": "sql-mcp",
   "class": "DatabaseSchema",
   "via": "the schemas it owns are DatabaseSchemas with their tables and views",
   "join_state": "MISSING",
   "join_ref": "gap:code-data-link",
   "join_evidence": "An indexed code entity links the database tables, topics and document collections it reads and writes under one contract key, extending the repository bridge to data."
  },
  {
   "node": "microsoft-agent",
   "class": "Account",
   "via": "the mailboxes, sites and shared accounts of its team are Microsoft accounts",
   "join_state": "MISSING",
   "join_ref": "gap:workload-identity-link",
   "join_evidence": "One contract key links an identity-provider application to the workloads, hosts and devices it protects, so an access question walks identity to workload in one hop."
  },
  {
   "node": "plane-agent",
   "class": "ProjectState",
   "via": "the open work items that depend on it are plane ProjectStates",
   "join_state": "EXISTS",
   "join_ref": "J003",
   "join_evidence": "source_meta ontology_class hints on main declare Issue"
  },
  {
   "node": "medulla-virtual-graph",
   "class": "VirtualMapping",
   "via": "the decommission query maps over the virtual graphs of every source instead of moving data",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-virtual-graph: OBDA mappings and source authority (specs/unified-data-plane, specs/source-authority)",
   "join_evidence": "crates/medulla-virtual-graph: OBDA mappings and source authority (specs/unified-data-plane, specs/source-authority)"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every personal-data flow keeps a lawful basis after the change or the shape rejects the plan",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl; the showcase contract: lawful basis is kept after the change",
   "join_evidence": "crates/medulla-shacl; the showcase contract: lawful basis is kept after the change"
  },
  {
   "node": "medulla-decision-policy",
   "class": "Policy",
   "via": "the decommission order respects hard constraints (no process loses its only executor)",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-policy: bounded exact solve (specs/decision-engine)",
   "join_evidence": "crates/medulla-decision-policy: bounded exact solve (specs/decision-engine)"
  },
  {
   "node": "medulla-sdlc",
   "class": "Approval",
   "via": "the decommission plan is an Approval workflow with its ControlGates",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-sdlc; ontology sdlc_lifecycle-v1",
   "join_evidence": "crates/medulla-sdlc; ontology sdlc_lifecycle-v1"
  }
 ],
 "hop_count": 17,
 "checks": [
  {
   "layer": "SHACL",
   "what": "every personal-data flow keeps a lawful basis after the change"
  },
  {
   "layer": "OWL",
   "what": "the application, service and process classes classify onto one vocabulary so the breakage query spans EA, process and data"
  }
 ],
 "actions": [
  {
   "action": "draft the decommission plan with per-step approvals",
   "approval": "enterprise architect drafts; application owner and compliance officer approve each step"
  },
  {
   "action": "re-point the processes and retire the federated applications",
   "approval": "process owner approves the re-pointing; identity owner approves the retirements"
  }
 ],
 "agents": [
  "architecture agent walks the EA and lineage graphs",
  "privacy agent checks the personal-data flows against the lawful-basis shape",
  "planner agent solves the decommission order under constraints (human approval gate)",
  "lifecycle agent routes the approvals (human approval gate)"
 ],
 "missing": [
  "process-instance-link",
  "control-evidence-link",
  "customer-commitment-link",
  "code-data-link",
  "workload-identity-link"
 ]
}
```

## UC-Q5 — Wildfire approaching the sites

**Role:** SRE · **Showcase:** 5 · **Hops:** 32

> A wildfire is moving toward our sites. Who and what is in its path, which routes close, when can a satellite confirm it, and protect what we can.

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `wildfire-firms-mcp` | WildfireEvent | the fire is a geospatial event with its detection history | EXISTS · J002 |
| 2 | `weather-observations-mcp` | Prediction | the wind and the advisory forecasts drive the predicted spread (predictedFor) | EXISTS · engine grounding |
| 3 | `air-quality-mcp` | AirQualityObservation | the smoke plume shows up as air quality observations downwind | EXISTS · engine grounding |
| 4 | `earth-observation-mcp` | CoverageVolume | the satellite coverage volumes over the fire are the confirmations to wait for | EXISTS · engine grounding |
| 5 | `orbital-catalog-mcp` | SpaceObject | the imaging satellites are SpaceObjects whose revisit times gate the confirmation | EXISTS · engine grounding |
| 6 | `seismic-events-mcp` | EarthquakeEvent | the seismic feed rules out quake-driven road damage on the same corridors | EXISTS · engine grounding |
| 7 | `public-cameras-mcp` | Camera | the roadside cameras of the corridors are Cameras with ofCamera relations | EXISTS · engine grounding |
| 8 | `medulla-video` | Video | the camera feeds are governed video the frames can be cited from | EXISTS · engine grounding |
| 9 | `transit-mobility-mcp` | BikeshareStation | the transit closures hit the stations and routes of the affected corridors | EXISTS · engine grounding |
| 10 | `flight-sources-mcp` | Fix | the airport fixes show whether the airspace and airports stay open | EXISTS · J002 |
| 11 | `geo-news-mcp` | CodedEvent | the local disputes, closures and approvals are coded events with places | EXISTS · engine grounding |
| 12 | `medulla-geo` | Geometry | the path overlay: the fire polygon against the site geometries (within, intersects, nearest) | EXISTS · engine grounding |
| 13 | `medulla-tsdb` | TimeBucket | the growth, heat and air-quality trends are time buckets as-of the fire hours | EXISTS · engine grounding |
| 14 | `medulla-owl-reasoner` | ClassAssertion | the event, prediction and coverage classes classify onto the geospatial vocabulary so one query spans fire, weather, imagery and cameras | EXISTS · engine grounding |
| 15 | `medulla-federation` | FederationPlan | the plan federates the public feeds and the internal site graph in one query | EXISTS · engine grounding |
| 16 | `medulla-virtual-graph` | SourceAuthority | every public feed's authority is named so the operators see who stated what | EXISTS · engine grounding |
| 17 | `medulla-image` | Image | the satellite frames over the fire front are images with their regions | EXISTS · engine grounding |
| 18 | `medulla-document` | Document | the evacuation orders and the site safety plans are governed documents | EXISTS · engine grounding |
| 19 | `medulla-mining` | AssociationRule | what worked in past incidents on similar feeds is mined as rules | EXISTS · engine grounding |
| 20 | `medulla-shex` | ShapeExpression | the public feeds conform to their boundary shapes before the plan trusts them | EXISTS · engine grounding |
| 21 | `home-assistant-agent` | Device | the building devices: air handling, alarms and shutters of the threatened Area | MISSING · gap:workload-inventory-link |
| 22 | `systems-manager` | HardwareNode | the workloads to move are HardwareNodes and SystemServices | MISSING · gap:workload-inventory-link |
| 23 | `mattermost-mcp` | Channel | the affected-route notifications go to the response channels | MISSING · gap:incident-timeline-link |
| 24 | `plane-agent` | Issue | the protection work items are plane Issues in the incident cycle | EXISTS · J003 |
| 25 | `medulla-shacl` | NodeShape | every threatened site keeps an evacuation route, an air-handling state and a notification target or the shape rejects the plan | EXISTS · engine grounding |
| 26 | `medulla-decision-rank` | RankedOption | the protection options are ranked under spread uncertainty | EXISTS · engine grounding |
| 27 | `medulla-decision-policy` | HardConstraint | the hard constraints: no route closure without a notification, no workload move without capacity | EXISTS · engine grounding |
| 28 | `medulla-decision-outcomes` | Outcome | the incident outcomes and what worked are sealed for the next event | EXISTS · engine grounding |
| 29 | `medulla-audio-tts` | SynthesizedAudio | the shelter and public announcements are synthesized speech | EXISTS · engine grounding |
| 30 | `medulla-audio-asr` | Transcript | the incident-command radio is transcribed and aligned to the audio | EXISTS · engine grounding |
| 31 | `medulla-sdlc` | Approval | the protection actions route as approvals through the lifecycle | EXISTS · engine grounding |
| 32 | `medulla-prover` | Claim | the evacuation claim: every threatened address is inside a published route — the prover checks it | EXISTS · engine grounding |

### Checks

- **OWL** — the geospatial vocabulary classifies fire, predictions, coverage volumes and cameras into one queried graph
- **SHACL** — every threatened site keeps an evacuation route, an air-handling state and a notification target
- **statistical decision** — spread and protection options are ranked under uncertainty with hard constraints enforced

### Actions (each with its approval step)

1. switch building air handling to recirculate — *approval:* facilities owner approves; safety officer co-signs
2. move workloads off the threatened hosts — *approval:* SRE on-call approves within the capacity constraint
3. notify people on affected routes and close them — *approval:* comms lead approves the notification list; transit owner approves closures

### Agent graph

1. hazard agent tracks the fire, wind and imagery revisit
2. geo agent computes the path overlay over sites and corridors
3. facilities agent stages the building actions (human approval gate)
4. platform agent moves the workloads (human approval gate)
5. comms agent notifies routes and channels (human approval gate)
6. decision agent ranks and seals the outcome

### Missing joins this question exposes

- `workload-inventory-link` → proposed SCION-WORKLOAD-INVENTORY-R001 (SCION-scion-sdk): workload inventory link
- `incident-timeline-link` → proposed SCION-INCIDENT-TIMELINE-R001 (SCION-scion-sdk): incident-to-timeline link

```json
{
 "id": "UC-Q5",
 "title": "Wildfire approaching the sites",
 "role": "SRE",
 "showcase": 5,
 "question": "A wildfire is moving toward our sites. Who and what is in its path, which routes close, when can a satellite confirm it, and protect what we can.",
 "hops": [
  {
   "node": "wildfire-firms-mcp",
   "class": "WildfireEvent",
   "via": "the fire is a geospatial event with its detection history",
   "join_state": "EXISTS",
   "join_ref": "J002",
   "join_evidence": "source_meta ontology_class hints on main resolve to Fix (core module geospatial-v1); scion_sdk/geospatial/mappings.py GEOSPATIAL_CLASS_IRIS"
  },
  {
   "node": "weather-observations-mcp",
   "class": "Prediction",
   "via": "the wind and the advisory forecasts drive the predicted spread (predictedFor)",
   "join_state": "EXISTS",
   "join_ref": "the geospatial vocabulary declares predictedFor (geospatial-v1); the cyclone connector's streams map to Prediction on main",
   "join_evidence": "the geospatial vocabulary declares predictedFor (geospatial-v1); the cyclone connector's streams map to Prediction on main"
  },
  {
   "node": "air-quality-mcp",
   "class": "AirQualityObservation",
   "via": "the smoke plume shows up as air quality observations downwind",
   "join_state": "EXISTS",
   "join_ref": "the air-quality stream maps onto the core environment vocabulary on main (environment-v1 WeatherObservation family)",
   "join_evidence": "the air-quality stream maps onto the core environment vocabulary on main (environment-v1 WeatherObservation family)"
  },
  {
   "node": "earth-observation-mcp",
   "class": "CoverageVolume",
   "via": "the satellite coverage volumes over the fire are the confirmations to wait for",
   "join_state": "EXISTS",
   "join_ref": "earth-observation streams map to CoverageVolume on main (geospatial-v1)",
   "join_evidence": "earth-observation streams map to CoverageVolume on main (geospatial-v1)"
  },
  {
   "node": "orbital-catalog-mcp",
   "class": "SpaceObject",
   "via": "the imaging satellites are SpaceObjects whose revisit times gate the confirmation",
   "join_state": "EXISTS",
   "join_ref": "orbital-catalog streams map to SpaceObject on main (geospatial-v1)",
   "join_evidence": "orbital-catalog streams map to SpaceObject on main (geospatial-v1)"
  },
  {
   "node": "seismic-events-mcp",
   "class": "EarthquakeEvent",
   "via": "the seismic feed rules out quake-driven road damage on the same corridors",
   "join_state": "EXISTS",
   "join_ref": "seismic streams map to EarthquakeEvent on main (geospatial-v1)",
   "join_evidence": "seismic streams map to EarthquakeEvent on main (geospatial-v1)"
  },
  {
   "node": "public-cameras-mcp",
   "class": "Camera",
   "via": "the roadside cameras of the corridors are Cameras with ofCamera relations",
   "join_state": "EXISTS",
   "join_ref": "public-cameras streams map to Camera on main (geospatial-v1)",
   "join_evidence": "public-cameras streams map to Camera on main (geospatial-v1)"
  },
  {
   "node": "medulla-video",
   "class": "Video",
   "via": "the camera feeds are governed video the frames can be cited from",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-video: governed video serving (docs/capabilities.md)",
   "join_evidence": "crates/medulla-video: governed video serving (docs/capabilities.md)"
  },
  {
   "node": "transit-mobility-mcp",
   "class": "BikeshareStation",
   "via": "the transit closures hit the stations and routes of the affected corridors",
   "join_state": "EXISTS",
   "join_ref": "the transit streams resolve their ontology hints against the packaged core vocabulary on main (transit-mobility connector_sources.py)",
   "join_evidence": "the transit streams resolve their ontology hints against the packaged core vocabulary on main (transit-mobility connector_sources.py)"
  },
  {
   "node": "flight-sources-mcp",
   "class": "Fix",
   "via": "the airport fixes show whether the airspace and airports stay open",
   "join_state": "EXISTS",
   "join_ref": "J002",
   "join_evidence": "source_meta ontology_class hints on main resolve to Fix (core module geospatial-v1); scion_sdk/geospatial/mappings.py GEOSPATIAL_CLASS_IRIS"
  },
  {
   "node": "geo-news-mcp",
   "class": "CodedEvent",
   "via": "the local disputes, closures and approvals are coded events with places",
   "join_state": "EXISTS",
   "join_ref": "the geo-news streams declare their record types on main (geo-news-mcp connector_sources.py)",
   "join_evidence": "the geo-news streams declare their record types on main (geo-news-mcp connector_sources.py)"
  },
  {
   "node": "medulla-geo",
   "class": "Geometry",
   "via": "the path overlay: the fire polygon against the site geometries (within, intersects, nearest)",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-geo: spatial index over the OGC model (docs/capabilities.md)",
   "join_evidence": "crates/medulla-geo: spatial index over the OGC model (docs/capabilities.md)"
  },
  {
   "node": "medulla-tsdb",
   "class": "TimeBucket",
   "via": "the growth, heat and air-quality trends are time buckets as-of the fire hours",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tsdb: time_bucket and ASOF joins",
   "join_evidence": "crates/medulla-tsdb: time_bucket and ASOF joins"
  },
  {
   "node": "medulla-owl-reasoner",
   "class": "ClassAssertion",
   "via": "the event, prediction and coverage classes classify onto the geospatial vocabulary so one query spans fire, weather, imagery and cameras",
   "join_state": "EXISTS",
   "join_ref": "the core mappings on main: geospatial-v1 twenty classes",
   "join_evidence": "the core mappings on main: geospatial-v1 twenty classes"
  },
  {
   "node": "medulla-federation",
   "class": "FederationPlan",
   "via": "the plan federates the public feeds and the internal site graph in one query",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-federation",
   "join_evidence": "crates/medulla-federation"
  },
  {
   "node": "medulla-virtual-graph",
   "class": "SourceAuthority",
   "via": "every public feed's authority is named so the operators see who stated what",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-virtual-graph (specs/source-authority)",
   "join_evidence": "crates/medulla-virtual-graph (specs/source-authority)"
  },
  {
   "node": "medulla-image",
   "class": "Image",
   "via": "the satellite frames over the fire front are images with their regions",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-image (docs/capabilities.md)",
   "join_evidence": "crates/medulla-image (docs/capabilities.md)"
  },
  {
   "node": "medulla-document",
   "class": "Document",
   "via": "the evacuation orders and the site safety plans are governed documents",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-document (docs/capabilities.md)",
   "join_evidence": "crates/medulla-document (docs/capabilities.md)"
  },
  {
   "node": "medulla-mining",
   "class": "AssociationRule",
   "via": "what worked in past incidents on similar feeds is mined as rules",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-mining",
   "join_evidence": "crates/medulla-mining"
  },
  {
   "node": "medulla-shex",
   "class": "ShapeExpression",
   "via": "the public feeds conform to their boundary shapes before the plan trusts them",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shex: Method::ShexValidate (docs/capabilities.md)",
   "join_evidence": "crates/medulla-shex: Method::ShexValidate (docs/capabilities.md)"
  },
  {
   "node": "home-assistant-agent",
   "class": "Device",
   "via": "the building devices: air handling, alarms and shutters of the threatened Area",
   "join_state": "MISSING",
   "join_ref": "gap:workload-inventory-link",
   "join_evidence": "Two workload inventories (orchestration cluster, container platform, home devices, systems packages) declare the same running thing under one contract key."
  },
  {
   "node": "systems-manager",
   "class": "HardwareNode",
   "via": "the workloads to move are HardwareNodes and SystemServices",
   "join_state": "MISSING",
   "join_ref": "gap:workload-inventory-link",
   "join_evidence": "Two workload inventories (orchestration cluster, container platform, home devices, systems packages) declare the same running thing under one contract key."
  },
  {
   "node": "mattermost-mcp",
   "class": "Channel",
   "via": "the affected-route notifications go to the response channels",
   "join_state": "MISSING",
   "join_ref": "gap:incident-timeline-link",
   "join_evidence": "An incident or change record links the notification channels and the outreach surfaces that carry its timeline under one contract key."
  },
  {
   "node": "plane-agent",
   "class": "Issue",
   "via": "the protection work items are plane Issues in the incident cycle",
   "join_state": "EXISTS",
   "join_ref": "J003",
   "join_evidence": "source_meta ontology_class hints on main declare Issue"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every threatened site keeps an evacuation route, an air-handling state and a notification target or the shape rejects the plan",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl",
   "join_evidence": "crates/medulla-shacl"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "the protection options are ranked under spread uncertainty",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank",
   "join_evidence": "crates/medulla-decision-rank"
  },
  {
   "node": "medulla-decision-policy",
   "class": "HardConstraint",
   "via": "the hard constraints: no route closure without a notification, no workload move without capacity",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-policy",
   "join_evidence": "crates/medulla-decision-policy"
  },
  {
   "node": "medulla-decision-outcomes",
   "class": "Outcome",
   "via": "the incident outcomes and what worked are sealed for the next event",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-outcome-types",
   "join_evidence": "crates/medulla-decision-outcome-types"
  },
  {
   "node": "medulla-audio-tts",
   "class": "SynthesizedAudio",
   "via": "the shelter and public announcements are synthesized speech",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tts-piper (docs/architecture/native_tts_piper.md)",
   "join_evidence": "crates/medulla-tts-piper (docs/architecture/native_tts_piper.md)"
  },
  {
   "node": "medulla-audio-asr",
   "class": "Transcript",
   "via": "the incident-command radio is transcribed and aligned to the audio",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-asr-whisper (docs/architecture/native_asr.md)",
   "join_evidence": "crates/medulla-asr-whisper (docs/architecture/native_asr.md)"
  },
  {
   "node": "medulla-sdlc",
   "class": "Approval",
   "via": "the protection actions route as approvals through the lifecycle",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-sdlc; ontology sdlc_lifecycle-v1",
   "join_evidence": "crates/medulla-sdlc; ontology sdlc_lifecycle-v1"
  },
  {
   "node": "medulla-prover",
   "class": "Claim",
   "via": "the evacuation claim: every threatened address is inside a published route \u2014 the prover checks it",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-prover: Method::JustifyClaim",
   "join_evidence": "crates/medulla-prover: Method::JustifyClaim"
  }
 ],
 "hop_count": 32,
 "checks": [
  {
   "layer": "OWL",
   "what": "the geospatial vocabulary classifies fire, predictions, coverage volumes and cameras into one queried graph"
  },
  {
   "layer": "SHACL",
   "what": "every threatened site keeps an evacuation route, an air-handling state and a notification target"
  },
  {
   "layer": "statistical decision",
   "what": "spread and protection options are ranked under uncertainty with hard constraints enforced"
  }
 ],
 "actions": [
  {
   "action": "switch building air handling to recirculate",
   "approval": "facilities owner approves; safety officer co-signs"
  },
  {
   "action": "move workloads off the threatened hosts",
   "approval": "SRE on-call approves within the capacity constraint"
  },
  {
   "action": "notify people on affected routes and close them",
   "approval": "comms lead approves the notification list; transit owner approves closures"
  }
 ],
 "agents": [
  "hazard agent tracks the fire, wind and imagery revisit",
  "geo agent computes the path overlay over sites and corridors",
  "facilities agent stages the building actions (human approval gate)",
  "platform agent moves the workloads (human approval gate)",
  "comms agent notifies routes and channels (human approval gate)",
  "decision agent ranks and seals the outcome"
 ],
 "missing": [
  "workload-inventory-link",
  "incident-timeline-link"
 ]
}
```

## UC-Q6 — Does the paper's result hold, and does our code match it

**Role:** researcher · **Showcase:** 6 · **Hops:** 22

> Does this paper's main result hold, does our implementation match it, and where does our code disagree?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `scholarx` | Paper | the paper is a Paper with its sources and research category | EXISTS · J021 |
| 2 | `world-reference-mcp` | ReferenceTerm | the theorem's terms align to reference terms and taxa | EXISTS · engine grounding |
| 3 | `searxng-mcp` | SearchResult | the related work is retrieved from the self-hosted search engine | EXISTS · J052 |
| 4 | `webarchiver` | WebPageScreenshot | the primary web sources are captured with screenshots and link lists | MISSING · gap:source-citation-link |
| 5 | `freshrss-agent` | RssFeed | the field's feeds are tracked as RssFeeds with their Documents | EXISTS · J021 |
| 6 | `archivebox-api` | WebSnapshot | the durable captures are WebSnapshots of the ArchiveCrawl | MISSING · gap:source-citation-link |
| 7 | `lean-mcp` | Theorem | the stated theorem is checked in its Lean declaration through lean_check | EXISTS · engine grounding |
| 8 | `medulla-prover` | ProofReceipt | the proof receipt and the justified claims are engine-side facts | EXISTS · engine grounding |
| 9 | `jena-mcp` | RdfGraph | the paper's RDF statements are queried in the triple store | EXISTS · J052 |
| 10 | `vector-mcp` | VectorChunk | the embeddings of the paper and the code comments are VectorChunks of a VectorCollection | MISSING · gap:code-data-link |
| 11 | `data-science-mcp` | Experiment | the reproduction experiment runs against the same dataset splits | EXISTS · engine grounding |
| 12 | `gitlab-api` | MergeRequest | the implementation lives in the merge requests of the project | EXISTS · J003 |
| 13 | `repository-manager` | GitRepository | the checked-out repository is a GitRepository with its worktrees | EXISTS · J003 |
| 14 | `plane-agent` | Issue | the gap work items are filed as plane Issues | EXISTS · J003 |
| 15 | `medulla-repository-index` | CodeEntity | the implementation lines are indexed code entities behind the bridge | INFERRABLE · J083 |
| 16 | `medulla-document` | Document | the paper PDF is decoded into governed document spans the claims cite | EXISTS · J071 |
| 17 | `medulla-owl-reasoner` | ClassAssertion | paper, theorem and code-entity classes classify onto the core vocabulary | EXISTS · engine grounding |
| 18 | `medulla-federation` | FederationPlan | one plan federates the paper graph, the code graph and the store | EXISTS · engine grounding |
| 19 | `medulla-shacl` | NodeShape | every claim cites a source span and every span keeps its capture or the shape rejects it | EXISTS · engine grounding |
| 20 | `medulla-tsdb` | TimeBucket | the publication and reproduction timeline is a time bucket as-of the paper | EXISTS · engine grounding |
| 21 | `medulla-decision-rank` | RankedOption | which disagreements are real and which are formalization noise is ranked | EXISTS · engine grounding |
| 22 | `medulla-decision-outcomes` | Outcome | the reproduction verdict and its outcome are sealed for the next paper | EXISTS · engine grounding |

### Checks

- **Lean** — check the stated theorem; flag the implementation lines that break its hypotheses (lean_check through the transport)
- **statistical decision** — reproduction experiments and disagreement ranking under measurement noise

### Actions (each with its approval step)

1. file spec rows for the gaps found — *approval:* researcher files; the repo owner of each spec accepts the row
2. open reproduction issues with the disagreeing lines — *approval:* maintainer triages

### Agent graph

1. literature agent collects the paper, terms and captures
2. proof agent states and checks the theorem (human approval gate for new declarations)
3. code agent indexes the implementation and walks the bridge to the claims
4. decision agent ranks the disagreements (human approval gate)

### Missing joins this question exposes

- `source-citation-link` → proposed SCION-SOURCE-CITATION-R001 (SCION-scion-sdk): citation-to-capture link
- `code-data-link` → proposed SCION-CODE-DATA-R001 (SCION-scion-sdk): code-to-data link

```json
{
 "id": "UC-Q6",
 "title": "Does the paper's result hold, and does our code match it",
 "role": "researcher",
 "showcase": 6,
 "question": "Does this paper's main result hold, does our implementation match it, and where does our code disagree?",
 "hops": [
  {
   "node": "scholarx",
   "class": "Paper",
   "via": "the paper is a Paper with its sources and research category",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "world-reference-mcp",
   "class": "ReferenceTerm",
   "via": "the theorem's terms align to reference terms and taxa",
   "join_state": "EXISTS",
   "join_ref": "the reference streams declare their mappings on main (world-reference-mcp)",
   "join_evidence": "the reference streams declare their mappings on main (world-reference-mcp)"
  },
  {
   "node": "searxng-mcp",
   "class": "SearchResult",
   "via": "the related work is retrieved from the self-hosted search engine",
   "join_state": "EXISTS",
   "join_ref": "J052",
   "join_evidence": "connector ontology packs subClassOf core:Server (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "webarchiver",
   "class": "WebPageScreenshot",
   "via": "the primary web sources are captured with screenshots and link lists",
   "join_state": "MISSING",
   "join_ref": "gap:source-citation-link",
   "join_evidence": "A source citation links the archived capture, the search result or the transcript it rests on under one contract key."
  },
  {
   "node": "freshrss-agent",
   "class": "RssFeed",
   "via": "the field's feeds are tracked as RssFeeds with their Documents",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "archivebox-api",
   "class": "WebSnapshot",
   "via": "the durable captures are WebSnapshots of the ArchiveCrawl",
   "join_state": "MISSING",
   "join_ref": "gap:source-citation-link",
   "join_evidence": "A source citation links the archived capture, the search result or the transcript it rests on under one contract key."
  },
  {
   "node": "lean-mcp",
   "class": "Theorem",
   "via": "the stated theorem is checked in its Lean declaration through lean_check",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-prover: the engine never spawns Lean; the lean-mcp connector runs lean_check through the arbora door (specs/lean-justification-engine)",
   "join_evidence": "crates/medulla-prover: the engine never spawns Lean; the lean-mcp connector runs lean_check through the arbora door (specs/lean-justification-engine)"
  },
  {
   "node": "medulla-prover",
   "class": "ProofReceipt",
   "via": "the proof receipt and the justified claims are engine-side facts",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-prover: Method::JustifyClaim",
   "join_evidence": "crates/medulla-prover: Method::JustifyClaim"
  },
  {
   "node": "jena-mcp",
   "class": "RdfGraph",
   "via": "the paper's RDF statements are queried in the triple store",
   "join_state": "EXISTS",
   "join_ref": "J052",
   "join_evidence": "connector ontology packs subClassOf core:Server (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "vector-mcp",
   "class": "VectorChunk",
   "via": "the embeddings of the paper and the code comments are VectorChunks of a VectorCollection",
   "join_state": "MISSING",
   "join_ref": "gap:code-data-link",
   "join_evidence": "An indexed code entity links the database tables, topics and document collections it reads and writes under one contract key, extending the repository bridge to data."
  },
  {
   "node": "data-science-mcp",
   "class": "Experiment",
   "via": "the reproduction experiment runs against the same dataset splits",
   "join_state": "EXISTS",
   "join_ref": "the experiment workload is engine-side; the connector serves datasets and results",
   "join_evidence": "the experiment workload is engine-side; the connector serves datasets and results"
  },
  {
   "node": "gitlab-api",
   "class": "MergeRequest",
   "via": "the implementation lives in the merge requests of the project",
   "join_state": "EXISTS",
   "join_ref": "J003",
   "join_evidence": "source_meta ontology_class hints on main declare Issue"
  },
  {
   "node": "repository-manager",
   "class": "GitRepository",
   "via": "the checked-out repository is a GitRepository with its worktrees",
   "join_state": "EXISTS",
   "join_ref": "J003",
   "join_evidence": "source_meta ontology_class hints on main declare Issue"
  },
  {
   "node": "plane-agent",
   "class": "Issue",
   "via": "the gap work items are filed as plane Issues",
   "join_state": "EXISTS",
   "join_ref": "J003",
   "join_evidence": "source_meta ontology_class hints on main declare Issue"
  },
  {
   "node": "medulla-repository-index",
   "class": "CodeEntity",
   "via": "the implementation lines are indexed code entities behind the bridge",
   "join_state": "INFERRABLE",
   "join_ref": "J083",
   "join_evidence": "repository hydration links indexed entities into the specification bridge: nine typed relations (governsSpecification, specifiedBy, testedBy, releasedIn, ownedByService ...) committed in one envelope (medulla specs/repository-index-and-ingestion MEDULLA-REPO-INGEST-R009/R009.2); enrichment links routes and IaC resources to their owning service (MEDULLA-REPO-INGEST-R602.3)"
  },
  {
   "node": "medulla-document",
   "class": "Document",
   "via": "the paper PDF is decoded into governed document spans the claims cite",
   "join_state": "EXISTS",
   "join_ref": "J071",
   "join_evidence": "capability classes and connector superclasses both name core:Document on main"
  },
  {
   "node": "medulla-owl-reasoner",
   "class": "ClassAssertion",
   "via": "paper, theorem and code-entity classes classify onto the core vocabulary",
   "join_state": "EXISTS",
   "join_ref": "the core mappings on main",
   "join_evidence": "the core mappings on main"
  },
  {
   "node": "medulla-federation",
   "class": "FederationPlan",
   "via": "one plan federates the paper graph, the code graph and the store",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-federation",
   "join_evidence": "crates/medulla-federation"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every claim cites a source span and every span keeps its capture or the shape rejects it",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl",
   "join_evidence": "crates/medulla-shacl"
  },
  {
   "node": "medulla-tsdb",
   "class": "TimeBucket",
   "via": "the publication and reproduction timeline is a time bucket as-of the paper",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tsdb",
   "join_evidence": "crates/medulla-tsdb"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "which disagreements are real and which are formalization noise is ranked",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank",
   "join_evidence": "crates/medulla-decision-rank"
  },
  {
   "node": "medulla-decision-outcomes",
   "class": "Outcome",
   "via": "the reproduction verdict and its outcome are sealed for the next paper",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-outcome-types",
   "join_evidence": "crates/medulla-decision-outcome-types"
  }
 ],
 "hop_count": 22,
 "checks": [
  {
   "layer": "Lean",
   "what": "check the stated theorem; flag the implementation lines that break its hypotheses (lean_check through the transport)"
  },
  {
   "layer": "statistical decision",
   "what": "reproduction experiments and disagreement ranking under measurement noise"
  }
 ],
 "actions": [
  {
   "action": "file spec rows for the gaps found",
   "approval": "researcher files; the repo owner of each spec accepts the row"
  },
  {
   "action": "open reproduction issues with the disagreeing lines",
   "approval": "maintainer triages"
  }
 ],
 "agents": [
  "literature agent collects the paper, terms and captures",
  "proof agent states and checks the theorem (human approval gate for new declarations)",
  "code agent indexes the implementation and walks the bridge to the claims",
  "decision agent ranks the disagreements (human approval gate)"
 ],
 "missing": [
  "source-citation-link",
  "code-data-link"
 ]
}
```

## UC-Q7 — Plan the family reunion

**Role:** parent · **Showcase:** 7 · **Hops:** 15

> Plan the family reunion: who to invite, photos of them together, a menu for everyone's diet, and the trip.

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `gramps-mcp` | Person | the family tree gives the guests: Persons, Families and their Events and Places | MISSING · gap:identity-alias-links |
| 2 | `immich-api` | ImmichPersonRecord | the photos of them together are ImmichAssets tagged with ImmichPersonRecords | MISSING · gap:identity-alias-links |
| 3 | `mealie-mcp` | MealPlan | the menu is a MealPlan of Recipes with their Ingredients | MISSING · gap:meal-nutrition-link |
| 4 | `wger-agent` | MealEntry | everyone's diet limits are MealEntries against their NutrientProfiles | MISSING · gap:meal-nutrition-link |
| 5 | `nextcloud-agent` | AddressBook | the contact lists are the AddressBooks and ContactCards | MISSING · gap:identity-alias-links |
| 6 | `microsoft-agent` | Calendar | the trip dates are checked against everyone's calendars | MISSING · gap:process-instance-link |
| 7 | `weather-observations-mcp` | Prediction | the forecast for the reunion weekend comes from the weather feeds | EXISTS · engine grounding |
| 8 | `transit-mobility-mcp` | BikeshareStation | the local moves are transit routes and bikeshare stations | EXISTS · engine grounding |
| 9 | `flight-sources-mcp` | Fix | the long-distance guests arrive on flights tracked as Fixes | EXISTS · J002 |
| 10 | `home-assistant-agent` | Area | the house prepares itself: the guest Area's devices and readings | MISSING · gap:workload-inventory-link |
| 11 | `jellyfin-mcp` | MediaLibrary | the slideshow of old photos plays from the media library | MISSING · gap:media-library-link |
| 12 | `listmonk-api` | Campaign | the invitations go out as a Campaign of the SubscriptionList | MISSING · gap:incident-timeline-link |
| 13 | `medulla-image` | PerceptualHash | the same faces and places are grouped by perceptual hash across the albums | EXISTS · engine grounding |
| 14 | `medulla-geo` | Geometry | the gathering places are geometries near each other (nearest, within) | EXISTS · engine grounding |
| 15 | `medulla-decision-rank` | RankedOption | the date, menu and route options are ranked under weather and availability | EXISTS · engine grounding |

### Checks

- **SHACL** — every invited person has a contact path, a diet line on the menu and a travel note, or the plan is incomplete
- **statistical decision** — date and menu options ranked under weather and diet constraints

### Actions (each with its approval step)

1. send the invitations — *approval:* the family host approves the list before sending
2. build the shared album and slideshow — *approval:* album owner approves the photo set
3. write the shopping list — *approval:* the host approves the menu first

### Agent graph

1. family agent assembles the guest list from the tree and contacts
2. menu agent checks the diet constraints against the recipes
3. travel agent checks weather, flights and local moves
4. comms agent sends the invitations (human approval gate)

### Missing joins this question exposes

- `identity-alias-links` → proposed SCION-IDENTITY-LINKS-R001 (SCION-scion-sdk): identity alias emission
- `meal-nutrition-link` → proposed SCION-MEAL-NUTRITION-R001 (SCION-scion-sdk): recipe-to-nutrient link
- `process-instance-link` → proposed SCION-PROCESS-INSTANCE-R001 (SCION-scion-sdk): process-to-instance link
- `workload-inventory-link` → proposed SCION-WORKLOAD-INVENTORY-R001 (SCION-scion-sdk): workload inventory link
- `media-library-link` → proposed SCION-MEDIA-LIBRARY-R001 (SCION-scion-sdk): media-item link
- `incident-timeline-link` → proposed SCION-INCIDENT-TIMELINE-R001 (SCION-scion-sdk): incident-to-timeline link

```json
{
 "id": "UC-Q7",
 "title": "Plan the family reunion",
 "role": "parent",
 "showcase": 7,
 "question": "Plan the family reunion: who to invite, photos of them together, a menu for everyone's diet, and the trip.",
 "hops": [
  {
   "node": "gramps-mcp",
   "class": "Person",
   "via": "the family tree gives the guests: Persons, Families and their Events and Places",
   "join_state": "MISSING",
   "join_ref": "gap:identity-alias-links",
   "join_evidence": "Connectors emit identity alias links (the aliasOf property) for the same person across their surfaces; a tenant that imports the identity-links module gets owl:sameAs merging by OWL reasoning. No connector emits alias links on main today."
  },
  {
   "node": "immich-api",
   "class": "ImmichPersonRecord",
   "via": "the photos of them together are ImmichAssets tagged with ImmichPersonRecords",
   "join_state": "MISSING",
   "join_ref": "gap:identity-alias-links",
   "join_evidence": "Connectors emit identity alias links (the aliasOf property) for the same person across their surfaces; a tenant that imports the identity-links module gets owl:sameAs merging by OWL reasoning. No connector emits alias links on main today."
  },
  {
   "node": "mealie-mcp",
   "class": "MealPlan",
   "via": "the menu is a MealPlan of Recipes with their Ingredients",
   "join_state": "MISSING",
   "join_ref": "gap:meal-nutrition-link",
   "join_evidence": "A recipe meal plan links the nutrient requirements it satisfies through the nutrition vocabulary's property chain; the recipe connector declares no core mapping today."
  },
  {
   "node": "wger-agent",
   "class": "MealEntry",
   "via": "everyone's diet limits are MealEntries against their NutrientProfiles",
   "join_state": "MISSING",
   "join_ref": "gap:meal-nutrition-link",
   "join_evidence": "A recipe meal plan links the nutrient requirements it satisfies through the nutrition vocabulary's property chain; the recipe connector declares no core mapping today."
  },
  {
   "node": "nextcloud-agent",
   "class": "AddressBook",
   "via": "the contact lists are the AddressBooks and ContactCards",
   "join_state": "MISSING",
   "join_ref": "gap:identity-alias-links",
   "join_evidence": "Connectors emit identity alias links (the aliasOf property) for the same person across their surfaces; a tenant that imports the identity-links module gets owl:sameAs merging by OWL reasoning. No connector emits alias links on main today."
  },
  {
   "node": "microsoft-agent",
   "class": "Calendar",
   "via": "the trip dates are checked against everyone's calendars",
   "join_state": "MISSING",
   "join_ref": "gap:process-instance-link",
   "join_evidence": "A process model links its running instances, the calendar load behind them and the application fact sheets they depend on under one contract key."
  },
  {
   "node": "weather-observations-mcp",
   "class": "Prediction",
   "via": "the forecast for the reunion weekend comes from the weather feeds",
   "join_state": "EXISTS",
   "join_ref": "the cyclone connector's Prediction streams map on main",
   "join_evidence": "the cyclone connector's Prediction streams map on main"
  },
  {
   "node": "transit-mobility-mcp",
   "class": "BikeshareStation",
   "via": "the local moves are transit routes and bikeshare stations",
   "join_state": "EXISTS",
   "join_ref": "the transit streams resolve their hints on main",
   "join_evidence": "the transit streams resolve their hints on main"
  },
  {
   "node": "flight-sources-mcp",
   "class": "Fix",
   "via": "the long-distance guests arrive on flights tracked as Fixes",
   "join_state": "EXISTS",
   "join_ref": "J002",
   "join_evidence": "source_meta ontology_class hints on main resolve to Fix (core module geospatial-v1); scion_sdk/geospatial/mappings.py GEOSPATIAL_CLASS_IRIS"
  },
  {
   "node": "home-assistant-agent",
   "class": "Area",
   "via": "the house prepares itself: the guest Area's devices and readings",
   "join_state": "MISSING",
   "join_ref": "gap:workload-inventory-link",
   "join_evidence": "Two workload inventories (orchestration cluster, container platform, home devices, systems packages) declare the same running thing under one contract key."
  },
  {
   "node": "jellyfin-mcp",
   "class": "MediaLibrary",
   "via": "the slideshow of old photos plays from the media library",
   "join_state": "MISSING",
   "join_ref": "gap:media-library-link",
   "join_evidence": "Acquisition automation, transfer tools and serving libraries declare the same media item under one contract key."
  },
  {
   "node": "listmonk-api",
   "class": "Campaign",
   "via": "the invitations go out as a Campaign of the SubscriptionList",
   "join_state": "MISSING",
   "join_ref": "gap:incident-timeline-link",
   "join_evidence": "An incident or change record links the notification channels and the outreach surfaces that carry its timeline under one contract key."
  },
  {
   "node": "medulla-image",
   "class": "PerceptualHash",
   "via": "the same faces and places are grouped by perceptual hash across the albums",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-image: format facts, perceptual hash and regions (docs/capabilities.md)",
   "join_evidence": "crates/medulla-image: format facts, perceptual hash and regions (docs/capabilities.md)"
  },
  {
   "node": "medulla-geo",
   "class": "Geometry",
   "via": "the gathering places are geometries near each other (nearest, within)",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-geo",
   "join_evidence": "crates/medulla-geo"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "the date, menu and route options are ranked under weather and availability",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank",
   "join_evidence": "crates/medulla-decision-rank"
  }
 ],
 "hop_count": 15,
 "checks": [
  {
   "layer": "SHACL",
   "what": "every invited person has a contact path, a diet line on the menu and a travel note, or the plan is incomplete"
  },
  {
   "layer": "statistical decision",
   "what": "date and menu options ranked under weather and diet constraints"
  }
 ],
 "actions": [
  {
   "action": "send the invitations",
   "approval": "the family host approves the list before sending"
  },
  {
   "action": "build the shared album and slideshow",
   "approval": "album owner approves the photo set"
  },
  {
   "action": "write the shopping list",
   "approval": "the host approves the menu first"
  }
 ],
 "agents": [
  "family agent assembles the guest list from the tree and contacts",
  "menu agent checks the diet constraints against the recipes",
  "travel agent checks weather, flights and local moves",
  "comms agent sends the invitations (human approval gate)"
 ],
 "missing": [
  "identity-alias-links",
  "meal-nutrition-link",
  "process-instance-link",
  "workload-inventory-link",
  "media-library-link",
  "incident-timeline-link"
 ]
}
```

## UC-Q8 — Design the enclosure and board for this sensor (planned)

**Role:** maker · **Showcase:** 8 · **Hops:** 7

> Design the enclosure and board for this sensor, check it fits and is buildable, and order the parts.

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `craft-suite-api` | CadDrawing | the enclosure starts as a CAD drawing with its workflow steps | EXISTS · J068 |
| 2 | `blender-connector` | MediaItem | the massing and the render are media items of the media vocabulary | EXISTS · J021 |
| 3 | `medulla-shacl` | NodeShape | the design must satisfy the fit and buildability shapes (clearances, wall thickness, connector keep-outs) | EXISTS · engine grounding |
| 4 | `medulla-document` | Document | the design notes and the datasheets are governed documents | EXISTS · J071 |
| 5 | `emerald-exchange` | Account | the parts prices and availability are quoted from the market side of the catalogue | EXISTS · J004 |
| 6 | `medulla-finance-market` | Quote | the component quotes are quotes of the listing | EXISTS · J073 |
| 7 | `medulla-decision-rank` | RankedOption | the vendor and material options are ranked under price and lead time | EXISTS · engine grounding |

### Checks

- **SHACL** — fit and buildability shapes: clearance, wall thickness, connector keep-outs
- **statistical decision** — vendor ranking under price and lead-time uncertainty

### Actions (each with its approval step)

1. order the parts — *approval:* the maker approves the order; the budget owner sees the cost

### Agent graph

1. design agent iterates the CAD and the render
2. fit agent validates the shapes (refuses a violating design)
3. sourcing agent ranks vendors and stages the order (human approval gate)

### Missing joins this question exposes

- `pcb-fabrication` → proposed CONN-PCB-FABRICATION-R001 (CONN-pcb-fabrication-mcp): PCB fabrication records
- `firmware-toolchain` → proposed CONN-FIRMWARE-TOOLCHAIN-R001 (CONN-firmware-toolchain-mcp): firmware toolchain runs

```json
{
 "id": "UC-Q8",
 "title": "Design the enclosure and board for this sensor (planned)",
 "role": "maker",
 "showcase": 8,
 "question": "Design the enclosure and board for this sensor, check it fits and is buildable, and order the parts.",
 "hops": [
  {
   "node": "craft-suite-api",
   "class": "CadDrawing",
   "via": "the enclosure starts as a CAD drawing with its workflow steps",
   "join_state": "EXISTS",
   "join_ref": "J068",
   "join_evidence": "connector ontology packs subClassOf core:WorkflowStep (sdlc_lifecycle-v1); mapping exists on main"
  },
  {
   "node": "blender-connector",
   "class": "MediaItem",
   "via": "the massing and the render are media items of the media vocabulary",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "the design must satisfy the fit and buildability shapes (clearances, wall thickness, connector keep-outs)",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl",
   "join_evidence": "crates/medulla-shacl"
  },
  {
   "node": "medulla-document",
   "class": "Document",
   "via": "the design notes and the datasheets are governed documents",
   "join_state": "EXISTS",
   "join_ref": "J071",
   "join_evidence": "capability classes and connector superclasses both name core:Document on main"
  },
  {
   "node": "emerald-exchange",
   "class": "Account",
   "via": "the parts prices and availability are quoted from the market side of the catalogue",
   "join_state": "EXISTS",
   "join_ref": "J004",
   "join_evidence": "connector ontology packs subClassOf core:Account (finance-v1); mapping exists on main"
  },
  {
   "node": "medulla-finance-market",
   "class": "Quote",
   "via": "the component quotes are quotes of the listing",
   "join_state": "EXISTS",
   "join_ref": "J073",
   "join_evidence": "capability classes and connector superclasses both name core:FinancialInstrument on main"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "the vendor and material options are ranked under price and lead time",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank",
   "join_evidence": "crates/medulla-decision-rank"
  }
 ],
 "hop_count": 7,
 "checks": [
  {
   "layer": "SHACL",
   "what": "fit and buildability shapes: clearance, wall thickness, connector keep-outs"
  },
  {
   "layer": "statistical decision",
   "what": "vendor ranking under price and lead-time uncertainty"
  }
 ],
 "actions": [
  {
   "action": "order the parts",
   "approval": "the maker approves the order; the budget owner sees the cost"
  }
 ],
 "agents": [
  "design agent iterates the CAD and the render",
  "fit agent validates the shapes (refuses a violating design)",
  "sourcing agent ranks vendors and stages the order (human approval gate)"
 ],
 "missing": [
  "pcb-fabrication",
  "firmware-toolchain"
 ]
}
```

## UC-Q9 — Fifteen thousand acres: which parcels become what, in what order (flagship)

**Role:** city planner · **Showcase:** 9 · **Hops:** 34

> We hold about 15,000 acres around three large metro areas in one state. Which parcels should become what — homes, commercial, solar, farmland, conservation — in what order, and what will it cost, earn and risk over 30 years?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `earth-observation-mcp` | CoverageVolume | land cover and its change over time come from the coverage volumes | EXISTS · engine grounding |
| 2 | `agfields-mcp` | RadarScan | crop and field history come from the agricultural field feeds | EXISTS · engine grounding |
| 3 | `weather-observations-mcp` | Prediction | heat, rainfall and storm forecasts drive the risk model | EXISTS · engine grounding |
| 4 | `wildfire-firms-mcp` | WildfireEvent | the wildfire history of the holding sets the conservation and setback cases | EXISTS · J002 |
| 5 | `seismic-events-mcp` | EarthquakeEvent | the seismic history rules out buildable ground in places | EXISTS · engine grounding |
| 6 | `air-quality-mcp` | AirQualityObservation | the air quality of the metros bounds where homes and schools can go | EXISTS · engine grounding |
| 7 | `transit-mobility-mcp` | BikeshareStation | the transit reach of each parcel sets its walkability and density case | EXISTS · engine grounding |
| 8 | `flight-sources-mcp` | Fix | the airport noise contours come from the flight fixes | EXISTS · J002 |
| 9 | `public-cameras-mcp` | Camera | the current state of key sites is confirmed from the public cameras | EXISTS · engine grounding |
| 10 | `geo-news-mcp` | CodedEvent | local disputes, approvals and objections are coded events with places | EXISTS · engine grounding |
| 11 | `orbital-catalog-mcp` | SpaceObject | the imagery revisit cadence gates how fast change is confirmed | EXISTS · engine grounding |
| 12 | `medulla-geo` | Polygon | the parcel polygons, watersheds and flood overlays are the geometry base | EXISTS · engine grounding |
| 13 | `medulla-tsdb` | TimeBucket | flood frequency, heat and growth trends are time buckets as-of the plan years | EXISTS · engine grounding |
| 14 | `medulla-owl-reasoner` | ClassAssertion | OWL infers parcel to watershed to flood exposure to insurance and drainage cost | EXISTS · engine grounding |
| 15 | `medulla-shacl` | NodeShape | every parcel has title, zoning, flood class and utility access or the shape rejects it | EXISTS · engine grounding |
| 16 | `medulla-prover` | Claim | Lean proves the plan meets every zoning, setback, density and drainage constraint (checked through the lean-mcp transport) | EXISTS · engine grounding |
| 17 | `medulla-quantum` | QuantumProgram | the quantum optimiser proposes parcel-to-use assignments (proposal only) | EXISTS · engine grounding |
| 18 | `medulla-decision-rank` | RankedOption | statistical decisions rank the phases under flood, storm and price uncertainty | EXISTS · engine grounding |
| 19 | `medulla-decision-policy` | HardConstraint | the capital budget, the conservation floor and the drainage limits are hard constraints | EXISTS · engine grounding |
| 20 | `medulla-decision-outcomes` | Outcome | the 30-year outcomes and what re-ranks the phases are sealed per review | EXISTS · engine grounding |
| 21 | `craft-suite-api` | CadDrawing | the site plans and the massing are CAD drawings | EXISTS · J068 |
| 22 | `blender-connector` | MediaItem | the renders of the plan are media items | EXISTS · J021 |
| 23 | `firefly-iii-mcp` | Budget | the capital plan of the holding is the budget spine | EXISTS · J070 |
| 24 | `erpnext-agent` | DocumentLifecycle | the cost lines, materials and vendor documents carry their lifecycle | EXISTS · J021 |
| 25 | `emerald-exchange` | Account | the land and material prices are quoted from the market side | EXISTS · J004 |
| 26 | `salesforce-agent` | Opportunity | the buyers, builders and tenants are the CRM opportunities | MISSING · gap:customer-commitment-link |
| 27 | `twenty-mcp` | Company | the same counterparties are tracked in the second CRM | MISSING · gap:customer-commitment-link |
| 28 | `paperless-ngx-mcp` | PaperlessDocumentReference | the deeds, surveys and easements are archived references | EXISTS · J021 |
| 29 | `stirlingpdf-agent` | PdfPipeline | the recorded deeds and plats are normalized through the PDF pipeline | EXISTS · J005 |
| 30 | `nextcloud-agent` | File | the plan files and versions are shared from the file hub | MISSING · gap:customer-commitment-link |
| 31 | `plane-agent` | Issue | the due-diligence tasks per parcel are plane Issues | EXISTS · J003 |
| 32 | `listmonk-api` | Campaign | the buyer outreach runs as campaigns | MISSING · gap:incident-timeline-link |
| 33 | `postiz-agent` | Message | the public progress posts are messages of the outreach | EXISTS · J034 |
| 34 | `medulla-mining` | FrequentItemset | the growth and permitting patterns are mined from the change history to propose the next phases | EXISTS · engine grounding |

### Checks

- **OWL** — parcel to watershed to flood exposure to insurance and drainage cost is inferred
- **SHACL** — every parcel has title, zoning, flood class and utility access
- **Lean** — the plan meets every zoning, setback, density and drainage constraint (prover claim through the lean-mcp transport)
- **statistical decision** — the phases are ranked under flood, storm and price uncertainty; the quantum optimiser proposes parcel-to-use assignments and the exact solver confirms

### Actions (each with its approval step)

1. write the phased plan — *approval:* the landowner board approves the plan; the planner of record signs each phase
2. open due-diligence tasks per parcel — *approval:* the due-diligence lead accepts the task set
3. draft the permit packets — *approval:* the permitting counsel reviews before filing
4. schedule buyer outreach — *approval:* the sales lead approves the contact list
5. keep the plan live: new floods, crime trends, permits and prices re-rank the phases automatically — *approval:* re-ranking is automatic; any phase change over the constraint budget needs board approval

### Agent graph

1. land agent assembles the parcel evidence base (public feeds plus the proposed public-data connectors below)
2. risk agent computes flood, storm, heat and growth exposure
3. optimiser agent proposes the parcel-to-use assignment (proposal only; exact solver confirms)
4. plan agent writes the phased plan and the permit packets (human approval gates)
5. outreach agent schedules buyers and builders (human approval gate)
6. watch agent re-ranks the phases when new evidence lands

### Missing joins this question exposes

- `parcel-records` → proposed CONN-PARCEL-RECORDS-R001 (CONN-parcel-records-mcp): parcel and appraisal records
- `zoning-land-use` → proposed CONN-ZONING-LAND-USE-R001 (CONN-zoning-land-use-mcp): zoning and land-use maps
- `flood-hazard` → proposed CONN-FLOOD-HAZARD-R001 (CONN-flood-hazard-mcp): flood hazard and gauges
- `storm-tracks` → proposed CONN-STORM-TRACKS-R001 (CONN-storm-tracks-mcp): storm tracks
- `crime-incidents` → proposed CONN-CRIME-INCIDENTS-R001 (CONN-crime-incidents-mcp): crime incidents
- `census-community` → proposed CONN-CENSUS-COMMUNITY-R001 (CONN-census-community-mcp): census and community survey
- `soils` → proposed CONN-SOILS-R001 (CONN-soils-mcp): soils
- `elevation-lidar` → proposed CONN-ELEVATION-LIDAR-R001 (CONN-elevation-lidar-mcp): elevation and lidar
- `wetlands` → proposed CONN-WETLANDS-R001 (CONN-wetlands-mcp): wetlands
- `protected-species` → proposed CONN-PROTECTED-SPECIES-R001 (CONN-protected-species-mcp): protected species ranges
- `environmental-sites` → proposed CONN-ENVIRONMENTAL-SITES-R001 (CONN-environmental-sites-mcp): environmental sites
- `oil-gas-wells` → proposed CONN-OIL-GAS-WELLS-R001 (CONN-oil-gas-wells-mcp): wells and pipelines
- `power-grid` → proposed CONN-POWER-GRID-R001 (CONN-power-grid-mcp): power grid and interconnection
- `groundwater` → proposed CONN-GROUNDWATER-R001 (CONN-groundwater-mcp): groundwater and water districts
- `broadband` → proposed CONN-BROADBAND-R001 (CONN-broadband-mcp): broadband availability
- `traffic-planning` → proposed CONN-TRAFFIC-PLANNING-R001 (CONN-traffic-planning-mcp): traffic counts and planned roads
- `school-districts` → proposed CONN-SCHOOL-DISTRICTS-R001 (CONN-school-districts-mcp): school districts
- `permits-comparables` → proposed CONN-PERMITS-COMPARABLES-R001 (CONN-permits-comparables-mcp): permits and sales comparables
- `living-city-render` → proposed ARBORA-LIVING-CITY-R001 (ARBORA-arbora): living-city venue

```json
{
 "id": "UC-Q9",
 "title": "Fifteen thousand acres: which parcels become what, in what order (flagship)",
 "role": "city planner",
 "showcase": 9,
 "question": "We hold about 15,000 acres around three large metro areas in one state. Which parcels should become what \u2014 homes, commercial, solar, farmland, conservation \u2014 in what order, and what will it cost, earn and risk over 30 years?",
 "hops": [
  {
   "node": "earth-observation-mcp",
   "class": "CoverageVolume",
   "via": "land cover and its change over time come from the coverage volumes",
   "join_state": "EXISTS",
   "join_ref": "earth-observation streams map to CoverageVolume on main",
   "join_evidence": "earth-observation streams map to CoverageVolume on main"
  },
  {
   "node": "agfields-mcp",
   "class": "RadarScan",
   "via": "crop and field history come from the agricultural field feeds",
   "join_state": "EXISTS",
   "join_ref": "the agfields streams declare their record types on main",
   "join_evidence": "the agfields streams declare their record types on main"
  },
  {
   "node": "weather-observations-mcp",
   "class": "Prediction",
   "via": "heat, rainfall and storm forecasts drive the risk model",
   "join_state": "EXISTS",
   "join_ref": "the Prediction streams map on main",
   "join_evidence": "the Prediction streams map on main"
  },
  {
   "node": "wildfire-firms-mcp",
   "class": "WildfireEvent",
   "via": "the wildfire history of the holding sets the conservation and setback cases",
   "join_state": "EXISTS",
   "join_ref": "J002",
   "join_evidence": "source_meta ontology_class hints on main resolve to Fix (core module geospatial-v1); scion_sdk/geospatial/mappings.py GEOSPATIAL_CLASS_IRIS"
  },
  {
   "node": "seismic-events-mcp",
   "class": "EarthquakeEvent",
   "via": "the seismic history rules out buildable ground in places",
   "join_state": "EXISTS",
   "join_ref": "the EarthquakeEvent streams map on main",
   "join_evidence": "the EarthquakeEvent streams map on main"
  },
  {
   "node": "air-quality-mcp",
   "class": "AirQualityObservation",
   "via": "the air quality of the metros bounds where homes and schools can go",
   "join_state": "EXISTS",
   "join_ref": "the environment-vocabulary streams map on main",
   "join_evidence": "the environment-vocabulary streams map on main"
  },
  {
   "node": "transit-mobility-mcp",
   "class": "BikeshareStation",
   "via": "the transit reach of each parcel sets its walkability and density case",
   "join_state": "EXISTS",
   "join_ref": "the transit streams resolve their hints on main",
   "join_evidence": "the transit streams resolve their hints on main"
  },
  {
   "node": "flight-sources-mcp",
   "class": "Fix",
   "via": "the airport noise contours come from the flight fixes",
   "join_state": "EXISTS",
   "join_ref": "J002",
   "join_evidence": "source_meta ontology_class hints on main resolve to Fix (core module geospatial-v1); scion_sdk/geospatial/mappings.py GEOSPATIAL_CLASS_IRIS"
  },
  {
   "node": "public-cameras-mcp",
   "class": "Camera",
   "via": "the current state of key sites is confirmed from the public cameras",
   "join_state": "EXISTS",
   "join_ref": "the Camera streams map on main",
   "join_evidence": "the Camera streams map on main"
  },
  {
   "node": "geo-news-mcp",
   "class": "CodedEvent",
   "via": "local disputes, approvals and objections are coded events with places",
   "join_state": "EXISTS",
   "join_ref": "the geo-news streams declare their record types on main",
   "join_evidence": "the geo-news streams declare their record types on main"
  },
  {
   "node": "orbital-catalog-mcp",
   "class": "SpaceObject",
   "via": "the imagery revisit cadence gates how fast change is confirmed",
   "join_state": "EXISTS",
   "join_ref": "the SpaceObject streams map on main",
   "join_evidence": "the SpaceObject streams map on main"
  },
  {
   "node": "medulla-geo",
   "class": "Polygon",
   "via": "the parcel polygons, watersheds and flood overlays are the geometry base",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-geo: within, intersects, nearest over ingested geometries",
   "join_evidence": "crates/medulla-geo: within, intersects, nearest over ingested geometries"
  },
  {
   "node": "medulla-tsdb",
   "class": "TimeBucket",
   "via": "flood frequency, heat and growth trends are time buckets as-of the plan years",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tsdb: time_bucket and ASOF joins",
   "join_evidence": "crates/medulla-tsdb: time_bucket and ASOF joins"
  },
  {
   "node": "medulla-owl-reasoner",
   "class": "ClassAssertion",
   "via": "OWL infers parcel to watershed to flood exposure to insurance and drainage cost",
   "join_state": "EXISTS",
   "join_ref": "the showcase check contract; the core vocabulary classifies the layers on main",
   "join_evidence": "the showcase check contract; the core vocabulary classifies the layers on main"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every parcel has title, zoning, flood class and utility access or the shape rejects it",
   "join_state": "EXISTS",
   "join_ref": "the showcase check contract; crates/medulla-shacl",
   "join_evidence": "the showcase check contract; crates/medulla-shacl"
  },
  {
   "node": "medulla-prover",
   "class": "Claim",
   "via": "Lean proves the plan meets every zoning, setback, density and drainage constraint (checked through the lean-mcp transport)",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-prover (specs/lean-justification-engine MEDULLA-LEAN-JUSTIFICATION-R001)",
   "join_evidence": "crates/medulla-prover (specs/lean-justification-engine MEDULLA-LEAN-JUSTIFICATION-R001)"
  },
  {
   "node": "medulla-quantum",
   "class": "QuantumProgram",
   "via": "the quantum optimiser proposes parcel-to-use assignments (proposal only)",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-quantum-*: the deterministic planner runs the workload; the exact solver confirms",
   "join_evidence": "crates/medulla-quantum-*: the deterministic planner runs the workload; the exact solver confirms"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "statistical decisions rank the phases under flood, storm and price uncertainty",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank: Method::Decide",
   "join_evidence": "crates/medulla-decision-rank: Method::Decide"
  },
  {
   "node": "medulla-decision-policy",
   "class": "HardConstraint",
   "via": "the capital budget, the conservation floor and the drainage limits are hard constraints",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-policy",
   "join_evidence": "crates/medulla-decision-policy"
  },
  {
   "node": "medulla-decision-outcomes",
   "class": "Outcome",
   "via": "the 30-year outcomes and what re-ranks the phases are sealed per review",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-outcome-types",
   "join_evidence": "crates/medulla-decision-outcome-types"
  },
  {
   "node": "craft-suite-api",
   "class": "CadDrawing",
   "via": "the site plans and the massing are CAD drawings",
   "join_state": "EXISTS",
   "join_ref": "J068",
   "join_evidence": "connector ontology packs subClassOf core:WorkflowStep (sdlc_lifecycle-v1); mapping exists on main"
  },
  {
   "node": "blender-connector",
   "class": "MediaItem",
   "via": "the renders of the plan are media items",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "firefly-iii-mcp",
   "class": "Budget",
   "via": "the capital plan of the holding is the budget spine",
   "join_state": "EXISTS",
   "join_ref": "J070",
   "join_evidence": "capability classes and connector superclasses both name core:Budget on main"
  },
  {
   "node": "erpnext-agent",
   "class": "DocumentLifecycle",
   "via": "the cost lines, materials and vendor documents carry their lifecycle",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "emerald-exchange",
   "class": "Account",
   "via": "the land and material prices are quoted from the market side",
   "join_state": "EXISTS",
   "join_ref": "J004",
   "join_evidence": "connector ontology packs subClassOf core:Account (finance-v1); mapping exists on main"
  },
  {
   "node": "salesforce-agent",
   "class": "Opportunity",
   "via": "the buyers, builders and tenants are the CRM opportunities",
   "join_state": "MISSING",
   "join_ref": "gap:customer-commitment-link",
   "join_evidence": "A contract, SLA or opportunity links the services and changes that can breach it under one contract key."
  },
  {
   "node": "twenty-mcp",
   "class": "Company",
   "via": "the same counterparties are tracked in the second CRM",
   "join_state": "MISSING",
   "join_ref": "gap:customer-commitment-link",
   "join_evidence": "A contract, SLA or opportunity links the services and changes that can breach it under one contract key."
  },
  {
   "node": "paperless-ngx-mcp",
   "class": "PaperlessDocumentReference",
   "via": "the deeds, surveys and easements are archived references",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "stirlingpdf-agent",
   "class": "PdfPipeline",
   "via": "the recorded deeds and plats are normalized through the PDF pipeline",
   "join_state": "EXISTS",
   "join_ref": "J005",
   "join_evidence": "connector ontology packs subClassOf core:Action (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "nextcloud-agent",
   "class": "File",
   "via": "the plan files and versions are shared from the file hub",
   "join_state": "MISSING",
   "join_ref": "gap:customer-commitment-link",
   "join_evidence": "A contract, SLA or opportunity links the services and changes that can breach it under one contract key."
  },
  {
   "node": "plane-agent",
   "class": "Issue",
   "via": "the due-diligence tasks per parcel are plane Issues",
   "join_state": "EXISTS",
   "join_ref": "J003",
   "join_evidence": "source_meta ontology_class hints on main declare Issue"
  },
  {
   "node": "listmonk-api",
   "class": "Campaign",
   "via": "the buyer outreach runs as campaigns",
   "join_state": "MISSING",
   "join_ref": "gap:incident-timeline-link",
   "join_evidence": "An incident or change record links the notification channels and the outreach surfaces that carry its timeline under one contract key."
  },
  {
   "node": "postiz-agent",
   "class": "Message",
   "via": "the public progress posts are messages of the outreach",
   "join_state": "EXISTS",
   "join_ref": "J034",
   "join_evidence": "connector ontology packs subClassOf core:Message (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "medulla-mining",
   "class": "FrequentItemset",
   "via": "the growth and permitting patterns are mined from the change history to propose the next phases",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-mining: itemsets and rules over the committed history",
   "join_evidence": "crates/medulla-mining: itemsets and rules over the committed history"
  }
 ],
 "hop_count": 34,
 "checks": [
  {
   "layer": "OWL",
   "what": "parcel to watershed to flood exposure to insurance and drainage cost is inferred"
  },
  {
   "layer": "SHACL",
   "what": "every parcel has title, zoning, flood class and utility access"
  },
  {
   "layer": "Lean",
   "what": "the plan meets every zoning, setback, density and drainage constraint (prover claim through the lean-mcp transport)"
  },
  {
   "layer": "statistical decision",
   "what": "the phases are ranked under flood, storm and price uncertainty; the quantum optimiser proposes parcel-to-use assignments and the exact solver confirms"
  }
 ],
 "actions": [
  {
   "action": "write the phased plan",
   "approval": "the landowner board approves the plan; the planner of record signs each phase"
  },
  {
   "action": "open due-diligence tasks per parcel",
   "approval": "the due-diligence lead accepts the task set"
  },
  {
   "action": "draft the permit packets",
   "approval": "the permitting counsel reviews before filing"
  },
  {
   "action": "schedule buyer outreach",
   "approval": "the sales lead approves the contact list"
  },
  {
   "action": "keep the plan live: new floods, crime trends, permits and prices re-rank the phases automatically",
   "approval": "re-ranking is automatic; any phase change over the constraint budget needs board approval"
  }
 ],
 "agents": [
  "land agent assembles the parcel evidence base (public feeds plus the proposed public-data connectors below)",
  "risk agent computes flood, storm, heat and growth exposure",
  "optimiser agent proposes the parcel-to-use assignment (proposal only; exact solver confirms)",
  "plan agent writes the phased plan and the permit packets (human approval gates)",
  "outreach agent schedules buyers and builders (human approval gate)",
  "watch agent re-ranks the phases when new evidence lands"
 ],
 "missing": [
  "parcel-records",
  "zoning-land-use",
  "flood-hazard",
  "storm-tracks",
  "crime-incidents",
  "census-community",
  "soils",
  "elevation-lidar",
  "wetlands",
  "protected-species",
  "environmental-sites",
  "oil-gas-wells",
  "power-grid",
  "groundwater",
  "broadband",
  "traffic-planning",
  "school-districts",
  "permits-comparables",
  "living-city-render"
 ]
}
```

## UC-Q10 — The data platform is degraded: where is the data and what do we do

**Role:** data engineer · **Hops:** 18

> The analytics platform is degraded overnight. Which pipelines and dashboards are affected, where does the data live, and what do we repair first?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `grafana-mcp` | Panel | the degraded dashboards are Panels over their data sources | MISSING · gap:service-slo-link |
| 2 | `uptime-kuma-agent` | UptimeMonitor | the availability monitors show which endpoints failed since when | EXISTS · J052 |
| 3 | `sql-mcp` | DatabaseSchema | the warehouse schemas behind the dashboards are DatabaseSchemas | MISSING · gap:code-data-link |
| 4 | `kafka-mcp` | Topic | the streaming topics and their consumer groups are the moving parts | EXISTS · J052 |
| 5 | `trino-mcp` | SparqlEndpoint | the federation engine queries across the sources | EXISTS · J060 |
| 6 | `spark-mcp` | Dataset | the batch jobs that feed the warehouse are the datasets of the cluster | MISSING · gap:workload-inventory-link |
| 7 | `lakekeeper-mcp` | DataCatalog | the lake catalog holds the table metadata and its assets | EXISTS · J018 |
| 8 | `objectstore-mcp` | Collection | the raw buckets are the object-store collections | MISSING · gap:workload-inventory-link |
| 9 | `documentdb-mcp` | DatabaseServer | the document store serves its databases from the same servers | EXISTS · J052 |
| 10 | `data-science-mcp` | Dataset | the feature pipelines downstream of the degraded tables are its datasets | MISSING · gap:code-data-link |
| 11 | `ansible-tower-mcp` | Job | the repair jobs run as job templates of the automation tower | MISSING · gap:workload-inventory-link |
| 12 | `tunnel-manager` | Tunnel | the private routes to the sources are the tunnels | MISSING · gap:network-edge-link |
| 13 | `portainer-agent` | EndpointGroup | the platform endpoints hosting the services are the EndpointGroups | MISSING · gap:workload-inventory-link |
| 14 | `medulla-federation` | FederationPlan | one plan federates the repair query over all sources | EXISTS · engine grounding |
| 15 | `medulla-virtual-graph` | VirtualMapping | the virtual mappings name each source's authority so the repair query reads in place | EXISTS · engine grounding |
| 16 | `medulla-tsdb` | TimeBucket | the degradation window is a time bucket joined as-of the monitor history | EXISTS · engine grounding |
| 17 | `medulla-shacl` | NodeShape | every pipeline keeps its freshness contract or the shape flags the breach | EXISTS · engine grounding |
| 18 | `medulla-decision-rank` | RankedOption | the repair options are ranked by blast radius and effort | EXISTS · engine grounding |

### Checks

- **SHACL** — every pipeline keeps its freshness contract; a breach is flagged
- **statistical decision** — repair order ranked by blast radius and effort

### Actions (each with its approval step)

1. repair the pipelines in the ranked order — *approval:* the data platform owner approves the repair window
2. re-run the failed jobs through the tower — *approval:* the job owner approves each re-run

### Agent graph

1. monitor agent collects the degradation window
2. lineage agent walks the catalog and federation mappings
3. repair agent stages the fixes (human approval gate)

### Missing joins this question exposes

- `service-slo-link` → proposed SCION-SERVICE-SLO-R001 (SCION-scion-sdk): service-to-SLO link
- `code-data-link` → proposed SCION-CODE-DATA-R001 (SCION-scion-sdk): code-to-data link
- `workload-inventory-link` → proposed SCION-WORKLOAD-INVENTORY-R001 (SCION-scion-sdk): workload inventory link
- `network-edge-link` → proposed SCION-NETWORK-EDGE-R001 (SCION-scion-sdk): network edge link

```json
{
 "id": "UC-Q10",
 "title": "The data platform is degraded: where is the data and what do we do",
 "role": "data engineer",
 "showcase": null,
 "question": "The analytics platform is degraded overnight. Which pipelines and dashboards are affected, where does the data live, and what do we repair first?",
 "hops": [
  {
   "node": "grafana-mcp",
   "class": "Panel",
   "via": "the degraded dashboards are Panels over their data sources",
   "join_state": "MISSING",
   "join_ref": "gap:service-slo-link",
   "join_evidence": "A service declares its monitors, SLO targets and dashboards under one contract key, so an impact question walks service to monitor to dashboard."
  },
  {
   "node": "uptime-kuma-agent",
   "class": "UptimeMonitor",
   "via": "the availability monitors show which endpoints failed since when",
   "join_state": "EXISTS",
   "join_ref": "J052",
   "join_evidence": "connector ontology packs subClassOf core:Server (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "sql-mcp",
   "class": "DatabaseSchema",
   "via": "the warehouse schemas behind the dashboards are DatabaseSchemas",
   "join_state": "MISSING",
   "join_ref": "gap:code-data-link",
   "join_evidence": "An indexed code entity links the database tables, topics and document collections it reads and writes under one contract key, extending the repository bridge to data."
  },
  {
   "node": "kafka-mcp",
   "class": "Topic",
   "via": "the streaming topics and their consumer groups are the moving parts",
   "join_state": "EXISTS",
   "join_ref": "J052",
   "join_evidence": "connector ontology packs subClassOf core:Server (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "trino-mcp",
   "class": "SparqlEndpoint",
   "via": "the federation engine queries across the sources",
   "join_state": "EXISTS",
   "join_ref": "J060",
   "join_evidence": "connector ontology packs subClassOf core:Table (dataplatform-v1); mapping exists on main"
  },
  {
   "node": "spark-mcp",
   "class": "Dataset",
   "via": "the batch jobs that feed the warehouse are the datasets of the cluster",
   "join_state": "MISSING",
   "join_ref": "gap:workload-inventory-link",
   "join_evidence": "Two workload inventories (orchestration cluster, container platform, home devices, systems packages) declare the same running thing under one contract key."
  },
  {
   "node": "lakekeeper-mcp",
   "class": "DataCatalog",
   "via": "the lake catalog holds the table metadata and its assets",
   "join_state": "EXISTS",
   "join_ref": "J018",
   "join_evidence": "connector ontology packs subClassOf core:DataCatalog (dataplatform-v1); mapping exists on main"
  },
  {
   "node": "objectstore-mcp",
   "class": "Collection",
   "via": "the raw buckets are the object-store collections",
   "join_state": "MISSING",
   "join_ref": "gap:workload-inventory-link",
   "join_evidence": "Two workload inventories (orchestration cluster, container platform, home devices, systems packages) declare the same running thing under one contract key."
  },
  {
   "node": "documentdb-mcp",
   "class": "DatabaseServer",
   "via": "the document store serves its databases from the same servers",
   "join_state": "EXISTS",
   "join_ref": "J052",
   "join_evidence": "connector ontology packs subClassOf core:Server (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "data-science-mcp",
   "class": "Dataset",
   "via": "the feature pipelines downstream of the degraded tables are its datasets",
   "join_state": "MISSING",
   "join_ref": "gap:code-data-link",
   "join_evidence": "An indexed code entity links the database tables, topics and document collections it reads and writes under one contract key, extending the repository bridge to data."
  },
  {
   "node": "ansible-tower-mcp",
   "class": "Job",
   "via": "the repair jobs run as job templates of the automation tower",
   "join_state": "MISSING",
   "join_ref": "gap:workload-inventory-link",
   "join_evidence": "Two workload inventories (orchestration cluster, container platform, home devices, systems packages) declare the same running thing under one contract key."
  },
  {
   "node": "tunnel-manager",
   "class": "Tunnel",
   "via": "the private routes to the sources are the tunnels",
   "join_state": "MISSING",
   "join_ref": "gap:network-edge-link",
   "join_evidence": "DNS zones and records, reverse-proxy routes, tunnels and edge operations declare the services and hostnames they expose under one contract key."
  },
  {
   "node": "portainer-agent",
   "class": "EndpointGroup",
   "via": "the platform endpoints hosting the services are the EndpointGroups",
   "join_state": "MISSING",
   "join_ref": "gap:workload-inventory-link",
   "join_evidence": "Two workload inventories (orchestration cluster, container platform, home devices, systems packages) declare the same running thing under one contract key."
  },
  {
   "node": "medulla-federation",
   "class": "FederationPlan",
   "via": "one plan federates the repair query over all sources",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-federation",
   "join_evidence": "crates/medulla-federation"
  },
  {
   "node": "medulla-virtual-graph",
   "class": "VirtualMapping",
   "via": "the virtual mappings name each source's authority so the repair query reads in place",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-virtual-graph",
   "join_evidence": "crates/medulla-virtual-graph"
  },
  {
   "node": "medulla-tsdb",
   "class": "TimeBucket",
   "via": "the degradation window is a time bucket joined as-of the monitor history",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tsdb",
   "join_evidence": "crates/medulla-tsdb"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every pipeline keeps its freshness contract or the shape flags the breach",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl",
   "join_evidence": "crates/medulla-shacl"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "the repair options are ranked by blast radius and effort",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank",
   "join_evidence": "crates/medulla-decision-rank"
  }
 ],
 "hop_count": 18,
 "checks": [
  {
   "layer": "SHACL",
   "what": "every pipeline keeps its freshness contract; a breach is flagged"
  },
  {
   "layer": "statistical decision",
   "what": "repair order ranked by blast radius and effort"
  }
 ],
 "actions": [
  {
   "action": "repair the pipelines in the ranked order",
   "approval": "the data platform owner approves the repair window"
  },
  {
   "action": "re-run the failed jobs through the tower",
   "approval": "the job owner approves each re-run"
  }
 ],
 "agents": [
  "monitor agent collects the degradation window",
  "lineage agent walks the catalog and federation mappings",
  "repair agent stages the fixes (human approval gate)"
 ],
 "missing": [
  "service-slo-link",
  "code-data-link",
  "workload-inventory-link",
  "network-edge-link"
 ]
}
```

## UC-Q11 — A cable repair and a port congestion land the same week

**Role:** logistics analyst · **Hops:** 15

> A submarine cable repair and a port congestion event land the same week. What vessels, routes and shore infrastructure are affected, and what do we tell the operators?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `maritime-ais-mcp` | Vessel | the vessels in the water are Vessels with their consecutive Fixes | INFERRABLE · J079 |
| 2 | `medulla-geo` | Geometry | the vessel positions and the cable and shore geometries are one spatial index | EXISTS · engine grounding |
| 3 | `static-infra-content` | SubmarineCable | the cable corridor and the shore datacenters are static infrastructure records | EXISTS · engine grounding |
| 4 | `flight-sources-mcp` | Fix | the air side: the same fixes carry the airport and corridor context | EXISTS · J002 |
| 5 | `transit-mobility-mcp` | BikeshareStation | the landside moves are the transit routes and stations | EXISTS · engine grounding |
| 6 | `weather-observations-mcp` | Prediction | the weather window for the repair and the port calls is the forecast | EXISTS · engine grounding |
| 7 | `public-cameras-mcp` | Camera | the port cameras confirm the congestion on the ground | EXISTS · engine grounding |
| 8 | `geo-news-mcp` | CodedEvent | the port disputes and repair announcements are coded events with places | EXISTS · engine grounding |
| 9 | `medulla-tsdb` | TimeBucket | the queue times and the vessel dwell are time buckets as-of the week | EXISTS · engine grounding |
| 10 | `medulla-federation` | FederationPlan | one plan federates the water, land and air sources | EXISTS · engine grounding |
| 11 | `medulla-virtual-graph` | SourceAuthority | each feed's authority is named so the operators see who stated what | EXISTS · engine grounding |
| 12 | `medulla-owl-reasoner` | ClassAssertion | the vessel, fix and infrastructure classes classify onto the geospatial vocabulary | EXISTS · engine grounding |
| 13 | `medulla-shacl` | NodeShape | every affected vessel keeps an identity, a position history and a notification target | EXISTS · engine grounding |
| 14 | `medulla-decision-rank` | RankedOption | the rerouting and the message options are ranked under weather and queue uncertainty | EXISTS · engine grounding |
| 15 | `mattermost-mcp` | Channel | the operator messages go to the coordination channels | MISSING · gap:incident-timeline-link |

### Checks

- **OWL** — the geospatial vocabulary classifies vessels, fixes and shore infrastructure into one queried graph
- **SHACL** — every affected vessel keeps identity, position history and a notification target
- **statistical decision** — rerouting options ranked under weather and queue uncertainty

### Actions (each with its approval step)

1. tell the operators what moves and when — *approval:* the port authority contact approves the message
2. reroute the affected legs — *approval:* the logistics lead approves the reroute within the weather window

### Agent graph

1. maritime agent tracks the vessels and the repair window
2. corridor agent computes the shore and landside effects
3. comms agent drafts the operator messages (human approval gate)

### Missing joins this question exposes

- `incident-timeline-link` → proposed SCION-INCIDENT-TIMELINE-R001 (SCION-scion-sdk): incident-to-timeline link

```json
{
 "id": "UC-Q11",
 "title": "A cable repair and a port congestion land the same week",
 "role": "logistics analyst",
 "showcase": null,
 "question": "A submarine cable repair and a port congestion event land the same week. What vessels, routes and shore infrastructure are affected, and what do we tell the operators?",
 "hops": [
  {
   "node": "maritime-ais-mcp",
   "class": "Vessel",
   "via": "the vessels in the water are Vessels with their consecutive Fixes",
   "join_state": "INFERRABLE",
   "join_ref": "J079",
   "join_evidence": "geospatial mapping contract rule 1 (positions are fixes): consecutive fixes join into :Track through :hasFix/:fixSequence engine-side; the connector holds no track code (maritime-ais-mcp connector_sources.py; medulla specs/geospatial-* MEDULLA-GEOSPATIAL-R001)"
  },
  {
   "node": "medulla-geo",
   "class": "Geometry",
   "via": "the vessel positions and the cable and shore geometries are one spatial index",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-geo: within, intersects, nearest",
   "join_evidence": "crates/medulla-geo: within, intersects, nearest"
  },
  {
   "node": "static-infra-content",
   "class": "SubmarineCable",
   "via": "the cable corridor and the shore datacenters are static infrastructure records",
   "join_state": "EXISTS",
   "join_ref": "the static-infra streams map to Dam, Datacenter and SubmarineCable on main",
   "join_evidence": "the static-infra streams map to Dam, Datacenter and SubmarineCable on main"
  },
  {
   "node": "flight-sources-mcp",
   "class": "Fix",
   "via": "the air side: the same fixes carry the airport and corridor context",
   "join_state": "EXISTS",
   "join_ref": "J002",
   "join_evidence": "source_meta ontology_class hints on main resolve to Fix (core module geospatial-v1); scion_sdk/geospatial/mappings.py GEOSPATIAL_CLASS_IRIS"
  },
  {
   "node": "transit-mobility-mcp",
   "class": "BikeshareStation",
   "via": "the landside moves are the transit routes and stations",
   "join_state": "EXISTS",
   "join_ref": "the transit streams resolve their hints on main",
   "join_evidence": "the transit streams resolve their hints on main"
  },
  {
   "node": "weather-observations-mcp",
   "class": "Prediction",
   "via": "the weather window for the repair and the port calls is the forecast",
   "join_state": "EXISTS",
   "join_ref": "the Prediction streams map on main",
   "join_evidence": "the Prediction streams map on main"
  },
  {
   "node": "public-cameras-mcp",
   "class": "Camera",
   "via": "the port cameras confirm the congestion on the ground",
   "join_state": "EXISTS",
   "join_ref": "the Camera streams map on main",
   "join_evidence": "the Camera streams map on main"
  },
  {
   "node": "geo-news-mcp",
   "class": "CodedEvent",
   "via": "the port disputes and repair announcements are coded events with places",
   "join_state": "EXISTS",
   "join_ref": "the geo-news streams declare their record types on main",
   "join_evidence": "the geo-news streams declare their record types on main"
  },
  {
   "node": "medulla-tsdb",
   "class": "TimeBucket",
   "via": "the queue times and the vessel dwell are time buckets as-of the week",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tsdb",
   "join_evidence": "crates/medulla-tsdb"
  },
  {
   "node": "medulla-federation",
   "class": "FederationPlan",
   "via": "one plan federates the water, land and air sources",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-federation",
   "join_evidence": "crates/medulla-federation"
  },
  {
   "node": "medulla-virtual-graph",
   "class": "SourceAuthority",
   "via": "each feed's authority is named so the operators see who stated what",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-virtual-graph (specs/source-authority)",
   "join_evidence": "crates/medulla-virtual-graph (specs/source-authority)"
  },
  {
   "node": "medulla-owl-reasoner",
   "class": "ClassAssertion",
   "via": "the vessel, fix and infrastructure classes classify onto the geospatial vocabulary",
   "join_state": "EXISTS",
   "join_ref": "the core mappings on main (geospatial-v1)",
   "join_evidence": "the core mappings on main (geospatial-v1)"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every affected vessel keeps an identity, a position history and a notification target",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl",
   "join_evidence": "crates/medulla-shacl"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "the rerouting and the message options are ranked under weather and queue uncertainty",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank",
   "join_evidence": "crates/medulla-decision-rank"
  },
  {
   "node": "mattermost-mcp",
   "class": "Channel",
   "via": "the operator messages go to the coordination channels",
   "join_state": "MISSING",
   "join_ref": "gap:incident-timeline-link",
   "join_evidence": "An incident or change record links the notification channels and the outreach surfaces that carry its timeline under one contract key."
  }
 ],
 "hop_count": 15,
 "checks": [
  {
   "layer": "OWL",
   "what": "the geospatial vocabulary classifies vessels, fixes and shore infrastructure into one queried graph"
  },
  {
   "layer": "SHACL",
   "what": "every affected vessel keeps identity, position history and a notification target"
  },
  {
   "layer": "statistical decision",
   "what": "rerouting options ranked under weather and queue uncertainty"
  }
 ],
 "actions": [
  {
   "action": "tell the operators what moves and when",
   "approval": "the port authority contact approves the message"
  },
  {
   "action": "reroute the affected legs",
   "approval": "the logistics lead approves the reroute within the weather window"
  }
 ],
 "agents": [
  "maritime agent tracks the vessels and the repair window",
  "corridor agent computes the shore and landside effects",
  "comms agent drafts the operator messages (human approval gate)"
 ],
 "missing": [
  "incident-timeline-link"
 ]
}
```

## UC-Q12 — Launch week: what goes up, what comes down, who studies it

**Role:** space analyst · **Hops:** 12

> Launch week is here. Which objects go up and into which orbits, when can the ground confirm it, and which research follows?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `launches-mcp` | SpaceLaunchEvent | the launches are launch events with their pads and windows | EXISTS · engine grounding |
| 2 | `orbital-catalog-mcp` | SpaceObject | the objects and their orbits are the catalog entries to watch after separation | EXISTS · engine grounding |
| 3 | `earth-observation-mcp` | CoverageVolume | the ground confirmation comes from the coverage volumes over the fall zones | EXISTS · engine grounding |
| 4 | `flight-sources-mcp` | Fix | the airspace closures around the pads and fall zones are fixes over the corridors | EXISTS · J002 |
| 5 | `scholarx` | Paper | the research following the campaign is the paper set on the same objects | EXISTS · J021 |
| 6 | `medulla-geo` | Geometry | the fall zones and the corridor geometries are the spatial base | EXISTS · engine grounding |
| 7 | `medulla-tsdb` | TimeBucket | the revisit cadence and the launch history are time buckets | EXISTS · engine grounding |
| 8 | `medulla-owl-reasoner` | ClassAssertion | the launch, object and coverage classes classify onto one vocabulary | EXISTS · engine grounding |
| 9 | `medulla-mining` | FrequentItemset | the launch cadence and anomaly patterns are mined from the history | EXISTS · engine grounding |
| 10 | `medulla-federation` | FederationPlan | one plan federates the catalogs, the imagery and the literature | EXISTS · engine grounding |
| 11 | `medulla-document` | Document | the mission briefs and the papers are governed documents | EXISTS · J071 |
| 12 | `medulla-decision-rank` | RankedOption | the observation priorities are ranked under revisit and weather windows | EXISTS · engine grounding |

### Checks

- **OWL** — launch events, space objects and coverage volumes classify onto one queried vocabulary
- **statistical decision** — observation priorities ranked under revisit and weather uncertainty

### Actions (each with its approval step)

1. set the observation priorities for the week — *approval:* the science lead approves the priority list

### Agent graph

1. campaign agent tracks the launches and the separation windows
2. catalog agent follows the objects after separation
3. planner agent ranks the observation priorities (human approval gate)

### Missing joins this question exposes

- none — every join on this chain is EXISTS or INFERRABLE on main.

```json
{
 "id": "UC-Q12",
 "title": "Launch week: what goes up, what comes down, who studies it",
 "role": "space analyst",
 "showcase": null,
 "question": "Launch week is here. Which objects go up and into which orbits, when can the ground confirm it, and which research follows?",
 "hops": [
  {
   "node": "launches-mcp",
   "class": "SpaceLaunchEvent",
   "via": "the launches are launch events with their pads and windows",
   "join_state": "EXISTS",
   "join_ref": "the launch streams map to SpaceLaunchEvent on main (geospatial-v1)",
   "join_evidence": "the launch streams map to SpaceLaunchEvent on main (geospatial-v1)"
  },
  {
   "node": "orbital-catalog-mcp",
   "class": "SpaceObject",
   "via": "the objects and their orbits are the catalog entries to watch after separation",
   "join_state": "EXISTS",
   "join_ref": "the orbital streams map to SpaceObject on main",
   "join_evidence": "the orbital streams map to SpaceObject on main"
  },
  {
   "node": "earth-observation-mcp",
   "class": "CoverageVolume",
   "via": "the ground confirmation comes from the coverage volumes over the fall zones",
   "join_state": "EXISTS",
   "join_ref": "the earth-observation streams map to CoverageVolume on main",
   "join_evidence": "the earth-observation streams map to CoverageVolume on main"
  },
  {
   "node": "flight-sources-mcp",
   "class": "Fix",
   "via": "the airspace closures around the pads and fall zones are fixes over the corridors",
   "join_state": "EXISTS",
   "join_ref": "J002",
   "join_evidence": "source_meta ontology_class hints on main resolve to Fix (core module geospatial-v1); scion_sdk/geospatial/mappings.py GEOSPATIAL_CLASS_IRIS"
  },
  {
   "node": "scholarx",
   "class": "Paper",
   "via": "the research following the campaign is the paper set on the same objects",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "medulla-geo",
   "class": "Geometry",
   "via": "the fall zones and the corridor geometries are the spatial base",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-geo",
   "join_evidence": "crates/medulla-geo"
  },
  {
   "node": "medulla-tsdb",
   "class": "TimeBucket",
   "via": "the revisit cadence and the launch history are time buckets",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tsdb",
   "join_evidence": "crates/medulla-tsdb"
  },
  {
   "node": "medulla-owl-reasoner",
   "class": "ClassAssertion",
   "via": "the launch, object and coverage classes classify onto one vocabulary",
   "join_state": "EXISTS",
   "join_ref": "the core mappings on main",
   "join_evidence": "the core mappings on main"
  },
  {
   "node": "medulla-mining",
   "class": "FrequentItemset",
   "via": "the launch cadence and anomaly patterns are mined from the history",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-mining",
   "join_evidence": "crates/medulla-mining"
  },
  {
   "node": "medulla-federation",
   "class": "FederationPlan",
   "via": "one plan federates the catalogs, the imagery and the literature",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-federation",
   "join_evidence": "crates/medulla-federation"
  },
  {
   "node": "medulla-document",
   "class": "Document",
   "via": "the mission briefs and the papers are governed documents",
   "join_state": "EXISTS",
   "join_ref": "J071",
   "join_evidence": "capability classes and connector superclasses both name core:Document on main"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "the observation priorities are ranked under revisit and weather windows",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank",
   "join_evidence": "crates/medulla-decision-rank"
  }
 ],
 "hop_count": 12,
 "checks": [
  {
   "layer": "OWL",
   "what": "launch events, space objects and coverage volumes classify onto one queried vocabulary"
  },
  {
   "layer": "statistical decision",
   "what": "observation priorities ranked under revisit and weather uncertainty"
  }
 ],
 "actions": [
  {
   "action": "set the observation priorities for the week",
   "approval": "the science lead approves the priority list"
  }
 ],
 "agents": [
  "campaign agent tracks the launches and the separation windows",
  "catalog agent follows the objects after separation",
  "planner agent ranks the observation priorities (human approval gate)"
 ],
 "missing": []
}
```

## UC-Q13 — The media library is a mess: organize it, index it, and make it talk

**Role:** media curator · **Hops:** 21

> The home media library is duplicated, mislabeled and half unplayable. Organize it, index what is in it, and make the audio and video searchable.

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `jellyfin-mcp` | MediaLibrary | the served library is the MediaLibrary with its collections | MISSING · gap:media-library-link |
| 2 | `arr-mcp` | AssetInstance | the acquisition automation holds the library assets and their collection settings | EXISTS · J011 |
| 3 | `qbittorrent-agent` | AssetInstance | the downloads in flight are the same asset kind on the transfer side | EXISTS · J011 |
| 4 | `media-downloader` | MediaItem | the incoming media is the downloader's item queue | MISSING · gap:media-library-link |
| 5 | `audiobookshelf-mcp` | Library | the audiobooks are their own library with its items | MISSING · gap:media-library-link |
| 6 | `hdhomerun-mcp` | MediaItem | the live television captures are media items of the tuners | MISSING · gap:media-library-link |
| 7 | `owncast-agent` | MediaItem | the stream archive is media items of the streaming events | MISSING · gap:media-library-link |
| 8 | `rom-manager` | MediaItem | the retro collection is organized by its own metadata rules | MISSING · gap:media-library-link |
| 9 | `audio-transcriber` | Transcript | the spoken content is transcribed to text | EXISTS · J076 |
| 10 | `medulla-audio-asr` | Transcript | the transcripts are aligned engine-side to the audio they came from | EXISTS · J076 |
| 11 | `medulla-video` | Video | the video items are governed video with frame timing and keyframe identity | EXISTS · engine grounding |
| 12 | `medulla-image` | Image | the cover art and the frames are images with perceptual hashes (duplicate detection) | EXISTS · engine grounding |
| 13 | `medulla-document` | Document | the subtitles, the metadata and the descriptions are governed documents | EXISTS · J071 |
| 14 | `medulla-audio-tts` | SynthesizedAudio | the audio guides for the collection are synthesized speech | EXISTS · engine grounding |
| 15 | `medulla-shacl` | NodeShape | every item keeps a title, a source and a playability verdict or the shape flags it | EXISTS · engine grounding |
| 16 | `medulla-mining` | AssociationRule | what is watched together is mined as rules to rebuild the collections | EXISTS · engine grounding |
| 17 | `medulla-owl-reasoner` | ClassAssertion | the media item classes classify onto the media vocabulary | EXISTS · engine grounding |
| 18 | `medulla-tsdb` | TimeBucket | the watch and play history is a time bucket as-of the reorganization | EXISTS · engine grounding |
| 19 | `medulla-federation` | FederationPlan | one plan federates the libraries, the transfers and the photo library | EXISTS · engine grounding |
| 20 | `immich-api` | ImmichAsset | the family photos that belong to the same events are assets of the photo library | MISSING · gap:media-library-link |
| 21 | `nextcloud-agent` | File | the shared files behind the library live in the file hub | MISSING · gap:media-library-link |

### Checks

- **SHACL** — every item keeps a title, a source and a playability verdict
- **statistical decision** — collection rebuild proposed by association rules, ranked by confidence

### Actions (each with its approval step)

1. merge the duplicates and fix the metadata — *approval:* the curator approves each merge
2. publish the indexed collections — *approval:* the household approves what is served

### Agent graph

1. inventory agent scans the libraries and the transfers
2. index agent decodes, transcribes and hashes the items
3. curator agent proposes the merges (human approval gate)

### Missing joins this question exposes

- `media-library-link` → proposed SCION-MEDIA-LIBRARY-R001 (SCION-scion-sdk): media-item link

```json
{
 "id": "UC-Q13",
 "title": "The media library is a mess: organize it, index it, and make it talk",
 "role": "media curator",
 "showcase": null,
 "question": "The home media library is duplicated, mislabeled and half unplayable. Organize it, index what is in it, and make the audio and video searchable.",
 "hops": [
  {
   "node": "jellyfin-mcp",
   "class": "MediaLibrary",
   "via": "the served library is the MediaLibrary with its collections",
   "join_state": "MISSING",
   "join_ref": "gap:media-library-link",
   "join_evidence": "Acquisition automation, transfer tools and serving libraries declare the same media item under one contract key."
  },
  {
   "node": "arr-mcp",
   "class": "AssetInstance",
   "via": "the acquisition automation holds the library assets and their collection settings",
   "join_state": "EXISTS",
   "join_ref": "J011",
   "join_evidence": "connector ontology packs subClassOf core:AssetInstance (trm-v1); mapping exists on main"
  },
  {
   "node": "qbittorrent-agent",
   "class": "AssetInstance",
   "via": "the downloads in flight are the same asset kind on the transfer side",
   "join_state": "EXISTS",
   "join_ref": "J011",
   "join_evidence": "connector ontology packs subClassOf core:AssetInstance (trm-v1); mapping exists on main"
  },
  {
   "node": "media-downloader",
   "class": "MediaItem",
   "via": "the incoming media is the downloader's item queue",
   "join_state": "MISSING",
   "join_ref": "gap:media-library-link",
   "join_evidence": "Acquisition automation, transfer tools and serving libraries declare the same media item under one contract key."
  },
  {
   "node": "audiobookshelf-mcp",
   "class": "Library",
   "via": "the audiobooks are their own library with its items",
   "join_state": "MISSING",
   "join_ref": "gap:media-library-link",
   "join_evidence": "Acquisition automation, transfer tools and serving libraries declare the same media item under one contract key."
  },
  {
   "node": "hdhomerun-mcp",
   "class": "MediaItem",
   "via": "the live television captures are media items of the tuners",
   "join_state": "MISSING",
   "join_ref": "gap:media-library-link",
   "join_evidence": "Acquisition automation, transfer tools and serving libraries declare the same media item under one contract key."
  },
  {
   "node": "owncast-agent",
   "class": "MediaItem",
   "via": "the stream archive is media items of the streaming events",
   "join_state": "MISSING",
   "join_ref": "gap:media-library-link",
   "join_evidence": "Acquisition automation, transfer tools and serving libraries declare the same media item under one contract key."
  },
  {
   "node": "rom-manager",
   "class": "MediaItem",
   "via": "the retro collection is organized by its own metadata rules",
   "join_state": "MISSING",
   "join_ref": "gap:media-library-link",
   "join_evidence": "Acquisition automation, transfer tools and serving libraries declare the same media item under one contract key."
  },
  {
   "node": "audio-transcriber",
   "class": "Transcript",
   "via": "the spoken content is transcribed to text",
   "join_state": "EXISTS",
   "join_ref": "J076",
   "join_evidence": "capability classes and connector superclasses both name core:Transcript on main"
  },
  {
   "node": "medulla-audio-asr",
   "class": "Transcript",
   "via": "the transcripts are aligned engine-side to the audio they came from",
   "join_state": "EXISTS",
   "join_ref": "J076",
   "join_evidence": "capability classes and connector superclasses both name core:Transcript on main"
  },
  {
   "node": "medulla-video",
   "class": "Video",
   "via": "the video items are governed video with frame timing and keyframe identity",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-video (docs/capabilities.md)",
   "join_evidence": "crates/medulla-video (docs/capabilities.md)"
  },
  {
   "node": "medulla-image",
   "class": "Image",
   "via": "the cover art and the frames are images with perceptual hashes (duplicate detection)",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-image",
   "join_evidence": "crates/medulla-image"
  },
  {
   "node": "medulla-document",
   "class": "Document",
   "via": "the subtitles, the metadata and the descriptions are governed documents",
   "join_state": "EXISTS",
   "join_ref": "J071",
   "join_evidence": "capability classes and connector superclasses both name core:Document on main"
  },
  {
   "node": "medulla-audio-tts",
   "class": "SynthesizedAudio",
   "via": "the audio guides for the collection are synthesized speech",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tts-piper (docs/architecture/native_tts_piper.md)",
   "join_evidence": "crates/medulla-tts-piper (docs/architecture/native_tts_piper.md)"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every item keeps a title, a source and a playability verdict or the shape flags it",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl",
   "join_evidence": "crates/medulla-shacl"
  },
  {
   "node": "medulla-mining",
   "class": "AssociationRule",
   "via": "what is watched together is mined as rules to rebuild the collections",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-mining",
   "join_evidence": "crates/medulla-mining"
  },
  {
   "node": "medulla-owl-reasoner",
   "class": "ClassAssertion",
   "via": "the media item classes classify onto the media vocabulary",
   "join_state": "EXISTS",
   "join_ref": "the core mappings on main (media-v1)",
   "join_evidence": "the core mappings on main (media-v1)"
  },
  {
   "node": "medulla-tsdb",
   "class": "TimeBucket",
   "via": "the watch and play history is a time bucket as-of the reorganization",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tsdb",
   "join_evidence": "crates/medulla-tsdb"
  },
  {
   "node": "medulla-federation",
   "class": "FederationPlan",
   "via": "one plan federates the libraries, the transfers and the photo library",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-federation",
   "join_evidence": "crates/medulla-federation"
  },
  {
   "node": "immich-api",
   "class": "ImmichAsset",
   "via": "the family photos that belong to the same events are assets of the photo library",
   "join_state": "MISSING",
   "join_ref": "gap:media-library-link",
   "join_evidence": "Acquisition automation, transfer tools and serving libraries declare the same media item under one contract key."
  },
  {
   "node": "nextcloud-agent",
   "class": "File",
   "via": "the shared files behind the library live in the file hub",
   "join_state": "MISSING",
   "join_ref": "gap:media-library-link",
   "join_evidence": "Acquisition automation, transfer tools and serving libraries declare the same media item under one contract key."
  }
 ],
 "hop_count": 21,
 "checks": [
  {
   "layer": "SHACL",
   "what": "every item keeps a title, a source and a playability verdict"
  },
  {
   "layer": "statistical decision",
   "what": "collection rebuild proposed by association rules, ranked by confidence"
  }
 ],
 "actions": [
  {
   "action": "merge the duplicates and fix the metadata",
   "approval": "the curator approves each merge"
  },
  {
   "action": "publish the indexed collections",
   "approval": "the household approves what is served"
  }
 ],
 "agents": [
  "inventory agent scans the libraries and the transfers",
  "index agent decodes, transcribes and hashes the items",
  "curator agent proposes the merges (human approval gate)"
 ],
 "missing": [
  "media-library-link"
 ]
}
```

## UC-Q14 — The home network misbehaves: find it, fix it, keep it fixed

**Role:** home IT operator · **Hops:** 16

> The home network is slow and something keeps waking the machines. Which devices, DNS rules and services are involved, what is safe to change, and how do we keep it fixed?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `frigate-mcp` | FrigateEvent | the motion detections are FrigateEvents with their clips | MISSING · gap:workload-inventory-link |
| 2 | `home-assistant-agent` | Observation | the device state and sensor readings are the home's own observations | MISSING · gap:workload-inventory-link |
| 3 | `adguard-home-agent` | AdGuardRewrite | the blocking and rewrite rules are the AdGuardRewrite entries | MISSING · gap:network-edge-link |
| 4 | `technitium-dns-mcp` | DnsZone | the internal zones and their records resolve the same names | EXISTS · J044 |
| 5 | `caddy-mcp` | ReverseProxy | the local services are behind the reverse proxy routes | MISSING · gap:network-edge-link |
| 6 | `cloudflare-mcp` | CloudflareOperation | the edge and the public DNS are the cloudflare operations | MISSING · gap:network-edge-link |
| 7 | `fan-manager` | HardwareNode | the thermals and the fans of the boxes are the hardware state | MISSING · gap:workload-inventory-link |
| 8 | `systems-manager` | SystemService | the packages and services that wake at night are the system state | MISSING · gap:workload-inventory-link |
| 9 | `tunnel-manager` | Tunnel | the remote-access tunnels are the way in from outside | MISSING · gap:network-edge-link |
| 10 | `grafana-mcp` | Panel | the panels show the traffic and the wakes over time | MISSING · gap:service-slo-link |
| 11 | `uptime-kuma-agent` | UptimeMonitor |  the monitors show which services flapped | EXISTS · J052 |
| 12 | `medulla-image` | Image | the detection frames are images the operator can review | EXISTS · engine grounding |
| 13 | `medulla-tsdb` | TimeBucket | the traffic and wake history are time buckets as-of the incident | EXISTS · engine grounding |
| 14 | `medulla-owl-reasoner` | ClassAssertion | the device, service and rule classes classify onto one vocabulary | EXISTS · engine grounding |
| 15 | `medulla-decision-policy` | HardConstraint | the hard constraints: no rule change without a rollback, no tunnel without expiry | EXISTS · engine grounding |
| 16 | `medulla-shacl` | NodeShape | every device keeps an owner and a patch window or the shape flags it | EXISTS · engine grounding |

### Checks

- **SHACL** — every device keeps an owner and a patch window
- **OWL** — the device, service and rule classes classify onto one vocabulary so the cause query spans DNS, proxy and hosts

### Actions (each with its approval step)

1. fix the DNS and proxy rules with a rollback plan — *approval:* the household operator approves each change
2. patch and silence the waking services — *approval:* the operator approves the maintenance window

### Agent graph

1. network agent correlates DNS, proxy and tunnel state
2. host agent reads the device and thermal state
3. fix agent stages the changes with rollback (human approval gate)

### Missing joins this question exposes

- `workload-inventory-link` → proposed SCION-WORKLOAD-INVENTORY-R001 (SCION-scion-sdk): workload inventory link
- `network-edge-link` → proposed SCION-NETWORK-EDGE-R001 (SCION-scion-sdk): network edge link
- `service-slo-link` → proposed SCION-SERVICE-SLO-R001 (SCION-scion-sdk): service-to-SLO link

```json
{
 "id": "UC-Q14",
 "title": "The home network misbehaves: find it, fix it, keep it fixed",
 "role": "home IT operator",
 "showcase": null,
 "question": "The home network is slow and something keeps waking the machines. Which devices, DNS rules and services are involved, what is safe to change, and how do we keep it fixed?",
 "hops": [
  {
   "node": "frigate-mcp",
   "class": "FrigateEvent",
   "via": "the motion detections are FrigateEvents with their clips",
   "join_state": "MISSING",
   "join_ref": "gap:workload-inventory-link",
   "join_evidence": "Two workload inventories (orchestration cluster, container platform, home devices, systems packages) declare the same running thing under one contract key."
  },
  {
   "node": "home-assistant-agent",
   "class": "Observation",
   "via": "the device state and sensor readings are the home's own observations",
   "join_state": "MISSING",
   "join_ref": "gap:workload-inventory-link",
   "join_evidence": "Two workload inventories (orchestration cluster, container platform, home devices, systems packages) declare the same running thing under one contract key."
  },
  {
   "node": "adguard-home-agent",
   "class": "AdGuardRewrite",
   "via": "the blocking and rewrite rules are the AdGuardRewrite entries",
   "join_state": "MISSING",
   "join_ref": "gap:network-edge-link",
   "join_evidence": "DNS zones and records, reverse-proxy routes, tunnels and edge operations declare the services and hostnames they expose under one contract key."
  },
  {
   "node": "technitium-dns-mcp",
   "class": "DnsZone",
   "via": "the internal zones and their records resolve the same names",
   "join_state": "EXISTS",
   "join_ref": "J044",
   "join_evidence": "connector ontology packs subClassOf core:Policy (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "caddy-mcp",
   "class": "ReverseProxy",
   "via": "the local services are behind the reverse proxy routes",
   "join_state": "MISSING",
   "join_ref": "gap:network-edge-link",
   "join_evidence": "DNS zones and records, reverse-proxy routes, tunnels and edge operations declare the services and hostnames they expose under one contract key."
  },
  {
   "node": "cloudflare-mcp",
   "class": "CloudflareOperation",
   "via": "the edge and the public DNS are the cloudflare operations",
   "join_state": "MISSING",
   "join_ref": "gap:network-edge-link",
   "join_evidence": "DNS zones and records, reverse-proxy routes, tunnels and edge operations declare the services and hostnames they expose under one contract key."
  },
  {
   "node": "fan-manager",
   "class": "HardwareNode",
   "via": "the thermals and the fans of the boxes are the hardware state",
   "join_state": "MISSING",
   "join_ref": "gap:workload-inventory-link",
   "join_evidence": "Two workload inventories (orchestration cluster, container platform, home devices, systems packages) declare the same running thing under one contract key."
  },
  {
   "node": "systems-manager",
   "class": "SystemService",
   "via": "the packages and services that wake at night are the system state",
   "join_state": "MISSING",
   "join_ref": "gap:workload-inventory-link",
   "join_evidence": "Two workload inventories (orchestration cluster, container platform, home devices, systems packages) declare the same running thing under one contract key."
  },
  {
   "node": "tunnel-manager",
   "class": "Tunnel",
   "via": "the remote-access tunnels are the way in from outside",
   "join_state": "MISSING",
   "join_ref": "gap:network-edge-link",
   "join_evidence": "DNS zones and records, reverse-proxy routes, tunnels and edge operations declare the services and hostnames they expose under one contract key."
  },
  {
   "node": "grafana-mcp",
   "class": "Panel",
   "via": "the panels show the traffic and the wakes over time",
   "join_state": "MISSING",
   "join_ref": "gap:service-slo-link",
   "join_evidence": "A service declares its monitors, SLO targets and dashboards under one contract key, so an impact question walks service to monitor to dashboard."
  },
  {
   "node": "uptime-kuma-agent",
   "class": "UptimeMonitor",
   "via": " the monitors show which services flapped",
   "join_state": "EXISTS",
   "join_ref": "J052",
   "join_evidence": "connector ontology packs subClassOf core:Server (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "medulla-image",
   "class": "Image",
   "via": "the detection frames are images the operator can review",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-image",
   "join_evidence": "crates/medulla-image"
  },
  {
   "node": "medulla-tsdb",
   "class": "TimeBucket",
   "via": "the traffic and wake history are time buckets as-of the incident",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tsdb",
   "join_evidence": "crates/medulla-tsdb"
  },
  {
   "node": "medulla-owl-reasoner",
   "class": "ClassAssertion",
   "via": "the device, service and rule classes classify onto one vocabulary",
   "join_state": "EXISTS",
   "join_ref": "the core mappings on main",
   "join_evidence": "the core mappings on main"
  },
  {
   "node": "medulla-decision-policy",
   "class": "HardConstraint",
   "via": "the hard constraints: no rule change without a rollback, no tunnel without expiry",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-policy",
   "join_evidence": "crates/medulla-decision-policy"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every device keeps an owner and a patch window or the shape flags it",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl",
   "join_evidence": "crates/medulla-shacl"
  }
 ],
 "hop_count": 16,
 "checks": [
  {
   "layer": "SHACL",
   "what": "every device keeps an owner and a patch window"
  },
  {
   "layer": "OWL",
   "what": "the device, service and rule classes classify onto one vocabulary so the cause query spans DNS, proxy and hosts"
  }
 ],
 "actions": [
  {
   "action": "fix the DNS and proxy rules with a rollback plan",
   "approval": "the household operator approves each change"
  },
  {
   "action": "patch and silence the waking services",
   "approval": "the operator approves the maintenance window"
  }
 ],
 "agents": [
  "network agent correlates DNS, proxy and tunnel state",
  "host agent reads the device and thermal state",
  "fix agent stages the changes with rollback (human approval gate)"
 ],
 "missing": [
  "workload-inventory-link",
  "network-edge-link",
  "service-slo-link"
 ]
}
```

## UC-Q15 — The contract wall: what do these statutes and filings obligate us to

**Role:** compliance officer · **Hops:** 14

> The regulator filed new guidance and our contract wall changed. What do these statutes, filings and contracts obligate us to, by when, and who owns each obligation?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `global-law-connector` | ReferenceTerm | the statutes and guidance are the legal reference set | MISSING · gap:control-evidence-link |
| 2 | `legal-peripherals-mcp` | AgencyGuidance | the agency filings and guidance letters are AgencyGuidance documents | EXISTS · J021 |
| 3 | `paperless-ngx-mcp` | PaperlessDocumentReference | the executed contracts are archived references in the document hub | EXISTS · J021 |
| 4 | `stirlingpdf-agent` | PdfOperation | the scanned contracts are normalized through the PDF pipeline | EXISTS · J005 |
| 5 | `medulla-document` | Document | the obligations are cited from governed document spans | EXISTS · J071 |
| 6 | `onetrust-api` | ComplianceIssue | the privacy side of the same filings is the ComplianceIssue set with its assessments | MISSING · gap:control-evidence-link |
| 7 | `ciso-assistant-api` | Control | the security controls that answer the obligations are the Control records | MISSING · gap:control-evidence-link |
| 8 | `nextcloud-agent` | File | the negotiation drafts and versions are the file hub's files | MISSING · gap:customer-commitment-link |
| 9 | `microsoft-agent` | Calendar | the filing deadlines are on the counsel calendar | MISSING · gap:process-instance-link |
| 10 | `medulla-shacl` | NodeShape | every obligation keeps a statute cite, an owner and a deadline or the shape rejects it | EXISTS · engine grounding |
| 11 | `medulla-shex` | ShapeExpression | the contract data shapes are validated with ShEx conformance at the boundary | EXISTS · engine grounding |
| 12 | `medulla-owl-reasoner` | ClassAssertion | the statute, guidance and obligation classes classify onto one vocabulary | EXISTS · engine grounding |
| 13 | `medulla-decision-rank` | RankedOption | the obligation responses are ranked by deadline and exposure | EXISTS · engine grounding |
| 14 | `medulla-decision-outcomes` | Outcome | the obligation outcomes and the evidence are sealed per filing | EXISTS · engine grounding |

### Checks

- **SHACL** — every obligation keeps a statute cite, an owner and a deadline
- **ShEx** — the contract data conforms to the boundary shapes
- **statistical decision** — responses ranked by deadline and exposure

### Actions (each with its approval step)

1. assign each obligation an owner and a date — *approval:* the compliance officer signs the obligation map; each owner accepts
2. file the response packets — *approval:* counsel approves each filing

### Agent graph

1. legal agent parses the guidance and the contract wall
2. obligation agent cites the spans and builds the obligation map
3. filing agent stages the response packets (human approval gate)

### Missing joins this question exposes

- `control-evidence-link` → proposed SCION-CONTROL-EVIDENCE-R001 (SCION-scion-sdk): control-to-evidence link
- `customer-commitment-link` → proposed SCION-CUSTOMER-COMMITMENT-R001 (SCION-scion-sdk): commitment-to-service link
- `process-instance-link` → proposed SCION-PROCESS-INSTANCE-R001 (SCION-scion-sdk): process-to-instance link

```json
{
 "id": "UC-Q15",
 "title": "The contract wall: what do these statutes and filings obligate us to",
 "role": "compliance officer",
 "showcase": null,
 "question": "The regulator filed new guidance and our contract wall changed. What do these statutes, filings and contracts obligate us to, by when, and who owns each obligation?",
 "hops": [
  {
   "node": "global-law-connector",
   "class": "ReferenceTerm",
   "via": "the statutes and guidance are the legal reference set",
   "join_state": "MISSING",
   "join_ref": "gap:control-evidence-link",
   "join_evidence": "A control, assessment or compliance issue links the assets, identities and incidents its evidence covers under one contract key."
  },
  {
   "node": "legal-peripherals-mcp",
   "class": "AgencyGuidance",
   "via": "the agency filings and guidance letters are AgencyGuidance documents",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "paperless-ngx-mcp",
   "class": "PaperlessDocumentReference",
   "via": "the executed contracts are archived references in the document hub",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "stirlingpdf-agent",
   "class": "PdfOperation",
   "via": "the scanned contracts are normalized through the PDF pipeline",
   "join_state": "EXISTS",
   "join_ref": "J005",
   "join_evidence": "connector ontology packs subClassOf core:Action (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "medulla-document",
   "class": "Document",
   "via": "the obligations are cited from governed document spans",
   "join_state": "EXISTS",
   "join_ref": "J071",
   "join_evidence": "capability classes and connector superclasses both name core:Document on main"
  },
  {
   "node": "onetrust-api",
   "class": "ComplianceIssue",
   "via": "the privacy side of the same filings is the ComplianceIssue set with its assessments",
   "join_state": "MISSING",
   "join_ref": "gap:control-evidence-link",
   "join_evidence": "A control, assessment or compliance issue links the assets, identities and incidents its evidence covers under one contract key."
  },
  {
   "node": "ciso-assistant-api",
   "class": "Control",
   "via": "the security controls that answer the obligations are the Control records",
   "join_state": "MISSING",
   "join_ref": "gap:control-evidence-link",
   "join_evidence": "A control, assessment or compliance issue links the assets, identities and incidents its evidence covers under one contract key."
  },
  {
   "node": "nextcloud-agent",
   "class": "File",
   "via": "the negotiation drafts and versions are the file hub's files",
   "join_state": "MISSING",
   "join_ref": "gap:customer-commitment-link",
   "join_evidence": "A contract, SLA or opportunity links the services and changes that can breach it under one contract key."
  },
  {
   "node": "microsoft-agent",
   "class": "Calendar",
   "via": "the filing deadlines are on the counsel calendar",
   "join_state": "MISSING",
   "join_ref": "gap:process-instance-link",
   "join_evidence": "A process model links its running instances, the calendar load behind them and the application fact sheets they depend on under one contract key."
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every obligation keeps a statute cite, an owner and a deadline or the shape rejects it",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl",
   "join_evidence": "crates/medulla-shacl"
  },
  {
   "node": "medulla-shex",
   "class": "ShapeExpression",
   "via": "the contract data shapes are validated with ShEx conformance at the boundary",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shex: Method::ShexValidate (docs/capabilities.md)",
   "join_evidence": "crates/medulla-shex: Method::ShexValidate (docs/capabilities.md)"
  },
  {
   "node": "medulla-owl-reasoner",
   "class": "ClassAssertion",
   "via": "the statute, guidance and obligation classes classify onto one vocabulary",
   "join_state": "EXISTS",
   "join_ref": "the core mappings on main",
   "join_evidence": "the core mappings on main"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "the obligation responses are ranked by deadline and exposure",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank",
   "join_evidence": "crates/medulla-decision-rank"
  },
  {
   "node": "medulla-decision-outcomes",
   "class": "Outcome",
   "via": "the obligation outcomes and the evidence are sealed per filing",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-outcome-types",
   "join_evidence": "crates/medulla-decision-outcome-types"
  }
 ],
 "hop_count": 14,
 "checks": [
  {
   "layer": "SHACL",
   "what": "every obligation keeps a statute cite, an owner and a deadline"
  },
  {
   "layer": "ShEx",
   "what": "the contract data conforms to the boundary shapes"
  },
  {
   "layer": "statistical decision",
   "what": "responses ranked by deadline and exposure"
  }
 ],
 "actions": [
  {
   "action": "assign each obligation an owner and a date",
   "approval": "the compliance officer signs the obligation map; each owner accepts"
  },
  {
   "action": "file the response packets",
   "approval": "counsel approves each filing"
  }
 ],
 "agents": [
  "legal agent parses the guidance and the contract wall",
  "obligation agent cites the spans and builds the obligation map",
  "filing agent stages the response packets (human approval gate)"
 ],
 "missing": [
  "control-evidence-link",
  "customer-commitment-link",
  "process-instance-link"
 ]
}
```

## UC-Q16 — Write the family history from what survives

**Role:** family historian · **Hops:** 15

> Write the family history from what survives: the tree, the photos, the letters, the recorded voices and the archived web pages. Which claims are sourced, and what is missing?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `gramps-mcp` | Person | the tree is the spine: Persons, Families, Events and Places with their Source citations | MISSING · gap:source-citation-link |
| 2 | `immich-api` | ImmichAsset | the family photos are assets tagged with the people they show | MISSING · gap:identity-alias-links |
| 3 | `world-reference-mcp` | Place | the places and terms are aligned to the reference vocabulary | EXISTS · engine grounding |
| 4 | `scholarx` | Paper | the published genealogies and local histories are the paper set | EXISTS · J021 |
| 5 | `searxng-mcp` | SearchResult | the open web leads are retrieved from the self-hosted engine | EXISTS · J052 |
| 6 | `lucerna-mcp` | SearchResult | the second search surface covers what the first missed | MISSING · gap:source-citation-link |
| 7 | `pulselink-mcp` | SearchResult | the open-web and social research source covers the living memory | MISSING · gap:source-citation-link |
| 8 | `webarchiver` | WebPageScreenshot | the fragile pages are captured with screenshots and link lists | MISSING · gap:source-citation-link |
| 9 | `archivebox-api` | WebSnapshot | the durable captures are the archive snapshots | MISSING · gap:source-citation-link |
| 10 | `freshrss-agent` | RssFeed | the local history feeds are tracked for new material | EXISTS · J021 |
| 11 | `medulla-document` | Document | the letters and the typed pages are decoded into governed document spans | EXISTS · J071 |
| 12 | `medulla-image` | PerceptualHash | the same photograph in different albums is one hash family | EXISTS · engine grounding |
| 13 | `medulla-audio-asr` | Transcript | the recorded voices are transcribed and aligned to the audio | EXISTS · J076 |
| 14 | `medulla-owl-reasoner` | ClassAssertion | the source classes classify so one query spans tree, photo, letter and capture | EXISTS · engine grounding |
| 15 | `medulla-decision-rank` | RankedOption | the source reliability ranking decides what a claim can rest on | EXISTS · engine grounding |

### Checks

- **SHACL** — every claim cites at least one source; every source keeps a capture or a citation
- **OWL** — the source and person classes classify onto one vocabulary

### Actions (each with its approval step)

1. publish the sourced chapters — *approval:* the family editor approves each chapter; living relatives consent to the personal sections
2. queue the missing-evidence requests — *approval:* the historian approves the request list

### Agent graph

1. archive agent collects the captures and the transcripts
2. claim agent ties each claim to its sources
3. editor agent drafts the chapters (human approval gate)

### Missing joins this question exposes

- `source-citation-link` → proposed SCION-SOURCE-CITATION-R001 (SCION-scion-sdk): citation-to-capture link
- `identity-alias-links` → proposed SCION-IDENTITY-LINKS-R001 (SCION-scion-sdk): identity alias emission

```json
{
 "id": "UC-Q16",
 "title": "Write the family history from what survives",
 "role": "family historian",
 "showcase": null,
 "question": "Write the family history from what survives: the tree, the photos, the letters, the recorded voices and the archived web pages. Which claims are sourced, and what is missing?",
 "hops": [
  {
   "node": "gramps-mcp",
   "class": "Person",
   "via": "the tree is the spine: Persons, Families, Events and Places with their Source citations",
   "join_state": "MISSING",
   "join_ref": "gap:source-citation-link",
   "join_evidence": "A source citation links the archived capture, the search result or the transcript it rests on under one contract key."
  },
  {
   "node": "immich-api",
   "class": "ImmichAsset",
   "via": "the family photos are assets tagged with the people they show",
   "join_state": "MISSING",
   "join_ref": "gap:identity-alias-links",
   "join_evidence": "Connectors emit identity alias links (the aliasOf property) for the same person across their surfaces; a tenant that imports the identity-links module gets owl:sameAs merging by OWL reasoning. No connector emits alias links on main today."
  },
  {
   "node": "world-reference-mcp",
   "class": "Place",
   "via": "the places and terms are aligned to the reference vocabulary",
   "join_state": "EXISTS",
   "join_ref": "the reference streams declare their mappings on main",
   "join_evidence": "the reference streams declare their mappings on main"
  },
  {
   "node": "scholarx",
   "class": "Paper",
   "via": "the published genealogies and local histories are the paper set",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "searxng-mcp",
   "class": "SearchResult",
   "via": "the open web leads are retrieved from the self-hosted engine",
   "join_state": "EXISTS",
   "join_ref": "J052",
   "join_evidence": "connector ontology packs subClassOf core:Server (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "lucerna-mcp",
   "class": "SearchResult",
   "via": "the second search surface covers what the first missed",
   "join_state": "MISSING",
   "join_ref": "gap:source-citation-link",
   "join_evidence": "A source citation links the archived capture, the search result or the transcript it rests on under one contract key."
  },
  {
   "node": "pulselink-mcp",
   "class": "SearchResult",
   "via": "the open-web and social research source covers the living memory",
   "join_state": "MISSING",
   "join_ref": "gap:source-citation-link",
   "join_evidence": "A source citation links the archived capture, the search result or the transcript it rests on under one contract key."
  },
  {
   "node": "webarchiver",
   "class": "WebPageScreenshot",
   "via": "the fragile pages are captured with screenshots and link lists",
   "join_state": "MISSING",
   "join_ref": "gap:source-citation-link",
   "join_evidence": "A source citation links the archived capture, the search result or the transcript it rests on under one contract key."
  },
  {
   "node": "archivebox-api",
   "class": "WebSnapshot",
   "via": "the durable captures are the archive snapshots",
   "join_state": "MISSING",
   "join_ref": "gap:source-citation-link",
   "join_evidence": "A source citation links the archived capture, the search result or the transcript it rests on under one contract key."
  },
  {
   "node": "freshrss-agent",
   "class": "RssFeed",
   "via": "the local history feeds are tracked for new material",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "medulla-document",
   "class": "Document",
   "via": "the letters and the typed pages are decoded into governed document spans",
   "join_state": "EXISTS",
   "join_ref": "J071",
   "join_evidence": "capability classes and connector superclasses both name core:Document on main"
  },
  {
   "node": "medulla-image",
   "class": "PerceptualHash",
   "via": "the same photograph in different albums is one hash family",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-image",
   "join_evidence": "crates/medulla-image"
  },
  {
   "node": "medulla-audio-asr",
   "class": "Transcript",
   "via": "the recorded voices are transcribed and aligned to the audio",
   "join_state": "EXISTS",
   "join_ref": "J076",
   "join_evidence": "capability classes and connector superclasses both name core:Transcript on main"
  },
  {
   "node": "medulla-owl-reasoner",
   "class": "ClassAssertion",
   "via": "the source classes classify so one query spans tree, photo, letter and capture",
   "join_state": "EXISTS",
   "join_ref": "the core mappings on main",
   "join_evidence": "the core mappings on main"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "the source reliability ranking decides what a claim can rest on",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank",
   "join_evidence": "crates/medulla-decision-rank"
  }
 ],
 "hop_count": 15,
 "checks": [
  {
   "layer": "SHACL",
   "what": "every claim cites at least one source; every source keeps a capture or a citation"
  },
  {
   "layer": "OWL",
   "what": "the source and person classes classify onto one vocabulary"
  }
 ],
 "actions": [
  {
   "action": "publish the sourced chapters",
   "approval": "the family editor approves each chapter; living relatives consent to the personal sections"
  },
  {
   "action": "queue the missing-evidence requests",
   "approval": "the historian approves the request list"
  }
 ],
 "agents": [
  "archive agent collects the captures and the transcripts",
  "claim agent ties each claim to its sources",
  "editor agent drafts the chapters (human approval gate)"
 ],
 "missing": [
  "source-citation-link",
  "identity-alias-links"
 ]
}
```

## UC-Q17 — Run the household: meals, money and the week

**Role:** parent · **Hops:** 14

> Plan the week: meals for everyone's diet, the grocery budget, the school runs and the family calendar. What does it cost, and what can we cut?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `mealie-mcp` | MealPlan | the week's meals are a MealPlan of Recipes with Ingredients and a ShoppingList | MISSING · gap:meal-nutrition-link |
| 2 | `wger-agent` | DailyNutrientSummary | the nutrient summaries and the training load set the diet limits | MISSING · gap:meal-nutrition-link |
| 3 | `firefly-iii-mcp` | Budget | the grocery budget is the budget spine with its BudgetLimits | EXISTS · J070 |
| 4 | `medulla-finance` | Budget | the budget kernel reads the same budget vocabulary as the ledger | EXISTS · J070 |
| 5 | `medulla-tsdb` | TimeSeries | the grocery price history is a time series as-of the shopping dates | EXISTS · engine grounding |
| 6 | `nextcloud-agent` | CalendarEvent | the family calendar holds the school runs and the activities | MISSING · gap:process-instance-link |
| 7 | `microsoft-agent` | Calendar | the work calendars that collide with the school runs are the Microsoft calendars | MISSING · gap:process-instance-link |
| 8 | `home-assistant-agent` | Event | the home events (the freezer alarm, the filter change) are the household's own events | MISSING · gap:workload-inventory-link |
| 9 | `weather-observations-mcp` | Prediction | the weather sets the outdoor meals and the school-run risk | EXISTS · engine grounding |
| 10 | `transit-mobility-mcp` | BikeshareStation | the school runs use the transit and bike options when cars fail | EXISTS · engine grounding |
| 11 | `listmonk-api` | SubscriptionList | the family newsletter and the group orders run on the lists | MISSING · gap:incident-timeline-link |
| 12 | `postiz-agent` | Message | the group-order announcements are the outreach messages | EXISTS · J034 |
| 13 | `medulla-shacl` | NodeShape | every meal keeps its diet lines and every budget line its category or the shape flags it | EXISTS · engine grounding |
| 14 | `medulla-decision-rank` | RankedOption | the meal and spend options are ranked under budget and diet constraints | EXISTS · engine grounding |

### Checks

- **SHACL** — every meal keeps its diet lines; every budget line its category
- **statistical decision** — meal and spend options ranked under budget and diet constraints

### Actions (each with its approval step)

1. publish the week plan and the shopping list — *approval:* the household approves the plan; one adult confirms the spend ceiling
2. send the group-order announcements — *approval:* the sender approves the list

### Agent graph

1. menu agent builds the week against the diet limits
2. budget agent prices the list against the budget
3. schedule agent fits the runs into the calendars

### Missing joins this question exposes

- `meal-nutrition-link` → proposed SCION-MEAL-NUTRITION-R001 (SCION-scion-sdk): recipe-to-nutrient link
- `process-instance-link` → proposed SCION-PROCESS-INSTANCE-R001 (SCION-scion-sdk): process-to-instance link
- `workload-inventory-link` → proposed SCION-WORKLOAD-INVENTORY-R001 (SCION-scion-sdk): workload inventory link
- `incident-timeline-link` → proposed SCION-INCIDENT-TIMELINE-R001 (SCION-scion-sdk): incident-to-timeline link

```json
{
 "id": "UC-Q17",
 "title": "Run the household: meals, money and the week",
 "role": "parent",
 "showcase": null,
 "question": "Plan the week: meals for everyone's diet, the grocery budget, the school runs and the family calendar. What does it cost, and what can we cut?",
 "hops": [
  {
   "node": "mealie-mcp",
   "class": "MealPlan",
   "via": "the week's meals are a MealPlan of Recipes with Ingredients and a ShoppingList",
   "join_state": "MISSING",
   "join_ref": "gap:meal-nutrition-link",
   "join_evidence": "A recipe meal plan links the nutrient requirements it satisfies through the nutrition vocabulary's property chain; the recipe connector declares no core mapping today."
  },
  {
   "node": "wger-agent",
   "class": "DailyNutrientSummary",
   "via": "the nutrient summaries and the training load set the diet limits",
   "join_state": "MISSING",
   "join_ref": "gap:meal-nutrition-link",
   "join_evidence": "A recipe meal plan links the nutrient requirements it satisfies through the nutrition vocabulary's property chain; the recipe connector declares no core mapping today."
  },
  {
   "node": "firefly-iii-mcp",
   "class": "Budget",
   "via": "the grocery budget is the budget spine with its BudgetLimits",
   "join_state": "EXISTS",
   "join_ref": "J070",
   "join_evidence": "capability classes and connector superclasses both name core:Budget on main"
  },
  {
   "node": "medulla-finance",
   "class": "Budget",
   "via": "the budget kernel reads the same budget vocabulary as the ledger",
   "join_state": "EXISTS",
   "join_ref": "J070",
   "join_evidence": "capability classes and connector superclasses both name core:Budget on main"
  },
  {
   "node": "medulla-tsdb",
   "class": "TimeSeries",
   "via": "the grocery price history is a time series as-of the shopping dates",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tsdb",
   "join_evidence": "crates/medulla-tsdb"
  },
  {
   "node": "nextcloud-agent",
   "class": "CalendarEvent",
   "via": "the family calendar holds the school runs and the activities",
   "join_state": "MISSING",
   "join_ref": "gap:process-instance-link",
   "join_evidence": "A process model links its running instances, the calendar load behind them and the application fact sheets they depend on under one contract key."
  },
  {
   "node": "microsoft-agent",
   "class": "Calendar",
   "via": "the work calendars that collide with the school runs are the Microsoft calendars",
   "join_state": "MISSING",
   "join_ref": "gap:process-instance-link",
   "join_evidence": "A process model links its running instances, the calendar load behind them and the application fact sheets they depend on under one contract key."
  },
  {
   "node": "home-assistant-agent",
   "class": "Event",
   "via": "the home events (the freezer alarm, the filter change) are the household's own events",
   "join_state": "MISSING",
   "join_ref": "gap:workload-inventory-link",
   "join_evidence": "Two workload inventories (orchestration cluster, container platform, home devices, systems packages) declare the same running thing under one contract key."
  },
  {
   "node": "weather-observations-mcp",
   "class": "Prediction",
   "via": "the weather sets the outdoor meals and the school-run risk",
   "join_state": "EXISTS",
   "join_ref": "the Prediction streams map on main",
   "join_evidence": "the Prediction streams map on main"
  },
  {
   "node": "transit-mobility-mcp",
   "class": "BikeshareStation",
   "via": "the school runs use the transit and bike options when cars fail",
   "join_state": "EXISTS",
   "join_ref": "the transit streams resolve their hints on main",
   "join_evidence": "the transit streams resolve their hints on main"
  },
  {
   "node": "listmonk-api",
   "class": "SubscriptionList",
   "via": "the family newsletter and the group orders run on the lists",
   "join_state": "MISSING",
   "join_ref": "gap:incident-timeline-link",
   "join_evidence": "An incident or change record links the notification channels and the outreach surfaces that carry its timeline under one contract key."
  },
  {
   "node": "postiz-agent",
   "class": "Message",
   "via": "the group-order announcements are the outreach messages",
   "join_state": "EXISTS",
   "join_ref": "J034",
   "join_evidence": "connector ontology packs subClassOf core:Message (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every meal keeps its diet lines and every budget line its category or the shape flags it",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl",
   "join_evidence": "crates/medulla-shacl"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "the meal and spend options are ranked under budget and diet constraints",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank",
   "join_evidence": "crates/medulla-decision-rank"
  }
 ],
 "hop_count": 14,
 "checks": [
  {
   "layer": "SHACL",
   "what": "every meal keeps its diet lines; every budget line its category"
  },
  {
   "layer": "statistical decision",
   "what": "meal and spend options ranked under budget and diet constraints"
  }
 ],
 "actions": [
  {
   "action": "publish the week plan and the shopping list",
   "approval": "the household approves the plan; one adult confirms the spend ceiling"
  },
  {
   "action": "send the group-order announcements",
   "approval": "the sender approves the list"
  }
 ],
 "agents": [
  "menu agent builds the week against the diet limits",
  "budget agent prices the list against the budget",
  "schedule agent fits the runs into the calendars"
 ],
 "missing": [
  "meal-nutrition-link",
  "process-instance-link",
  "workload-inventory-link",
  "incident-timeline-link"
 ]
}
```

## UC-Q18 — Capital allocation under uncertainty

**Role:** CFO · **Hops:** 22

> Where does the next quarter of capital go — markets, projects or paydown? Rank the options under rate, price and demand uncertainty, and seal what we decided and why.

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `emerald-exchange` | Position | the current positions and their attribution are the market side of the books | EXISTS · J004 |
| 2 | `bellwether-mcp` | MacroPanel | the rate and macro vintages are the panel with its point-in-time series | MISSING · gap:customer-commitment-link |
| 3 | `firefly-iii-mcp` | Account | the internal accounts and the cash position are the ledger side | EXISTS · J004 |
| 4 | `erpnext-agent` | DocumentLifecycle | the project budgets and the paydown schedules carry their document lifecycle | EXISTS · J021 |
| 5 | `salesforce-agent` | Opportunity | the demand side: the pipeline opportunities behind the project cases | MISSING · gap:customer-commitment-link |
| 6 | `twenty-mcp` | PipelineStage | the second CRM's stage view confirms the same pipeline | MISSING · gap:customer-commitment-link |
| 7 | `clarity-api` | ClaritySession | the product usage sessions back the demand signals | MISSING · gap:service-slo-link |
| 8 | `medulla-finance` | FinancialInstrument | the instruments price through the finance kernel on the core vocabulary | EXISTS · J073 |
| 9 | `medulla-finance-market` | Bar | the prices and the regime shifts are the bars and quotes | EXISTS · J073 |
| 10 | `medulla-finance-quant` | Portfolio | the quant kernels size and filter the allocation options | EXISTS · engine grounding |
| 11 | `medulla-quantum` | QuantumProgram | the quantum optimiser proposes the allocation (proposal only; exact solver confirms) | EXISTS · engine grounding |
| 12 | `medulla-tsdb` | TimeBucket | the rate path and the demand trend are time buckets as-of the quarter | EXISTS · engine grounding |
| 13 | `medulla-mining` | Cluster | the regime and drawdown episodes are clustered from the history | EXISTS · engine grounding |
| 14 | `medulla-federation` | FederationPlan | one plan federates the books, the market feeds and the CRM signals | EXISTS · engine grounding |
| 15 | `medulla-virtual-graph` | VirtualMapping | each source's authority is named so the board packet cites who stated what | EXISTS · engine grounding |
| 16 | `medulla-owl-reasoner` | ClassAssertion | position, instrument and budget classes classify onto the finance vocabulary | EXISTS · engine grounding |
| 17 | `medulla-shacl` | NodeShape | every allocation keeps its mandate, its risk budget and its approval chain or the shape rejects it | EXISTS · engine grounding |
| 18 | `medulla-decision-policy` | HardConstraint | the mandate limits, the liquidity floor and the concentration caps are hard constraints | EXISTS · engine grounding |
| 19 | `medulla-decision-rank` | RankedOption | the allocation options are ranked under the uncertainty set | EXISTS · engine grounding |
| 20 | `medulla-decision-outcomes` | Outcome | the decision, its guards and its outcome are sealed for the next review | EXISTS · engine grounding |
| 21 | `medulla-document` | Document | the board packet and the prospectus are governed documents | EXISTS · J071 |
| 22 | `paperless-ngx-mcp` | PaperlessDocumentReference | the signed mandates are archived references | EXISTS · J021 |

### Checks

- **SHACL** — every allocation keeps mandate, risk budget and approval chain
- **OWL** — the finance vocabulary classifies positions, instruments and budgets into one queried graph
- **statistical decision** — allocation ranked under rate, price and demand uncertainty; quantum proposal confirmed by the exact solver

### Actions (each with its approval step)

1. set the allocation and the paydown schedule — *approval:* the board approves within the mandate; the CFO signs the schedule
2. seal the decision record with its outcome guards — *approval:* the risk officer accepts the guards

### Agent graph

1. market agent assembles the positions and the macro vintages
2. quant agent sizes the options and runs the optimisers
3. policy agent enforces the mandate constraints
4. board agent packages the decision (human approval gate)

### Missing joins this question exposes

- `customer-commitment-link` → proposed SCION-CUSTOMER-COMMITMENT-R001 (SCION-scion-sdk): commitment-to-service link
- `service-slo-link` → proposed SCION-SERVICE-SLO-R001 (SCION-scion-sdk): service-to-SLO link

```json
{
 "id": "UC-Q18",
 "title": "Capital allocation under uncertainty",
 "role": "CFO",
 "showcase": null,
 "question": "Where does the next quarter of capital go \u2014 markets, projects or paydown? Rank the options under rate, price and demand uncertainty, and seal what we decided and why.",
 "hops": [
  {
   "node": "emerald-exchange",
   "class": "Position",
   "via": "the current positions and their attribution are the market side of the books",
   "join_state": "EXISTS",
   "join_ref": "J004",
   "join_evidence": "connector ontology packs subClassOf core:Account (finance-v1); mapping exists on main"
  },
  {
   "node": "bellwether-mcp",
   "class": "MacroPanel",
   "via": "the rate and macro vintages are the panel with its point-in-time series",
   "join_state": "MISSING",
   "join_ref": "gap:customer-commitment-link",
   "join_evidence": "A contract, SLA or opportunity links the services and changes that can breach it under one contract key."
  },
  {
   "node": "firefly-iii-mcp",
   "class": "Account",
   "via": "the internal accounts and the cash position are the ledger side",
   "join_state": "EXISTS",
   "join_ref": "J004",
   "join_evidence": "connector ontology packs subClassOf core:Account (finance-v1); mapping exists on main"
  },
  {
   "node": "erpnext-agent",
   "class": "DocumentLifecycle",
   "via": "the project budgets and the paydown schedules carry their document lifecycle",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "salesforce-agent",
   "class": "Opportunity",
   "via": "the demand side: the pipeline opportunities behind the project cases",
   "join_state": "MISSING",
   "join_ref": "gap:customer-commitment-link",
   "join_evidence": "A contract, SLA or opportunity links the services and changes that can breach it under one contract key."
  },
  {
   "node": "twenty-mcp",
   "class": "PipelineStage",
   "via": "the second CRM's stage view confirms the same pipeline",
   "join_state": "MISSING",
   "join_ref": "gap:customer-commitment-link",
   "join_evidence": "A contract, SLA or opportunity links the services and changes that can breach it under one contract key."
  },
  {
   "node": "clarity-api",
   "class": "ClaritySession",
   "via": "the product usage sessions back the demand signals",
   "join_state": "MISSING",
   "join_ref": "gap:service-slo-link",
   "join_evidence": "A service declares its monitors, SLO targets and dashboards under one contract key, so an impact question walks service to monitor to dashboard."
  },
  {
   "node": "medulla-finance",
   "class": "FinancialInstrument",
   "via": "the instruments price through the finance kernel on the core vocabulary",
   "join_state": "EXISTS",
   "join_ref": "J073",
   "join_evidence": "capability classes and connector superclasses both name core:FinancialInstrument on main"
  },
  {
   "node": "medulla-finance-market",
   "class": "Bar",
   "via": "the prices and the regime shifts are the bars and quotes",
   "join_state": "EXISTS",
   "join_ref": "J073",
   "join_evidence": "capability classes and connector superclasses both name core:FinancialInstrument on main"
  },
  {
   "node": "medulla-finance-quant",
   "class": "Portfolio",
   "via": "the quant kernels size and filter the allocation options",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-finance-quant: pricing, factor and optimizer kernels (specs/finance-primitives)",
   "join_evidence": "crates/medulla-finance-quant: pricing, factor and optimizer kernels (specs/finance-primitives)"
  },
  {
   "node": "medulla-quantum",
   "class": "QuantumProgram",
   "via": "the quantum optimiser proposes the allocation (proposal only; exact solver confirms)",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-quantum-*: deterministic planner, proposal only",
   "join_evidence": "crates/medulla-quantum-*: deterministic planner, proposal only"
  },
  {
   "node": "medulla-tsdb",
   "class": "TimeBucket",
   "via": "the rate path and the demand trend are time buckets as-of the quarter",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tsdb",
   "join_evidence": "crates/medulla-tsdb"
  },
  {
   "node": "medulla-mining",
   "class": "Cluster",
   "via": "the regime and drawdown episodes are clustered from the history",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-mining",
   "join_evidence": "crates/medulla-mining"
  },
  {
   "node": "medulla-federation",
   "class": "FederationPlan",
   "via": "one plan federates the books, the market feeds and the CRM signals",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-federation",
   "join_evidence": "crates/medulla-federation"
  },
  {
   "node": "medulla-virtual-graph",
   "class": "VirtualMapping",
   "via": "each source's authority is named so the board packet cites who stated what",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-virtual-graph",
   "join_evidence": "crates/medulla-virtual-graph"
  },
  {
   "node": "medulla-owl-reasoner",
   "class": "ClassAssertion",
   "via": "position, instrument and budget classes classify onto the finance vocabulary",
   "join_state": "EXISTS",
   "join_ref": "the core mappings on main (finance-v1)",
   "join_evidence": "the core mappings on main (finance-v1)"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every allocation keeps its mandate, its risk budget and its approval chain or the shape rejects it",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl",
   "join_evidence": "crates/medulla-shacl"
  },
  {
   "node": "medulla-decision-policy",
   "class": "HardConstraint",
   "via": "the mandate limits, the liquidity floor and the concentration caps are hard constraints",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-policy",
   "join_evidence": "crates/medulla-decision-policy"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "the allocation options are ranked under the uncertainty set",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank",
   "join_evidence": "crates/medulla-decision-rank"
  },
  {
   "node": "medulla-decision-outcomes",
   "class": "Outcome",
   "via": "the decision, its guards and its outcome are sealed for the next review",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-outcome-types",
   "join_evidence": "crates/medulla-decision-outcome-types"
  },
  {
   "node": "medulla-document",
   "class": "Document",
   "via": "the board packet and the prospectus are governed documents",
   "join_state": "EXISTS",
   "join_ref": "J071",
   "join_evidence": "capability classes and connector superclasses both name core:Document on main"
  },
  {
   "node": "paperless-ngx-mcp",
   "class": "PaperlessDocumentReference",
   "via": "the signed mandates are archived references",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  }
 ],
 "hop_count": 22,
 "checks": [
  {
   "layer": "SHACL",
   "what": "every allocation keeps mandate, risk budget and approval chain"
  },
  {
   "layer": "OWL",
   "what": "the finance vocabulary classifies positions, instruments and budgets into one queried graph"
  },
  {
   "layer": "statistical decision",
   "what": "allocation ranked under rate, price and demand uncertainty; quantum proposal confirmed by the exact solver"
  }
 ],
 "actions": [
  {
   "action": "set the allocation and the paydown schedule",
   "approval": "the board approves within the mandate; the CFO signs the schedule"
  },
  {
   "action": "seal the decision record with its outcome guards",
   "approval": "the risk officer accepts the guards"
  }
 ],
 "agents": [
  "market agent assembles the positions and the macro vintages",
  "quant agent sizes the options and runs the optimisers",
  "policy agent enforces the mandate constraints",
  "board agent packages the decision (human approval gate)"
 ],
 "missing": [
  "customer-commitment-link",
  "service-slo-link"
 ]
}
```

## UC-Q19 — The process is leaking: mine where the work really goes

**Role:** operations analyst · **Hops:** 22

> Our service and change processes keep missing their targets. Mine the event logs: where does the work really go, which steps deviate, and what do we change first?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `camunda-mcp` | BpmnDefinitions | the process models are the BPMN definitions with their lanes and gateways | EXISTS · J021 |
| 2 | `servicenow-api` | Incident | the incident and change records are the served-side events | EXISTS · J021 |
| 3 | `atlassian-agent` | Issue | the delivery work items carry the hand-offs | EXISTS · J003 |
| 4 | `plane-agent` | Cycle | the cycle history shows the planned versus actual flow | EXISTS · J003 |
| 5 | `kafka-mcp` | Topic | the event streams of the tools are the topics with their consumer groups | EXISTS · J052 |
| 6 | `sql-mcp` | DatabaseTable | the tool databases hold the audit tables the mining reads | MISSING · gap:code-data-link |
| 7 | `langfuse-agent` | Observation | the agent-side runs are the observations with their scores | MISSING · gap:service-slo-link |
| 8 | `data-science-mcp` | Dataset | the mined event log is assembled as a dataset with its splits | EXISTS · engine grounding |
| 9 | `grafana-mcp` | Panel | the process KPIs are the panels the changes must move | MISSING · gap:service-slo-link |
| 10 | `erpnext-agent` | DocumentLifecycleState | the back-office document states are the lifecycle states of the process | EXISTS · J021 |
| 11 | `medulla-mining` | ProcessDeviation | the conformance check deviates the log from the model step by step | EXISTS · engine grounding |
| 12 | `medulla-tsdb` | TimeBucket | the cycle times are time buckets as-of the release windows | EXISTS · engine grounding |
| 13 | `medulla-virtual-graph` | VirtualMapping | the tool databases are mapped in place; no data moves for the mining | EXISTS · engine grounding |
| 14 | `medulla-federation` | FederationPlan | one plan federates the log sources for the conformance query | EXISTS · engine grounding |
| 15 | `medulla-shacl` | NodeShape | every process step keeps its owner and its target or the shape flags the model | EXISTS · engine grounding |
| 16 | `medulla-document` | Document | the process documents and the deviation reports are governed documents | EXISTS · J071 |
| 17 | `medulla-decision-policy` | HardConstraint | the change window, the approval chain and the rollback plan are hard constraints | EXISTS · engine grounding |
| 18 | `medulla-decision-rank` | RankedOption | the change options are ranked by deviation mass and effort | EXISTS · engine grounding |
| 19 | `medulla-decision-outcomes` | Outcome | the change decision and its outcome are sealed | EXISTS · engine grounding |
| 20 | `mattermost-mcp` | Channel | the findings go to the process owners' channels | MISSING · gap:incident-timeline-link |
| 21 | `uptime-kuma-agent` | UptimeMonitor | the service availability the process must protect is the monitor state | EXISTS · J052 |
| 22 | `medulla-owl-reasoner` | ClassAssertion | the process, incident and work-item classes classify onto one vocabulary | EXISTS · engine grounding |

### Checks

- **SHACL** — every process step keeps its owner and its target
- **statistical decision** — change options ranked by deviation mass and effort

### Actions (each with its approval step)

1. change the worst-deviating steps first — *approval:* the process owner accepts the change list; the service owner co-signs
2. re-run the conformance check after the change window — *approval:* the analyst files the sealed outcome

### Agent graph

1. log agent assembles the event log from the streams and the tables
2. mining agent runs the conformance and deviation analysis
3. change agent ranks and routes the fixes (human approval gate)

### Missing joins this question exposes

- `code-data-link` → proposed SCION-CODE-DATA-R001 (SCION-scion-sdk): code-to-data link
- `service-slo-link` → proposed SCION-SERVICE-SLO-R001 (SCION-scion-sdk): service-to-SLO link
- `incident-timeline-link` → proposed SCION-INCIDENT-TIMELINE-R001 (SCION-scion-sdk): incident-to-timeline link

```json
{
 "id": "UC-Q19",
 "title": "The process is leaking: mine where the work really goes",
 "role": "operations analyst",
 "showcase": null,
 "question": "Our service and change processes keep missing their targets. Mine the event logs: where does the work really go, which steps deviate, and what do we change first?",
 "hops": [
  {
   "node": "camunda-mcp",
   "class": "BpmnDefinitions",
   "via": "the process models are the BPMN definitions with their lanes and gateways",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "servicenow-api",
   "class": "Incident",
   "via": "the incident and change records are the served-side events",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "atlassian-agent",
   "class": "Issue",
   "via": "the delivery work items carry the hand-offs",
   "join_state": "EXISTS",
   "join_ref": "J003",
   "join_evidence": "source_meta ontology_class hints on main declare Issue"
  },
  {
   "node": "plane-agent",
   "class": "Cycle",
   "via": "the cycle history shows the planned versus actual flow",
   "join_state": "EXISTS",
   "join_ref": "J003",
   "join_evidence": "source_meta ontology_class hints on main declare Issue"
  },
  {
   "node": "kafka-mcp",
   "class": "Topic",
   "via": "the event streams of the tools are the topics with their consumer groups",
   "join_state": "EXISTS",
   "join_ref": "J052",
   "join_evidence": "connector ontology packs subClassOf core:Server (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "sql-mcp",
   "class": "DatabaseTable",
   "via": "the tool databases hold the audit tables the mining reads",
   "join_state": "MISSING",
   "join_ref": "gap:code-data-link",
   "join_evidence": "An indexed code entity links the database tables, topics and document collections it reads and writes under one contract key, extending the repository bridge to data."
  },
  {
   "node": "langfuse-agent",
   "class": "Observation",
   "via": "the agent-side runs are the observations with their scores",
   "join_state": "MISSING",
   "join_ref": "gap:service-slo-link",
   "join_evidence": "A service declares its monitors, SLO targets and dashboards under one contract key, so an impact question walks service to monitor to dashboard."
  },
  {
   "node": "data-science-mcp",
   "class": "Dataset",
   "via": "the mined event log is assembled as a dataset with its splits",
   "join_state": "EXISTS",
   "join_ref": "the experiment workload is engine-side; the connector serves datasets",
   "join_evidence": "the experiment workload is engine-side; the connector serves datasets"
  },
  {
   "node": "grafana-mcp",
   "class": "Panel",
   "via": "the process KPIs are the panels the changes must move",
   "join_state": "MISSING",
   "join_ref": "gap:service-slo-link",
   "join_evidence": "A service declares its monitors, SLO targets and dashboards under one contract key, so an impact question walks service to monitor to dashboard."
  },
  {
   "node": "erpnext-agent",
   "class": "DocumentLifecycleState",
   "via": "the back-office document states are the lifecycle states of the process",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "medulla-mining",
   "class": "ProcessDeviation",
   "via": "the conformance check deviates the log from the model step by step",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-mining: process deviations (ontology process_intelligence-v1)",
   "join_evidence": "crates/medulla-mining: process deviations (ontology process_intelligence-v1)"
  },
  {
   "node": "medulla-tsdb",
   "class": "TimeBucket",
   "via": "the cycle times are time buckets as-of the release windows",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tsdb",
   "join_evidence": "crates/medulla-tsdb"
  },
  {
   "node": "medulla-virtual-graph",
   "class": "VirtualMapping",
   "via": "the tool databases are mapped in place; no data moves for the mining",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-virtual-graph",
   "join_evidence": "crates/medulla-virtual-graph"
  },
  {
   "node": "medulla-federation",
   "class": "FederationPlan",
   "via": "one plan federates the log sources for the conformance query",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-federation",
   "join_evidence": "crates/medulla-federation"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every process step keeps its owner and its target or the shape flags the model",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl",
   "join_evidence": "crates/medulla-shacl"
  },
  {
   "node": "medulla-document",
   "class": "Document",
   "via": "the process documents and the deviation reports are governed documents",
   "join_state": "EXISTS",
   "join_ref": "J071",
   "join_evidence": "capability classes and connector superclasses both name core:Document on main"
  },
  {
   "node": "medulla-decision-policy",
   "class": "HardConstraint",
   "via": "the change window, the approval chain and the rollback plan are hard constraints",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-policy",
   "join_evidence": "crates/medulla-decision-policy"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "the change options are ranked by deviation mass and effort",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank",
   "join_evidence": "crates/medulla-decision-rank"
  },
  {
   "node": "medulla-decision-outcomes",
   "class": "Outcome",
   "via": "the change decision and its outcome are sealed",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-outcome-types",
   "join_evidence": "crates/medulla-decision-outcome-types"
  },
  {
   "node": "mattermost-mcp",
   "class": "Channel",
   "via": "the findings go to the process owners' channels",
   "join_state": "MISSING",
   "join_ref": "gap:incident-timeline-link",
   "join_evidence": "An incident or change record links the notification channels and the outreach surfaces that carry its timeline under one contract key."
  },
  {
   "node": "uptime-kuma-agent",
   "class": "UptimeMonitor",
   "via": "the service availability the process must protect is the monitor state",
   "join_state": "EXISTS",
   "join_ref": "J052",
   "join_evidence": "connector ontology packs subClassOf core:Server (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "medulla-owl-reasoner",
   "class": "ClassAssertion",
   "via": "the process, incident and work-item classes classify onto one vocabulary",
   "join_state": "EXISTS",
   "join_ref": "the core mappings on main",
   "join_evidence": "the core mappings on main"
  }
 ],
 "hop_count": 22,
 "checks": [
  {
   "layer": "SHACL",
   "what": "every process step keeps its owner and its target"
  },
  {
   "layer": "statistical decision",
   "what": "change options ranked by deviation mass and effort"
  }
 ],
 "actions": [
  {
   "action": "change the worst-deviating steps first",
   "approval": "the process owner accepts the change list; the service owner co-signs"
  },
  {
   "action": "re-run the conformance check after the change window",
   "approval": "the analyst files the sealed outcome"
  }
 ],
 "agents": [
  "log agent assembles the event log from the streams and the tables",
  "mining agent runs the conformance and deviation analysis",
  "change agent ranks and routes the fixes (human approval gate)"
 ],
 "missing": [
  "code-data-link",
  "service-slo-link",
  "incident-timeline-link"
 ]
}
```

## UC-Q20 — One change, every consequence: ship it or revert it

**Role:** platform architect · **Hops:** 32

> A platform change touched the build, the deploy path and a governing specification. Walk it from the commit to the sealed verdict: ship, stage or revert — and prove the specs, the proofs and the post-deploy state agree.

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `github-agent` | PullRequest | the change starts as a pull request with its commits | EXISTS · J003 |
| 2 | `gitlab-api` | MergeRequest | the mirrored merge request carries the pipeline checks | EXISTS · J003 |
| 3 | `repository-manager` | GitRepository | the checked-out repository is the GitRepository with its worktrees | EXISTS · J003 |
| 4 | `dockerhub-api` | ContainerImage | the built image is published with its access tokens and vulnerabilities | EXISTS · J017 |
| 5 | `lgtm-mcp` | Alert | the analysis gate reports its alerts on the changed files | MISSING · gap:secret-repo-reference |
| 6 | `medulla-repository-index` | CodeEntity | the changed symbols are indexed code entities of the repository | INFERRABLE · J083 |
| 7 | `medulla-repository-ingest` | IngestEnvelope | the index commits entities and bridge edges in one scoped envelope | EXISTS · engine grounding |
| 8 | `medulla-sdlc` | ControlGate | the change verdict is a ControlGate verdict of the lifecycle | EXISTS · engine grounding |
| 9 | `medulla-prover` | Claim | the migration claim is justified by the prover | EXISTS · engine grounding |
| 10 | `lean-mcp` | Theorem | the theorem is checked with lean_check; the engine never spawns the toolchain | EXISTS · engine grounding |
| 11 | `aris-mcp` | EpcBusinessRule | the process rule the change touches is an EPC business rule | EXISTS · J021 |
| 12 | `leanix-agent` | FactSheet | the affected application's fact sheet carries its dependencies | MISSING · gap:process-instance-link |
| 13 | `egeria-mcp` | GovernanceRule | the metadata governance rule behind the spec is the GovernanceRule | EXISTS · engine grounding |
| 14 | `plane-agent` | Issue | the delivery work items of the change are plane Issues | EXISTS · J003 |
| 15 | `atlassian-agent` | ConfluencePage | the runbook and the decision record are ConfluencePages | MISSING · gap:customer-commitment-link |
| 16 | `servicenow-api` | Change | the change record on the CMDB application is the served-side anchor | EXISTS · J021 |
| 17 | `mattermost-mcp` | Channel | the timeline is posted to the response channels | MISSING · gap:incident-timeline-link |
| 18 | `uptime-kuma-agent` | UptimeMonitor | the post-deploy monitors show whether the services stayed up | EXISTS · J052 |
| 19 | `grafana-mcp` | Panel | the platform metrics panels show the deploy effect | MISSING · gap:service-slo-link |
| 20 | `langfuse-agent` | Generation | the agent-run behaviour on the new version is the observation set | MISSING · gap:service-slo-link |
| 21 | `salesforce-agent` | Contract | the customer contracts at risk are the Contract records | MISSING · gap:customer-commitment-link |
| 22 | `medulla-document` | Document | the governing specification is a governed document the claims cite | EXISTS · J071 |
| 23 | `medulla-shacl` | NodeShape | the spec rows, the code entities and the change record must agree or the shape rejects the verdict | EXISTS · engine grounding |
| 24 | `medulla-shex` | ShapeExpression | the source boundaries conform to their shape expressions before the verdict trusts them | EXISTS · engine grounding |
| 25 | `medulla-owl-reasoner` | ClassAssertion | the code, spec, process and service classes classify onto one vocabulary | EXISTS · engine grounding |
| 26 | `medulla-federation` | FederationPlan | one plan federates the repo graphs, the CMDB and the monitors | EXISTS · engine grounding |
| 27 | `medulla-virtual-graph` | VirtualMapping | each source's authority is named so the verdict cites who stated what | EXISTS · engine grounding |
| 28 | `medulla-tsdb` | TimeBucket | the lead time and the deploy history are time buckets as-of the change | EXISTS · engine grounding |
| 29 | `medulla-mining` | ProcessDeviation | the change deviates from the declared lifecycle or it does not | EXISTS · engine grounding |
| 30 | `medulla-decision-rank` | RankedOption | ship, stage or revert: the options are ranked | EXISTS · engine grounding |
| 31 | `medulla-decision-policy` | HardConstraint | the deploy window, the approval chain and the rollback plan are hard constraints | EXISTS · engine grounding |
| 32 | `medulla-decision-outcomes` | Outcome | the verdict and its outcome guards are sealed | EXISTS · engine grounding |

### Checks

- **Lean** — the migration claim is proved through lean_check; the toolchain never runs inside the engine
- **SHACL** — spec rows, code entities and the change record must agree
- **OWL** — the code, spec, process and service classes classify onto one vocabulary via the repository bridge
- **statistical decision** — ship, stage or revert ranked under deploy risk

### Actions (each with its approval step)

1. ship, stage or revert through the control gate — *approval:* the change owner decides; the platform architect co-signs; the service owner of each affected CMDB application is notified
2. seal the verdict and the outcome record — *approval:* the quality officer accepts the sealed record

### Agent graph

1. change agent walks the commit to the bridge
2. proof agent checks the migration claim (lean_check transport)
3. verdict agent ranks the options under the constraints (human approval gate)
4. record agent seals the outcome (human approval gate)

### Missing joins this question exposes

- `secret-repo-reference` → proposed SCION-SECRET-REPO-REFERENCE-R001 (SCION-scion-sdk): secret-to-repository reference
- `process-instance-link` → proposed SCION-PROCESS-INSTANCE-R001 (SCION-scion-sdk): process-to-instance link
- `incident-timeline-link` → proposed SCION-INCIDENT-TIMELINE-R001 (SCION-scion-sdk): incident-to-timeline link
- `service-slo-link` → proposed SCION-SERVICE-SLO-R001 (SCION-scion-sdk): service-to-SLO link
- `customer-commitment-link` → proposed SCION-CUSTOMER-COMMITMENT-R001 (SCION-scion-sdk): commitment-to-service link

```json
{
 "id": "UC-Q20",
 "title": "One change, every consequence: ship it or revert it",
 "role": "platform architect",
 "showcase": null,
 "question": "A platform change touched the build, the deploy path and a governing specification. Walk it from the commit to the sealed verdict: ship, stage or revert \u2014 and prove the specs, the proofs and the post-deploy state agree.",
 "hops": [
  {
   "node": "github-agent",
   "class": "PullRequest",
   "via": "the change starts as a pull request with its commits",
   "join_state": "EXISTS",
   "join_ref": "J003",
   "join_evidence": "source_meta ontology_class hints on main declare Issue"
  },
  {
   "node": "gitlab-api",
   "class": "MergeRequest",
   "via": "the mirrored merge request carries the pipeline checks",
   "join_state": "EXISTS",
   "join_ref": "J003",
   "join_evidence": "source_meta ontology_class hints on main declare Issue"
  },
  {
   "node": "repository-manager",
   "class": "GitRepository",
   "via": "the checked-out repository is the GitRepository with its worktrees",
   "join_state": "EXISTS",
   "join_ref": "J003",
   "join_evidence": "source_meta ontology_class hints on main declare Issue"
  },
  {
   "node": "dockerhub-api",
   "class": "ContainerImage",
   "via": "the built image is published with its access tokens and vulnerabilities",
   "join_state": "EXISTS",
   "join_ref": "J017",
   "join_evidence": "connector ontology packs subClassOf core:Credential (hr-v1); mapping exists on main"
  },
  {
   "node": "lgtm-mcp",
   "class": "Alert",
   "via": "the analysis gate reports its alerts on the changed files",
   "join_state": "MISSING",
   "join_ref": "gap:secret-repo-reference",
   "join_evidence": "One contract key links a code repository to the secret-store entry that holds its deploy credentials and to the scan findings raised on it, so a leak query walks repository to secret to scan in one graph."
  },
  {
   "node": "medulla-repository-index",
   "class": "CodeEntity",
   "via": "the changed symbols are indexed code entities of the repository",
   "join_state": "INFERRABLE",
   "join_ref": "J083",
   "join_evidence": "repository hydration links indexed entities into the specification bridge: nine typed relations (governsSpecification, specifiedBy, testedBy, releasedIn, ownedByService ...) committed in one envelope (medulla specs/repository-index-and-ingestion MEDULLA-REPO-INGEST-R009/R009.2); enrichment links routes and IaC resources to their owning service (MEDULLA-REPO-INGEST-R602.3)"
  },
  {
   "node": "medulla-repository-ingest",
   "class": "IngestEnvelope",
   "via": "the index commits entities and bridge edges in one scoped envelope",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-h-ingest-repository (specs/repository-index-and-ingestion MEDULLA-REPO-INGEST-R006..R009)",
   "join_evidence": "crates/medulla-h-ingest-repository (specs/repository-index-and-ingestion MEDULLA-REPO-INGEST-R006..R009)"
  },
  {
   "node": "medulla-sdlc",
   "class": "ControlGate",
   "via": "the change verdict is a ControlGate verdict of the lifecycle",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-sdlc; ontology sdlc_lifecycle-v1",
   "join_evidence": "crates/medulla-sdlc; ontology sdlc_lifecycle-v1"
  },
  {
   "node": "medulla-prover",
   "class": "Claim",
   "via": "the migration claim is justified by the prover",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-prover (specs/lean-justification-engine)",
   "join_evidence": "crates/medulla-prover (specs/lean-justification-engine)"
  },
  {
   "node": "lean-mcp",
   "class": "Theorem",
   "via": "the theorem is checked with lean_check; the engine never spawns the toolchain",
   "join_state": "EXISTS",
   "join_ref": "specs/lean-justification-engine MEDULLA-LEAN-JUSTIFICATION-R001 (CONN-LEAN-MCP-R001)",
   "join_evidence": "specs/lean-justification-engine MEDULLA-LEAN-JUSTIFICATION-R001 (CONN-LEAN-MCP-R001)"
  },
  {
   "node": "aris-mcp",
   "class": "EpcBusinessRule",
   "via": "the process rule the change touches is an EPC business rule",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "leanix-agent",
   "class": "FactSheet",
   "via": "the affected application's fact sheet carries its dependencies",
   "join_state": "MISSING",
   "join_ref": "gap:process-instance-link",
   "join_evidence": "A process model links its running instances, the calendar load behind them and the application fact sheets they depend on under one contract key."
  },
  {
   "node": "egeria-mcp",
   "class": "GovernanceRule",
   "via": "the metadata governance rule behind the spec is the GovernanceRule",
   "join_state": "EXISTS",
   "join_ref": "the catalog assets and rules are served by the metadata connector",
   "join_evidence": "the catalog assets and rules are served by the metadata connector"
  },
  {
   "node": "plane-agent",
   "class": "Issue",
   "via": "the delivery work items of the change are plane Issues",
   "join_state": "EXISTS",
   "join_ref": "J003",
   "join_evidence": "source_meta ontology_class hints on main declare Issue"
  },
  {
   "node": "atlassian-agent",
   "class": "ConfluencePage",
   "via": "the runbook and the decision record are ConfluencePages",
   "join_state": "MISSING",
   "join_ref": "gap:customer-commitment-link",
   "join_evidence": "A contract, SLA or opportunity links the services and changes that can breach it under one contract key."
  },
  {
   "node": "servicenow-api",
   "class": "Change",
   "via": "the change record on the CMDB application is the served-side anchor",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "mattermost-mcp",
   "class": "Channel",
   "via": "the timeline is posted to the response channels",
   "join_state": "MISSING",
   "join_ref": "gap:incident-timeline-link",
   "join_evidence": "An incident or change record links the notification channels and the outreach surfaces that carry its timeline under one contract key."
  },
  {
   "node": "uptime-kuma-agent",
   "class": "UptimeMonitor",
   "via": "the post-deploy monitors show whether the services stayed up",
   "join_state": "EXISTS",
   "join_ref": "J052",
   "join_evidence": "connector ontology packs subClassOf core:Server (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "grafana-mcp",
   "class": "Panel",
   "via": "the platform metrics panels show the deploy effect",
   "join_state": "MISSING",
   "join_ref": "gap:service-slo-link",
   "join_evidence": "A service declares its monitors, SLO targets and dashboards under one contract key, so an impact question walks service to monitor to dashboard."
  },
  {
   "node": "langfuse-agent",
   "class": "Generation",
   "via": "the agent-run behaviour on the new version is the observation set",
   "join_state": "MISSING",
   "join_ref": "gap:service-slo-link",
   "join_evidence": "A service declares its monitors, SLO targets and dashboards under one contract key, so an impact question walks service to monitor to dashboard."
  },
  {
   "node": "salesforce-agent",
   "class": "Contract",
   "via": "the customer contracts at risk are the Contract records",
   "join_state": "MISSING",
   "join_ref": "gap:customer-commitment-link",
   "join_evidence": "A contract, SLA or opportunity links the services and changes that can breach it under one contract key."
  },
  {
   "node": "medulla-document",
   "class": "Document",
   "via": "the governing specification is a governed document the claims cite",
   "join_state": "EXISTS",
   "join_ref": "J071",
   "join_evidence": "capability classes and connector superclasses both name core:Document on main"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "the spec rows, the code entities and the change record must agree or the shape rejects the verdict",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl",
   "join_evidence": "crates/medulla-shacl"
  },
  {
   "node": "medulla-shex",
   "class": "ShapeExpression",
   "via": "the source boundaries conform to their shape expressions before the verdict trusts them",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shex: Method::ShexValidate",
   "join_evidence": "crates/medulla-shex: Method::ShexValidate"
  },
  {
   "node": "medulla-owl-reasoner",
   "class": "ClassAssertion",
   "via": "the code, spec, process and service classes classify onto one vocabulary",
   "join_state": "EXISTS",
   "join_ref": "the core mappings on main",
   "join_evidence": "the core mappings on main"
  },
  {
   "node": "medulla-federation",
   "class": "FederationPlan",
   "via": "one plan federates the repo graphs, the CMDB and the monitors",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-federation",
   "join_evidence": "crates/medulla-federation"
  },
  {
   "node": "medulla-virtual-graph",
   "class": "VirtualMapping",
   "via": "each source's authority is named so the verdict cites who stated what",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-virtual-graph",
   "join_evidence": "crates/medulla-virtual-graph"
  },
  {
   "node": "medulla-tsdb",
   "class": "TimeBucket",
   "via": "the lead time and the deploy history are time buckets as-of the change",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tsdb",
   "join_evidence": "crates/medulla-tsdb"
  },
  {
   "node": "medulla-mining",
   "class": "ProcessDeviation",
   "via": "the change deviates from the declared lifecycle or it does not",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-mining",
   "join_evidence": "crates/medulla-mining"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "ship, stage or revert: the options are ranked",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank",
   "join_evidence": "crates/medulla-decision-rank"
  },
  {
   "node": "medulla-decision-policy",
   "class": "HardConstraint",
   "via": "the deploy window, the approval chain and the rollback plan are hard constraints",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-policy",
   "join_evidence": "crates/medulla-decision-policy"
  },
  {
   "node": "medulla-decision-outcomes",
   "class": "Outcome",
   "via": "the verdict and its outcome guards are sealed",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-outcome-types",
   "join_evidence": "crates/medulla-decision-outcome-types"
  }
 ],
 "hop_count": 32,
 "checks": [
  {
   "layer": "Lean",
   "what": "the migration claim is proved through lean_check; the toolchain never runs inside the engine"
  },
  {
   "layer": "SHACL",
   "what": "spec rows, code entities and the change record must agree"
  },
  {
   "layer": "OWL",
   "what": "the code, spec, process and service classes classify onto one vocabulary via the repository bridge"
  },
  {
   "layer": "statistical decision",
   "what": "ship, stage or revert ranked under deploy risk"
  }
 ],
 "actions": [
  {
   "action": "ship, stage or revert through the control gate",
   "approval": "the change owner decides; the platform architect co-signs; the service owner of each affected CMDB application is notified"
  },
  {
   "action": "seal the verdict and the outcome record",
   "approval": "the quality officer accepts the sealed record"
  }
 ],
 "agents": [
  "change agent walks the commit to the bridge",
  "proof agent checks the migration claim (lean_check transport)",
  "verdict agent ranks the options under the constraints (human approval gate)",
  "record agent seals the outcome (human approval gate)"
 ],
 "missing": [
  "secret-repo-reference",
  "process-instance-link",
  "incident-timeline-link",
  "service-slo-link",
  "customer-commitment-link"
 ]
}
```
