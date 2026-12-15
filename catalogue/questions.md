# Use-case catalogue — questions

Cross-domain questions over the [universe](universe.json): every workspace connector and
every medulla native capability is a first-class hop. Each question chains 5 to 40 hops,
ends in a decision or an action, and marks every join **EXISTS** (a mapping is on main),
**INFERRABLE** (an OWL rule on main would derive it) or **MISSING** (the catalogue cannot ground it on an entry yet; the row and
delivery state live in [gap-rows.md](gap-rows.md) and the ledger).

The showcase questions (owner direction, 2026-12-11) are UC-Q1 to UC-Q9; UC-Q10 to
UC-Q20 extend the catalogue until every universe entry is exercised; UC-Q21 to UC-Q30
carry it across the fourteen catalogue domains — security, engineering, finance,
enterprise architecture/privacy, earth and safety, science/research, home and family,
making/hardware, land and cities, media, identity, data platforms, robotics, quantum
(see [coverage.md](coverage.md)). Every question carries its `domains` tags and a
competency-question form: the exact query an executable test runs against the fixture
graph built from the question's own hop chain, so spec rows can bind to it. Overlapping
connector sources are reviewed in [overlap.md](overlap.md); every missing data family
is re-expressed as an extension of an existing or queued connector first (see
[gap-rows.md](gap-rows.md)). Each question ends with a machine-readable metadata block
the coverage test re-validates.

**30 questions** — bands: 13 over 20 hops, 5 over 30 hops, showcase UC-Q9 at 39 hops (land development, full depth).

## UC-Q1 — Leaked deploy token: what can it reach, and close it

**Role:** security lead · **Showcase:** 1 · **Domains:** security, identity, enterprise-architecture-privacy · **Hops:** 21

> A deploy token was pushed to a public repository. What can it reach, who and what is exposed, which controls failed, and close it.

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `github-agent` | PullRequest | the leak is a commit comment on a public pull request; the token author is a Person of the Organization | EXISTS · J106 · waits on the engine property declaration |
| 2 | `openbao-mcp` | Credential | the same token is a credential under an OpenBao SecretMount for the deploying Service | EXISTS · J052 |
| 3 | `vaultwarden-mcp` | Credential | the credential is also held in a personal vault as a VaultwardenCardItem of an Organization | EXISTS · J052 |
| 4 | `keycloak-agent` | User | the token mints sessions for a Keycloak User inside a Realm | EXISTS · J102 |
| 5 | `okta-agent` | Group | the same user population is federated: both IdPs declare IdentityGroup and GroupRule | EXISTS · J026 |
| 6 | `container-manager-mcp` | Deployment | the token's scopes authorize workload pushes; the cluster runs the affected Deployments | EXISTS · J107 · waits on the engine property declaration |
| 7 | `portainer-agent` | Container | the platform inventory shows the same Containers on their Endpoints | EXISTS · J108 · waits on the engine property declaration |
| 8 | `caddy-mcp` | Route | the exposed hostnames are Caddy Routes to their Upstreams | EXISTS · J109 · waits on the engine property declaration |
| 9 | `cloudflare-mcp` | CloudflareOperation | edge DNS and proxy records for the same hostnames are Cloudflare operations | EXISTS · J109 · waits on the engine property declaration |
| 10 | `technitium-dns-mcp` | DnsRecord | the internal DNS zones resolve the same hostnames; a DnsAdminAccount may hold the token too | EXISTS · J109 · waits on the engine property declaration |
| 11 | `dockerhub-api` | AccessToken | the registry mirror of the token is an AccessToken publishing ContainerImages | EXISTS · J017 |
| 12 | `lgtm-mcp` | Alert | the secret scan raised an Alert on the DataSource for the repository | EXISTS · J106 · waits on the engine property declaration |
| 13 | `uptime-kuma-agent` | UptimeMonitor | the exposed services are the ones the UptimeMonitors watch; HeartbeatStat shows what stayed up | EXISTS · J115 · waits on the engine property declaration |
| 14 | `ciso-assistant-api` | Control | the failed controls are the secret-handling and access-review Controls of the Framework | EXISTS · J110 · waits on the engine property declaration |
| 15 | `onetrust-api` | DataSubject | the exposed dataset decides whether personal data of DataSubjects is in scope | EXISTS · J110 · waits on the engine property declaration |
| 16 | `servicenow-api` | Incident | the incident record opens a Change on the affected CmdbApplication | EXISTS · J111 · waits on the engine property declaration |
| 17 | `mattermost-mcp` | Channel | the incident timeline is posted to the response Channel of the Team | EXISTS · J111 · waits on the engine property declaration |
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
None remain: every join this question exposes is on main; the steps that wait on the engine property declaration carry that tag in the hop chain above.

### Competency question (executable form)

> Which joins carry the leaked-token reachability chain on main?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'EXISTS'; collect `join_ref`. Expected: 20 result(s). The machine-readable form is the `competency_question` block of the metadata below.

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
   "join_state": "EXISTS",
   "join_ref": "J106",
   "join_evidence": "secret-repo-reference contract SCION-SOURCE-INGEST-R926.14 on scion-sdk main @ 95d0ec4; emitters on main: github-agent @ 077199c (Repository; CONN-GITHUB-AGENT-CONNECTOR-CONTENT-R011; tests/test_secret_repo_link.py::test_repository_edge_mints_the_shared_key_through_the_contract), openbao-mcp @ d2d4eaa (SecretMount; CONN-OPENBAO-MCP-CONNECTOR-CONTENT-R007; tests/test_secret_repo_link.py::test_mount_edge_mints_the_shared_key_through_the_contract), lgtm-mcp @ cbd4cb1 (Alert; CONN-LGTM-MCP-CONNECTOR-CONTENT-R004); waits on the engine property declaration: medulla core @ c08fdc7 declares no securesRepository (the derived-property row is planned in the gap-ledger, M-10)"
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
   "join_state": "EXISTS",
   "join_ref": "J102",
   "join_evidence": "identity-alias-links contract SCION-SOURCE-INGEST-R926.13 on scion-sdk main @ 95d0ec4; emitters on main: keycloak-agent @ 4b8a4e6 (User; CONN-KEYCLOAK-AGENT-CONNECTOR-CONTENT-R006; tests/test_link_emission.py::test_a_user_mints_the_shared_person_key_through_the_contract), gramps-mcp @ cfa2180 (Person; CONN-GRAMPS-MCP-CONNECTOR-CONTENT-R006; tests/test_identity_alias_link.py::test_the_email_entry_alone_mints_the_case_folded_key); aliasOf is declared in medulla core (core-foundation-v1 and identity-links-v1), so the join carries no engine wait"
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
   "join_state": "EXISTS",
   "join_ref": "J107",
   "join_evidence": "workload-identity-link contract SCION-SOURCE-INGEST-R926.18 on scion-sdk main @ 95d0ec4; emitters on main: keycloak-agent @ 4b8a4e6 (Client; CONN-KEYCLOAK-AGENT-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_client_mints_the_shared_app_key_through_the_contract), portainer-agent @ 9d92a58 (Stack; CONN-PORTAINER-AGENT-CONNECTOR-CONTENT-R009; tests/test_link_emission.py::test_a_stack_references_the_shared_app_key_through_its_app_id_entry), okta-agent @ 60ba7ae (Application; CONN-OKTA-AGENT-CONNECTOR-CONTENT-R005); waits on the engine property declaration: medulla core @ c08fdc7 declares no protectedByApp (the derived-property row is planned in the gap-ledger, M-14)"
  },
  {
   "node": "portainer-agent",
   "class": "Container",
   "via": "the platform inventory shows the same Containers on their Endpoints",
   "join_state": "EXISTS",
   "join_ref": "J108",
   "join_evidence": "workload-inventory-link contract SCION-SOURCE-INGEST-R926.7 on scion-sdk main @ 95d0ec4; emitters on main: ansible-tower-mcp @ b90f5c2 (Host; CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_host_mints_the_shared_host_key_through_the_contract), home-assistant-agent @ 3aadadf (Device; CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008; tests/test_device_link_emission.py::test_a_device_with_a_hardware_address_carries_both_key_edges), portainer-agent @ 9d92a58, spark-mcp @ a16b94e, objectstore-mcp @ 3b1aa10, fan-manager @ 26782dd; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHost (the derived-property row is planned in the gap-ledger, M-3)"
  },
  {
   "node": "caddy-mcp",
   "class": "Route",
   "via": "the exposed hostnames are Caddy Routes to their Upstreams",
   "join_state": "EXISTS",
   "join_ref": "J109",
   "join_evidence": "network-edge-link contract SCION-SOURCE-INGEST-R926.10 on scion-sdk main @ 95d0ec4; emitters on main: caddy-mcp @ a58cdd7 (Upstream; CONN-CADDY-MCP-R003; tests/test_link_emission.py::test_an_upstream_source_record_mints_the_key_of_its_dial_host), cloudflare-mcp @ 5c7a149 (CloudflareOperation; CONN-CLOUDFLARE-MCP-R026; tests/test_link_emission.py::test_a_record_mints_the_shared_hostname_key_through_the_contract), adguard-home-agent @ a25584b, technitium-dns-mcp @ 8885b7a; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHostname (the derived-property row is planned in the gap-ledger, M-6)"
  },
  {
   "node": "cloudflare-mcp",
   "class": "CloudflareOperation",
   "via": "edge DNS and proxy records for the same hostnames are Cloudflare operations",
   "join_state": "EXISTS",
   "join_ref": "J109",
   "join_evidence": "network-edge-link contract SCION-SOURCE-INGEST-R926.10 on scion-sdk main @ 95d0ec4; emitters on main: caddy-mcp @ a58cdd7 (Upstream; CONN-CADDY-MCP-R003; tests/test_link_emission.py::test_an_upstream_source_record_mints_the_key_of_its_dial_host), cloudflare-mcp @ 5c7a149 (CloudflareOperation; CONN-CLOUDFLARE-MCP-R026; tests/test_link_emission.py::test_a_record_mints_the_shared_hostname_key_through_the_contract), adguard-home-agent @ a25584b, technitium-dns-mcp @ 8885b7a; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHostname (the derived-property row is planned in the gap-ledger, M-6)"
  },
  {
   "node": "technitium-dns-mcp",
   "class": "DnsRecord",
   "via": "the internal DNS zones resolve the same hostnames; a DnsAdminAccount may hold the token too",
   "join_state": "EXISTS",
   "join_ref": "J109",
   "join_evidence": "network-edge-link contract SCION-SOURCE-INGEST-R926.10 on scion-sdk main @ 95d0ec4; emitters on main: caddy-mcp @ a58cdd7 (Upstream; CONN-CADDY-MCP-R003; tests/test_link_emission.py::test_an_upstream_source_record_mints_the_key_of_its_dial_host), cloudflare-mcp @ 5c7a149 (CloudflareOperation; CONN-CLOUDFLARE-MCP-R026; tests/test_link_emission.py::test_a_record_mints_the_shared_hostname_key_through_the_contract), adguard-home-agent @ a25584b, technitium-dns-mcp @ 8885b7a; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHostname (the derived-property row is planned in the gap-ledger, M-6)"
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
   "join_state": "EXISTS",
   "join_ref": "J106",
   "join_evidence": "secret-repo-reference contract SCION-SOURCE-INGEST-R926.14 on scion-sdk main @ 95d0ec4; emitters on main: github-agent @ 077199c (Repository; CONN-GITHUB-AGENT-CONNECTOR-CONTENT-R011; tests/test_secret_repo_link.py::test_repository_edge_mints_the_shared_key_through_the_contract), openbao-mcp @ d2d4eaa (SecretMount; CONN-OPENBAO-MCP-CONNECTOR-CONTENT-R007; tests/test_secret_repo_link.py::test_mount_edge_mints_the_shared_key_through_the_contract), lgtm-mcp @ cbd4cb1 (Alert; CONN-LGTM-MCP-CONNECTOR-CONTENT-R004); waits on the engine property declaration: medulla core @ c08fdc7 declares no securesRepository (the derived-property row is planned in the gap-ledger, M-10)"
  },
  {
   "node": "uptime-kuma-agent",
   "class": "UptimeMonitor",
   "via": "the exposed services are the ones the UptimeMonitors watch; HeartbeatStat shows what stayed up",
   "join_state": "EXISTS",
   "join_ref": "J115",
   "join_evidence": "service-slo-link contract SCION-SOURCE-INGEST-R926.6 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), grafana-mcp @ 532ba24 (Dashboard; CONN-GRAFANA-MCP-R013; tests/test_service_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), langfuse-agent @ 64129c4, uptime-kuma-agent @ 0795a72, clarity-api @ cc565df, leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no observesService (the derived-property row is planned in the gap-ledger, M-2)"
  },
  {
   "node": "ciso-assistant-api",
   "class": "Control",
   "via": "the failed controls are the secret-handling and access-review Controls of the Framework",
   "join_state": "EXISTS",
   "join_ref": "J110",
   "join_evidence": "control-evidence-link contract SCION-SOURCE-INGEST-R926.12 on scion-sdk main @ 95d0ec4; emitters on main: ciso-assistant-api @ e19cb57 (compliance_assessment; CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_an_assessment_carries_its_framework_slug_and_reference), servicenow-api @ 611fc77 (Incident; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_an_incident_references_the_control_it_evidences); waits on the engine property declaration: medulla core @ c08fdc7 declares no evidencesControl (the derived-property row is planned in the gap-ledger, M-8)"
  },
  {
   "node": "onetrust-api",
   "class": "DataSubject",
   "via": "the exposed dataset decides whether personal data of DataSubjects is in scope",
   "join_state": "EXISTS",
   "join_ref": "J110",
   "join_evidence": "control-evidence-link contract SCION-SOURCE-INGEST-R926.12 on scion-sdk main @ 95d0ec4; emitters on main: ciso-assistant-api @ e19cb57 (compliance_assessment; CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_an_assessment_carries_its_framework_slug_and_reference), servicenow-api @ 611fc77 (Incident; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_an_incident_references_the_control_it_evidences); waits on the engine property declaration: medulla core @ c08fdc7 declares no evidencesControl (the derived-property row is planned in the gap-ledger, M-8)"
  },
  {
   "node": "servicenow-api",
   "class": "Incident",
   "via": "the incident record opens a Change on the affected CmdbApplication",
   "join_state": "EXISTS",
   "join_ref": "J111",
   "join_evidence": "incident-timeline-link contract SCION-SOURCE-INGEST-R926.5 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (Incident, ChangeRequest; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_incidents_and_changes_share_the_number_key_nodes), mattermost-mcp @ e600521 (Channel; CONN-MATTERMOST-MCP-CONNECTOR-CONTENT-R004; tests/test_link_emission.py::test_a_channel_references_the_shared_incident_and_change_key_nodes), listmonk-api @ c7155fa; waits on the engine property declaration: medulla core @ c08fdc7 declares no timelineChannel (the derived-property row is planned in the gap-ledger, M-1)"
  },
  {
   "node": "mattermost-mcp",
   "class": "Channel",
   "via": "the incident timeline is posted to the response Channel of the Team",
   "join_state": "EXISTS",
   "join_ref": "J111",
   "join_evidence": "incident-timeline-link contract SCION-SOURCE-INGEST-R926.5 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (Incident, ChangeRequest; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_incidents_and_changes_share_the_number_key_nodes), mattermost-mcp @ e600521 (Channel; CONN-MATTERMOST-MCP-CONNECTOR-CONTENT-R004; tests/test_link_emission.py::test_a_channel_references_the_shared_incident_and_change_key_nodes), listmonk-api @ c7155fa; waits on the engine property declaration: medulla core @ c08fdc7 declares no timelineChannel (the derived-property row is planned in the gap-ledger, M-1)"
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
 "missing": [],
 "domains": [
  "security",
  "identity",
  "enterprise-architecture-privacy"
 ],
 "competency_question": {
  "id": "CQ-UC-Q1",
  "question": "Which joins carry the leaked-token reachability chain on main?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "EXISTS"
    }
   ],
   "collect": "join_ref"
  },
  "expected": [
   "J106",
   "J052",
   "J052",
   "J102",
   "J026",
   "J107",
   "J108",
   "J109",
   "J109",
   "J109",
   "J017",
   "J106",
   "J115",
   "J110",
   "J110",
   "J111",
   "J111",
   "crates/medulla-shacl: Method::ShaclValidate and the commit-write guard (docs/capabilities.md)",
   "crates/medulla-prover: Method::JustifyClaim with the lean-mcp client adapter (specs/lean-justification-engine)",
   "crates/medulla-decision-outcome-types: outcomes, guards and trust marks (specs/decision-engine)"
  ]
 }
}
```

## UC-Q2 — Which customer commitments does this merge request put at risk

**Role:** engineering manager · **Showcase:** 2 · **Domains:** engineering, finance · **Hops:** 22

> Which customer commitments does this merge request put at risk before it ships?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `gitlab-api` | MergeRequest | the change under review is a MergeRequest of a Project | EXISTS · J003 |
| 2 | `github-agent` | PullRequest | the mirrored change and its checks are PullRequests with CheckRuns | EXISTS · J003 |
| 3 | `medulla-repository-index` | CodeEntity | the changed symbols are indexed code entities of the repository | INFERRABLE · J083 |
| 4 | `medulla-repository-ingest` | IngestEnvelope | the index envelope commits the entities and the bridge edges in one scoped write | EXISTS · engine grounding |
| 5 | `sql-mcp` | DatabaseTable | the changed symbols read and write the tables of the service schemas | EXISTS · J113 · waits on the engine property declaration |
| 6 | `kafka-mcp` | Topic | the changed code also produces to the topics whose CdcConnector carries table changes | MISSING · gap:cdc-table-link |
| 7 | `documentdb-mcp` | Document | document-store collections touched by the change are served by a DatabaseServer | EXISTS · J052 |
| 8 | `lgtm-mcp` | Alert | the static analysis gate reports Alerts and Traces for the changed files | EXISTS · J106 · waits on the engine property declaration |
| 9 | `langfuse-agent` | Generation | the runtime behaviour of the touched services is observed as Generations and Scores | EXISTS · J115 · waits on the engine property declaration |
| 10 | `uptime-kuma-agent` | UptimeMonitor | the SLO monitors of the touched services are UptimeMonitors with StatusPages | EXISTS · J115 · waits on the engine property declaration |
| 11 | `medulla-federation` | FederationPlan | the impact query federates over the code, data and service graphs | EXISTS · engine grounding |
| 12 | `salesforce-agent` | Contract | the accounts with contracted SLAs are the Contract and Account records | EXISTS · J112 |
| 13 | `twenty-mcp` | Opportunity | open opportunities of the same accounts carry the commercial weight | EXISTS · J112 |
| 14 | `servicenow-api` | Change | the open escalations and change records of the services are CmdbApplication changes | EXISTS · J021 |
| 15 | `atlassian-agent` | ConfluencePage | the support runbooks and commitment pages are ConfluencePages with Comments | EXISTS · J112 |
| 16 | `plane-agent` | Issue | the delivery work items of the release cycle are plane Issues in a Cycle | EXISTS · J003 |
| 17 | `mattermost-mcp` | Channel | the account owners are notified in the response channels | EXISTS · J111 · waits on the engine property declaration |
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

- `cdc-table-link` → SCION-CDC-TABLE-R001 filed in scion-sdk (3a7edf06); the join waits on kafka-mcp: the table side emits on main, the stream side never landed

### Competency question (executable form)

> Which nodes does the merge-request risk walk mark MISSING, and what do they gate?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'MISSING'; collect `node`. Expected: 1 result(s). The machine-readable form is the `competency_question` block of the metadata below.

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
   "join_state": "EXISTS",
   "join_ref": "J113",
   "join_evidence": "code-data-link contract SCION-SOURCE-INGEST-R926.9 on scion-sdk main @ 95d0ec4; emitters on main: sql-mcp @ c42ec95 (DatabaseTable; CONN-SQL-MCP-CONNECTOR-CONTENT-R009; tests/test_link_emission.py::test_a_table_carries_the_normalized_key_of_each_contract), vector-mcp @ 0eee79d (VectorCollection; CONN-VECTOR-MCP-CONNECTOR-CONTENT-R003; tests/test_link_emission.py::test_a_collection_carries_the_normalized_key_of_its_store_and_name); waits on the engine property declaration: medulla core @ c08fdc7 declares no readsData (only readsDataset for transformation runs; the derived-property row is planned in the gap-ledger, M-5)"
  },
  {
   "node": "kafka-mcp",
   "class": "Topic",
   "via": "the changed code also produces to the topics whose CdcConnector carries table changes",
   "join_state": "MISSING",
   "join_ref": "gap:cdc-table-link",
   "join_evidence": "No contract key links a database table to the change-data-capture topics carrying its changes; UC-Q2 needs the table-to-stream walk."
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
   "join_state": "EXISTS",
   "join_ref": "J106",
   "join_evidence": "secret-repo-reference contract SCION-SOURCE-INGEST-R926.14 on scion-sdk main @ 95d0ec4; emitters on main: github-agent @ 077199c (Repository; CONN-GITHUB-AGENT-CONNECTOR-CONTENT-R011; tests/test_secret_repo_link.py::test_repository_edge_mints_the_shared_key_through_the_contract), openbao-mcp @ d2d4eaa (SecretMount; CONN-OPENBAO-MCP-CONNECTOR-CONTENT-R007; tests/test_secret_repo_link.py::test_mount_edge_mints_the_shared_key_through_the_contract), lgtm-mcp @ cbd4cb1 (Alert; CONN-LGTM-MCP-CONNECTOR-CONTENT-R004); waits on the engine property declaration: medulla core @ c08fdc7 declares no securesRepository (the derived-property row is planned in the gap-ledger, M-10)"
  },
  {
   "node": "langfuse-agent",
   "class": "Generation",
   "via": "the runtime behaviour of the touched services is observed as Generations and Scores",
   "join_state": "EXISTS",
   "join_ref": "J115",
   "join_evidence": "service-slo-link contract SCION-SOURCE-INGEST-R926.6 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), grafana-mcp @ 532ba24 (Dashboard; CONN-GRAFANA-MCP-R013; tests/test_service_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), langfuse-agent @ 64129c4, uptime-kuma-agent @ 0795a72, clarity-api @ cc565df, leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no observesService (the derived-property row is planned in the gap-ledger, M-2)"
  },
  {
   "node": "uptime-kuma-agent",
   "class": "UptimeMonitor",
   "via": "the SLO monitors of the touched services are UptimeMonitors with StatusPages",
   "join_state": "EXISTS",
   "join_ref": "J115",
   "join_evidence": "service-slo-link contract SCION-SOURCE-INGEST-R926.6 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), grafana-mcp @ 532ba24 (Dashboard; CONN-GRAFANA-MCP-R013; tests/test_service_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), langfuse-agent @ 64129c4, uptime-kuma-agent @ 0795a72, clarity-api @ cc565df, leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no observesService (the derived-property row is planned in the gap-ledger, M-2)"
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
   "join_state": "EXISTS",
   "join_ref": "J112",
   "join_evidence": "customer-commitment-link contract SCION-SOURCE-INGEST-R926.8 on scion-sdk main @ 95d0ec4; emitters on main: twenty-mcp @ a248ba6 (Company; CONN-TWENTY-MCP-R003; tests/test_commitment_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), leanix-agent @ 0d74cf2; coversService is declared in medulla core (commercial-v1), so the join carries no engine wait"
  },
  {
   "node": "twenty-mcp",
   "class": "Opportunity",
   "via": "open opportunities of the same accounts carry the commercial weight",
   "join_state": "EXISTS",
   "join_ref": "J112",
   "join_evidence": "customer-commitment-link contract SCION-SOURCE-INGEST-R926.8 on scion-sdk main @ 95d0ec4; emitters on main: twenty-mcp @ a248ba6 (Company; CONN-TWENTY-MCP-R003; tests/test_commitment_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), leanix-agent @ 0d74cf2; coversService is declared in medulla core (commercial-v1), so the join carries no engine wait"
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
   "join_state": "EXISTS",
   "join_ref": "J112",
   "join_evidence": "customer-commitment-link contract SCION-SOURCE-INGEST-R926.8 on scion-sdk main @ 95d0ec4; emitters on main: twenty-mcp @ a248ba6 (Company; CONN-TWENTY-MCP-R003; tests/test_commitment_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), leanix-agent @ 0d74cf2; coversService is declared in medulla core (commercial-v1), so the join carries no engine wait"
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
   "join_state": "EXISTS",
   "join_ref": "J111",
   "join_evidence": "incident-timeline-link contract SCION-SOURCE-INGEST-R926.5 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (Incident, ChangeRequest; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_incidents_and_changes_share_the_number_key_nodes), mattermost-mcp @ e600521 (Channel; CONN-MATTERMOST-MCP-CONNECTOR-CONTENT-R004; tests/test_link_emission.py::test_a_channel_references_the_shared_incident_and_change_key_nodes), listmonk-api @ c7155fa; waits on the engine property declaration: medulla core @ c08fdc7 declares no timelineChannel (the derived-property row is planned in the gap-ledger, M-1)"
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
  "cdc-table-link"
 ],
 "domains": [
  "engineering",
  "finance"
 ],
 "competency_question": {
  "id": "CQ-UC-Q2",
  "question": "Which nodes does the merge-request risk walk mark MISSING, and what do they gate?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "MISSING"
    }
   ],
   "collect": "node"
  },
  "expected": [
   "kafka-mcp"
  ]
 }
}
```

## UC-Q3 — Why did gross margin drop last quarter

**Role:** CFO · **Showcase:** 3 · **Domains:** finance · **Hops:** 21

> Why did gross margin drop last quarter — trace it to invoices, contracts, vendor price changes and project overruns, and fix what is wrong.

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `firefly-iii-mcp` | Transaction | the household and small-business ledger carries the transactions as LedgerTransactions | EXISTS · J031 |
| 2 | `erpnext-agent` | Invoice | the sales invoices are ERPNext documents with a DocumentLifecycle | EXISTS · J021 |
| 3 | `emerald-exchange` | Account | the market side of the books: accounts, positions and exchange candles | EXISTS · J004 |
| 4 | `medulla-finance` | LedgerTransaction | the finance kernel books both ledgers onto the same core vocabulary | EXISTS · J074 |
| 5 | `salesforce-agent` | Contract | the revenue contracts behind the invoices are Contracts of Accounts | EXISTS · J112 |
| 6 | `twenty-mcp` | CrmNote | the negotiation notes of the same accounts are CrmNotes (a Document) | EXISTS · J021 |
| 7 | `paperless-ngx-mcp` | PaperlessDocumentReference | the scanned invoices and statements live in the document archive | EXISTS · J021 |
| 8 | `stirlingpdf-agent` | PdfPipeline | the statement PDFs are parsed and normalized through the PDF pipeline | EXISTS · J005 |
| 9 | `medulla-document` | Document | the parsed invoices become governed document spans the queries cite | EXISTS · J071 |
| 10 | `clarity-api` | BehaviorInsight | the usage analytics explain demand-side drops behind the margin | EXISTS · J115 · waits on the engine property declaration |
| 11 | `plane-agent` | Issue | the project overruns are the delivery issues of the cycle | EXISTS · J003 |
| 12 | `microsoft-agent` | Calendar | the meeting and approval load behind the overruns is on the calendars | EXISTS · J116 · waits on the engine property declaration |
| 13 | `nextcloud-agent` | File | the shared budget files and versions are Nextcloud files | EXISTS · J112 |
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
None remain: every join this question exposes is on main; the steps that wait on the engine property declaration carry that tag in the hop chain above.

### Competency question (executable form)

> Which classes on the margin-decomposition chain have a join on main?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'EXISTS'; collect `class`. Expected: 21 result(s). The machine-readable form is the `competency_question` block of the metadata below.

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
   "join_state": "EXISTS",
   "join_ref": "J112",
   "join_evidence": "customer-commitment-link contract SCION-SOURCE-INGEST-R926.8 on scion-sdk main @ 95d0ec4; emitters on main: twenty-mcp @ a248ba6 (Company; CONN-TWENTY-MCP-R003; tests/test_commitment_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), leanix-agent @ 0d74cf2; coversService is declared in medulla core (commercial-v1), so the join carries no engine wait"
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
   "join_state": "EXISTS",
   "join_ref": "J115",
   "join_evidence": "service-slo-link contract SCION-SOURCE-INGEST-R926.6 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), grafana-mcp @ 532ba24 (Dashboard; CONN-GRAFANA-MCP-R013; tests/test_service_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), langfuse-agent @ 64129c4, uptime-kuma-agent @ 0795a72, clarity-api @ cc565df, leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no observesService (the derived-property row is planned in the gap-ledger, M-2)"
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
   "join_state": "EXISTS",
   "join_ref": "J116",
   "join_evidence": "process-instance-link contract SCION-SOURCE-INGEST-R926.11 on scion-sdk main @ 95d0ec4; emitters on main: camunda-mcp @ fea2785 (CamundaProcessDefinition; CONN-CAMUNDA-MCP-CONNECTOR-CONTENT-R007; tests/test_link_emission.py::test_definitions_of_one_key_share_the_process_key_node), archimate-mcp @ d3d38b2 (ArchimateElement; CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R006; tests/test_link_emission.py::test_an_application_element_mints_the_shared_application_key), leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no loadsProcess (the derived-property row is planned in the gap-ledger, M-7)"
  },
  {
   "node": "nextcloud-agent",
   "class": "File",
   "via": "the shared budget files and versions are Nextcloud files",
   "join_state": "EXISTS",
   "join_ref": "J112",
   "join_evidence": "customer-commitment-link contract SCION-SOURCE-INGEST-R926.8 on scion-sdk main @ 95d0ec4; emitters on main: twenty-mcp @ a248ba6 (Company; CONN-TWENTY-MCP-R003; tests/test_commitment_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), leanix-agent @ 0d74cf2; coversService is declared in medulla core (commercial-v1), so the join carries no engine wait"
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
 "missing": [],
 "domains": [
  "finance"
 ],
 "competency_question": {
  "id": "CQ-UC-Q3",
  "question": "Which classes on the margin-decomposition chain have a join on main?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "EXISTS"
    }
   ],
   "collect": "class"
  },
  "expected": [
   "Transaction",
   "Invoice",
   "Account",
   "LedgerTransaction",
   "Contract",
   "CrmNote",
   "PaperlessDocumentReference",
   "PdfPipeline",
   "Document",
   "BehaviorInsight",
   "Issue",
   "Calendar",
   "File",
   "Experiment",
   "TimeSeries",
   "Bar",
   "AssociationRule",
   "ClassAssertion",
   "NodeShape",
   "RankedOption",
   "Outcome"
  ]
 }
}
```

## UC-Q4 — Retiring an application: what breaks

**Role:** enterprise architect · **Showcase:** 4 · **Domains:** enterprise-architecture-privacy, engineering, identity · **Hops:** 17

> If we retire this application, which processes, personal-data flows, controls, contracts and people break?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `leanix-agent` | Application | the application to retire is a FactSheet with its ITComponents and Interfaces | EXISTS · J116 · waits on the engine property declaration |
| 2 | `archimate-mcp` | ApplicationService | the services it realizes are ArchiMate elements of the model | EXISTS · J116 · waits on the engine property declaration |
| 3 | `aris-mcp` | EpcApplicationSystem | the same system in the process view is an EPC application system with its EpcDocument | EXISTS · J021 |
| 4 | `egeria-mcp` | CatalogLineageRelationship | the metadata lineage shows what reads and writes its data assets | EXISTS · engine grounding |
| 5 | `camunda-mcp` | BpmnDefinitions | the processes that invoke it are BPMN definitions with their lanes and events | EXISTS · J021 |
| 6 | `servicenow-api` | CmdbBusinessService | the business services it supports are CmdbBusinessServices linked by CIRelationships | EXISTS · J021 |
| 7 | `onetrust-api` | Inventory | the personal-data flows through it are Inventory records with DataElements and ConsentReceipts | EXISTS · J110 · waits on the engine property declaration |
| 8 | `ciso-assistant-api` | Control | the controls that depend on it are Controls with their Evidence | EXISTS · J110 · waits on the engine property declaration |
| 9 | `okta-agent` | Application | the federated applications and their GroupRules break with it | EXISTS · J026 |
| 10 | `salesforce-agent` | Account | the customer accounts served by it are Accounts with Cases | EXISTS · J112 |
| 11 | `sql-mcp` | DatabaseSchema | the schemas it owns are DatabaseSchemas with their tables and views | EXISTS · J113 · waits on the engine property declaration |
| 12 | `microsoft-agent` | Account | the mailboxes, sites and shared accounts of its team are Microsoft accounts | EXISTS · J107 · waits on the engine property declaration |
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
None remain: every join this question exposes is on main; the steps that wait on the engine property declaration carry that tag in the hop chain above.

### Competency question (executable form)

> Which retirement-walk nodes are linked on main, and what do they gate?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'EXISTS'; collect `node`. Expected: 17 result(s). The machine-readable form is the `competency_question` block of the metadata below.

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
   "join_state": "EXISTS",
   "join_ref": "J116",
   "join_evidence": "process-instance-link contract SCION-SOURCE-INGEST-R926.11 on scion-sdk main @ 95d0ec4; emitters on main: camunda-mcp @ fea2785 (CamundaProcessDefinition; CONN-CAMUNDA-MCP-CONNECTOR-CONTENT-R007; tests/test_link_emission.py::test_definitions_of_one_key_share_the_process_key_node), archimate-mcp @ d3d38b2 (ArchimateElement; CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R006; tests/test_link_emission.py::test_an_application_element_mints_the_shared_application_key), leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no loadsProcess (the derived-property row is planned in the gap-ledger, M-7)"
  },
  {
   "node": "archimate-mcp",
   "class": "ApplicationService",
   "via": "the services it realizes are ArchiMate elements of the model",
   "join_state": "EXISTS",
   "join_ref": "J116",
   "join_evidence": "process-instance-link contract SCION-SOURCE-INGEST-R926.11 on scion-sdk main @ 95d0ec4; emitters on main: camunda-mcp @ fea2785 (CamundaProcessDefinition; CONN-CAMUNDA-MCP-CONNECTOR-CONTENT-R007; tests/test_link_emission.py::test_definitions_of_one_key_share_the_process_key_node), archimate-mcp @ d3d38b2 (ArchimateElement; CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R006; tests/test_link_emission.py::test_an_application_element_mints_the_shared_application_key), leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no loadsProcess (the derived-property row is planned in the gap-ledger, M-7)"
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
   "join_state": "EXISTS",
   "join_ref": "J110",
   "join_evidence": "control-evidence-link contract SCION-SOURCE-INGEST-R926.12 on scion-sdk main @ 95d0ec4; emitters on main: ciso-assistant-api @ e19cb57 (compliance_assessment; CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_an_assessment_carries_its_framework_slug_and_reference), servicenow-api @ 611fc77 (Incident; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_an_incident_references_the_control_it_evidences); waits on the engine property declaration: medulla core @ c08fdc7 declares no evidencesControl (the derived-property row is planned in the gap-ledger, M-8)"
  },
  {
   "node": "ciso-assistant-api",
   "class": "Control",
   "via": "the controls that depend on it are Controls with their Evidence",
   "join_state": "EXISTS",
   "join_ref": "J110",
   "join_evidence": "control-evidence-link contract SCION-SOURCE-INGEST-R926.12 on scion-sdk main @ 95d0ec4; emitters on main: ciso-assistant-api @ e19cb57 (compliance_assessment; CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_an_assessment_carries_its_framework_slug_and_reference), servicenow-api @ 611fc77 (Incident; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_an_incident_references_the_control_it_evidences); waits on the engine property declaration: medulla core @ c08fdc7 declares no evidencesControl (the derived-property row is planned in the gap-ledger, M-8)"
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
   "join_state": "EXISTS",
   "join_ref": "J112",
   "join_evidence": "customer-commitment-link contract SCION-SOURCE-INGEST-R926.8 on scion-sdk main @ 95d0ec4; emitters on main: twenty-mcp @ a248ba6 (Company; CONN-TWENTY-MCP-R003; tests/test_commitment_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), leanix-agent @ 0d74cf2; coversService is declared in medulla core (commercial-v1), so the join carries no engine wait"
  },
  {
   "node": "sql-mcp",
   "class": "DatabaseSchema",
   "via": "the schemas it owns are DatabaseSchemas with their tables and views",
   "join_state": "EXISTS",
   "join_ref": "J113",
   "join_evidence": "code-data-link contract SCION-SOURCE-INGEST-R926.9 on scion-sdk main @ 95d0ec4; emitters on main: sql-mcp @ c42ec95 (DatabaseTable; CONN-SQL-MCP-CONNECTOR-CONTENT-R009; tests/test_link_emission.py::test_a_table_carries_the_normalized_key_of_each_contract), vector-mcp @ 0eee79d (VectorCollection; CONN-VECTOR-MCP-CONNECTOR-CONTENT-R003; tests/test_link_emission.py::test_a_collection_carries_the_normalized_key_of_its_store_and_name); waits on the engine property declaration: medulla core @ c08fdc7 declares no readsData (only readsDataset for transformation runs; the derived-property row is planned in the gap-ledger, M-5)"
  },
  {
   "node": "microsoft-agent",
   "class": "Account",
   "via": "the mailboxes, sites and shared accounts of its team are Microsoft accounts",
   "join_state": "EXISTS",
   "join_ref": "J107",
   "join_evidence": "workload-identity-link contract SCION-SOURCE-INGEST-R926.18 on scion-sdk main @ 95d0ec4; emitters on main: keycloak-agent @ 4b8a4e6 (Client; CONN-KEYCLOAK-AGENT-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_client_mints_the_shared_app_key_through_the_contract), portainer-agent @ 9d92a58 (Stack; CONN-PORTAINER-AGENT-CONNECTOR-CONTENT-R009; tests/test_link_emission.py::test_a_stack_references_the_shared_app_key_through_its_app_id_entry), okta-agent @ 60ba7ae (Application; CONN-OKTA-AGENT-CONNECTOR-CONTENT-R005); waits on the engine property declaration: medulla core @ c08fdc7 declares no protectedByApp (the derived-property row is planned in the gap-ledger, M-14)"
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
 "missing": [],
 "domains": [
  "enterprise-architecture-privacy",
  "engineering",
  "identity"
 ],
 "competency_question": {
  "id": "CQ-UC-Q4",
  "question": "Which retirement-walk nodes are linked on main, and what do they gate?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "EXISTS"
    }
   ],
   "collect": "node"
  },
  "expected": [
   "leanix-agent",
   "archimate-mcp",
   "aris-mcp",
   "egeria-mcp",
   "camunda-mcp",
   "servicenow-api",
   "onetrust-api",
   "ciso-assistant-api",
   "okta-agent",
   "salesforce-agent",
   "sql-mcp",
   "microsoft-agent",
   "plane-agent",
   "medulla-virtual-graph",
   "medulla-shacl",
   "medulla-decision-policy",
   "medulla-sdlc"
  ]
 }
}
```

## UC-Q5 — Wildfire approaching the sites

**Role:** SRE · **Showcase:** 5 · **Domains:** earth-and-safety · **Hops:** 32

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
| 21 | `home-assistant-agent` | Device | the building devices: air handling, alarms and shutters of the threatened Area | EXISTS · J108 · waits on the engine property declaration |
| 22 | `systems-manager` | HardwareNode | the workloads to move are HardwareNodes and SystemServices | EXISTS · J108 · waits on the engine property declaration |
| 23 | `mattermost-mcp` | Channel | the affected-route notifications go to the response channels | EXISTS · J111 · waits on the engine property declaration |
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
None remain: every join this question exposes is on main; the steps that wait on the engine property declaration carry that tag in the hop chain above.

### Competency question (executable form)

> Which joins carry the wildfire walk from detection to the sealed protection plan on main?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'EXISTS'; collect `join_ref`. Expected: 32 result(s). The machine-readable form is the `competency_question` block of the metadata below.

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
   "join_state": "EXISTS",
   "join_ref": "J108",
   "join_evidence": "workload-inventory-link contract SCION-SOURCE-INGEST-R926.7 on scion-sdk main @ 95d0ec4; emitters on main: ansible-tower-mcp @ b90f5c2 (Host; CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_host_mints_the_shared_host_key_through_the_contract), home-assistant-agent @ 3aadadf (Device; CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008; tests/test_device_link_emission.py::test_a_device_with_a_hardware_address_carries_both_key_edges), portainer-agent @ 9d92a58, spark-mcp @ a16b94e, objectstore-mcp @ 3b1aa10, fan-manager @ 26782dd; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHost (the derived-property row is planned in the gap-ledger, M-3)"
  },
  {
   "node": "systems-manager",
   "class": "HardwareNode",
   "via": "the workloads to move are HardwareNodes and SystemServices",
   "join_state": "EXISTS",
   "join_ref": "J108",
   "join_evidence": "workload-inventory-link contract SCION-SOURCE-INGEST-R926.7 on scion-sdk main @ 95d0ec4; emitters on main: ansible-tower-mcp @ b90f5c2 (Host; CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_host_mints_the_shared_host_key_through_the_contract), home-assistant-agent @ 3aadadf (Device; CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008; tests/test_device_link_emission.py::test_a_device_with_a_hardware_address_carries_both_key_edges), portainer-agent @ 9d92a58, spark-mcp @ a16b94e, objectstore-mcp @ 3b1aa10, fan-manager @ 26782dd; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHost (the derived-property row is planned in the gap-ledger, M-3)"
  },
  {
   "node": "mattermost-mcp",
   "class": "Channel",
   "via": "the affected-route notifications go to the response channels",
   "join_state": "EXISTS",
   "join_ref": "J111",
   "join_evidence": "incident-timeline-link contract SCION-SOURCE-INGEST-R926.5 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (Incident, ChangeRequest; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_incidents_and_changes_share_the_number_key_nodes), mattermost-mcp @ e600521 (Channel; CONN-MATTERMOST-MCP-CONNECTOR-CONTENT-R004; tests/test_link_emission.py::test_a_channel_references_the_shared_incident_and_change_key_nodes), listmonk-api @ c7155fa; waits on the engine property declaration: medulla core @ c08fdc7 declares no timelineChannel (the derived-property row is planned in the gap-ledger, M-1)"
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
 "missing": [],
 "domains": [
  "earth-and-safety"
 ],
 "competency_question": {
  "id": "CQ-UC-Q5",
  "question": "Which joins carry the wildfire walk from detection to the sealed protection plan on main?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "EXISTS"
    }
   ],
   "collect": "join_ref"
  },
  "expected": [
   "J002",
   "the geospatial vocabulary declares predictedFor (geospatial-v1); the cyclone connector's streams map to Prediction on main",
   "the air-quality stream maps onto the core environment vocabulary on main (environment-v1 WeatherObservation family)",
   "earth-observation streams map to CoverageVolume on main (geospatial-v1)",
   "orbital-catalog streams map to SpaceObject on main (geospatial-v1)",
   "seismic streams map to EarthquakeEvent on main (geospatial-v1)",
   "public-cameras streams map to Camera on main (geospatial-v1)",
   "crates/medulla-video: governed video serving (docs/capabilities.md)",
   "the transit streams resolve their ontology hints against the packaged core vocabulary on main (transit-mobility connector_sources.py)",
   "J002",
   "the geo-news streams declare their record types on main (geo-news-mcp connector_sources.py)",
   "crates/medulla-geo: spatial index over the OGC model (docs/capabilities.md)",
   "crates/medulla-tsdb: time_bucket and ASOF joins",
   "the core mappings on main: geospatial-v1 twenty classes",
   "crates/medulla-federation",
   "crates/medulla-virtual-graph (specs/source-authority)",
   "crates/medulla-image (docs/capabilities.md)",
   "crates/medulla-document (docs/capabilities.md)",
   "crates/medulla-mining",
   "crates/medulla-shex: Method::ShexValidate (docs/capabilities.md)",
   "J108",
   "J108",
   "J111",
   "J003",
   "crates/medulla-shacl",
   "crates/medulla-decision-rank",
   "crates/medulla-decision-policy",
   "crates/medulla-decision-outcome-types",
   "crates/medulla-tts-piper (docs/architecture/native_tts_piper.md)",
   "crates/medulla-asr-whisper (docs/architecture/native_asr.md)",
   "crates/medulla-sdlc; ontology sdlc_lifecycle-v1",
   "crates/medulla-prover: Method::JustifyClaim"
  ]
 }
}
```

## UC-Q6 — Does the paper's result hold, and does our code match it

**Role:** researcher · **Showcase:** 6 · **Domains:** science-research, engineering · **Hops:** 22

> Does this paper's main result hold, does our implementation match it, and where does our code disagree?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `scholarx` | Paper | the paper is a Paper with its sources and research category | EXISTS · J021 |
| 2 | `world-reference-mcp` | ReferenceTerm | the theorem's terms align to reference terms and taxa | EXISTS · engine grounding |
| 3 | `searxng-mcp` | SearchResult | the related work is retrieved from the self-hosted search engine | EXISTS · J052 |
| 4 | `webarchiver` | WebPageScreenshot | the primary web sources are captured with screenshots and link lists | EXISTS · J119 · waits on the engine property declaration |
| 5 | `freshrss-agent` | RssFeed | the field's feeds are tracked as RssFeeds with their Documents | EXISTS · J021 |
| 6 | `archivebox-api` | WebSnapshot | the durable captures are WebSnapshots of the ArchiveCrawl | EXISTS · J119 · waits on the engine property declaration |
| 7 | `lean-mcp` | Theorem | the stated theorem is checked in its Lean declaration through lean_check | EXISTS · engine grounding |
| 8 | `medulla-prover` | ProofReceipt | the proof receipt and the justified claims are engine-side facts | EXISTS · engine grounding |
| 9 | `jena-mcp` | RdfGraph | the paper's RDF statements are queried in the triple store | EXISTS · J052 |
| 10 | `vector-mcp` | VectorChunk | the embeddings of the paper and the code comments are VectorChunks of a VectorCollection | EXISTS · J113 · waits on the engine property declaration |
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
None remain: every join this question exposes is on main; the steps that wait on the engine property declaration carry that tag in the hop chain above.

### Competency question (executable form)

> Which classes on the paper-reproduction chain have a join on main?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'EXISTS'; collect `class`. Expected: 21 result(s). The machine-readable form is the `competency_question` block of the metadata below.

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
   "join_state": "EXISTS",
   "join_ref": "J119",
   "join_evidence": "source-citation-link contract SCION-SOURCE-INGEST-R926.17 on scion-sdk main @ 95d0ec4; emitters on main: archivebox-api @ a70474b (WebSnapshot; CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R012; tests/test_link_emission.py::test_a_snapshot_carries_the_normalized_citation_key), lucerna-mcp @ 648c25f (SearchResult; CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R007; tests/test_link_emission.py::test_a_record_carries_the_normalized_key), webarchiver @ bd181ae, gramps-mcp @ cfa2180, pulselink-mcp @ a7fa510; waits on the engine property declaration: medulla core @ c08fdc7 declares no citesCapture (the derived-property row is planned in the gap-ledger, M-13)"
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
   "join_state": "EXISTS",
   "join_ref": "J119",
   "join_evidence": "source-citation-link contract SCION-SOURCE-INGEST-R926.17 on scion-sdk main @ 95d0ec4; emitters on main: archivebox-api @ a70474b (WebSnapshot; CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R012; tests/test_link_emission.py::test_a_snapshot_carries_the_normalized_citation_key), lucerna-mcp @ 648c25f (SearchResult; CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R007; tests/test_link_emission.py::test_a_record_carries_the_normalized_key), webarchiver @ bd181ae, gramps-mcp @ cfa2180, pulselink-mcp @ a7fa510; waits on the engine property declaration: medulla core @ c08fdc7 declares no citesCapture (the derived-property row is planned in the gap-ledger, M-13)"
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
   "join_state": "EXISTS",
   "join_ref": "J113",
   "join_evidence": "code-data-link contract SCION-SOURCE-INGEST-R926.9 on scion-sdk main @ 95d0ec4; emitters on main: sql-mcp @ c42ec95 (DatabaseTable; CONN-SQL-MCP-CONNECTOR-CONTENT-R009; tests/test_link_emission.py::test_a_table_carries_the_normalized_key_of_each_contract), vector-mcp @ 0eee79d (VectorCollection; CONN-VECTOR-MCP-CONNECTOR-CONTENT-R003; tests/test_link_emission.py::test_a_collection_carries_the_normalized_key_of_its_store_and_name); waits on the engine property declaration: medulla core @ c08fdc7 declares no readsData (only readsDataset for transformation runs; the derived-property row is planned in the gap-ledger, M-5)"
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
 "missing": [],
 "domains": [
  "science-research",
  "engineering"
 ],
 "competency_question": {
  "id": "CQ-UC-Q6",
  "question": "Which classes on the paper-reproduction chain have a join on main?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "EXISTS"
    }
   ],
   "collect": "class"
  },
  "expected": [
   "Paper",
   "ReferenceTerm",
   "SearchResult",
   "WebPageScreenshot",
   "RssFeed",
   "WebSnapshot",
   "Theorem",
   "ProofReceipt",
   "RdfGraph",
   "VectorChunk",
   "Experiment",
   "MergeRequest",
   "GitRepository",
   "Issue",
   "Document",
   "ClassAssertion",
   "FederationPlan",
   "NodeShape",
   "TimeBucket",
   "RankedOption",
   "Outcome"
  ]
 }
}
```

## UC-Q7 — Plan the family reunion

**Role:** parent · **Showcase:** 7 · **Domains:** home-and-family · **Hops:** 15

> Plan the family reunion: who to invite, photos of them together, a menu for everyone's diet, and the trip.

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `gramps-mcp` | Person | the family tree gives the guests: Persons, Families and their Events and Places | EXISTS · J102 |
| 2 | `immich-api` | ImmichPersonRecord | the photos of them together are ImmichAssets tagged with ImmichPersonRecords | EXISTS · J102 |
| 3 | `mealie-mcp` | MealPlan | the menu is a MealPlan of Recipes with their Ingredients | EXISTS · J117 |
| 4 | `wger-agent` | MealEntry | everyone's diet limits are MealEntries against their NutrientProfiles | EXISTS · J117 |
| 5 | `nextcloud-agent` | AddressBook | the contact lists are the AddressBooks and ContactCards | EXISTS · J102 |
| 6 | `microsoft-agent` | Calendar | the trip dates are checked against everyone's calendars | EXISTS · J116 · waits on the engine property declaration |
| 7 | `weather-observations-mcp` | Prediction | the forecast for the reunion weekend comes from the weather feeds | EXISTS · engine grounding |
| 8 | `transit-mobility-mcp` | BikeshareStation | the local moves are transit routes and bikeshare stations | EXISTS · engine grounding |
| 9 | `flight-sources-mcp` | Fix | the long-distance guests arrive on flights tracked as Fixes | EXISTS · J002 |
| 10 | `home-assistant-agent` | Area | the house prepares itself: the guest Area's devices and readings | EXISTS · J108 · waits on the engine property declaration |
| 11 | `jellyfin-mcp` | MediaLibrary | the slideshow of old photos plays from the media library | EXISTS · J118 · waits on the engine property declaration |
| 12 | `listmonk-api` | Campaign | the invitations go out as a Campaign of the SubscriptionList | EXISTS · J111 · waits on the engine property declaration |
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
None remain: every join this question exposes is on main; the steps that wait on the engine property declaration carry that tag in the hop chain above.

### Competency question (executable form)

> Which nodes of the reunion-planning walk are linked on main, and what do they gate?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'EXISTS'; collect `node`. Expected: 15 result(s). The machine-readable form is the `competency_question` block of the metadata below.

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
   "join_state": "EXISTS",
   "join_ref": "J102",
   "join_evidence": "identity-alias-links contract SCION-SOURCE-INGEST-R926.13 on scion-sdk main @ 95d0ec4; emitters on main: keycloak-agent @ 4b8a4e6 (User; CONN-KEYCLOAK-AGENT-CONNECTOR-CONTENT-R006; tests/test_link_emission.py::test_a_user_mints_the_shared_person_key_through_the_contract), gramps-mcp @ cfa2180 (Person; CONN-GRAMPS-MCP-CONNECTOR-CONTENT-R006; tests/test_identity_alias_link.py::test_the_email_entry_alone_mints_the_case_folded_key); aliasOf is declared in medulla core (core-foundation-v1 and identity-links-v1), so the join carries no engine wait"
  },
  {
   "node": "immich-api",
   "class": "ImmichPersonRecord",
   "via": "the photos of them together are ImmichAssets tagged with ImmichPersonRecords",
   "join_state": "EXISTS",
   "join_ref": "J102",
   "join_evidence": "identity-alias-links contract SCION-SOURCE-INGEST-R926.13 on scion-sdk main @ 95d0ec4; emitters on main: keycloak-agent @ 4b8a4e6 (User; CONN-KEYCLOAK-AGENT-CONNECTOR-CONTENT-R006; tests/test_link_emission.py::test_a_user_mints_the_shared_person_key_through_the_contract), gramps-mcp @ cfa2180 (Person; CONN-GRAMPS-MCP-CONNECTOR-CONTENT-R006; tests/test_identity_alias_link.py::test_the_email_entry_alone_mints_the_case_folded_key); aliasOf is declared in medulla core (core-foundation-v1 and identity-links-v1), so the join carries no engine wait"
  },
  {
   "node": "mealie-mcp",
   "class": "MealPlan",
   "via": "the menu is a MealPlan of Recipes with their Ingredients",
   "join_state": "EXISTS",
   "join_ref": "J117",
   "join_evidence": "meal-nutrition-link contract SCION-SOURCE-INGEST-R926.20 on scion-sdk main @ 95d0ec4; emitters on main: mealie-mcp @ 5d10c7c (MealPlan; CONN-MEALIE-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_recipe_carries_one_normalized_key_per_stated_nutrient), wger-agent @ 5495fcf (NutritionTarget; CONN-WGER-AGENT-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_plan_with_goals_links_its_target_to_one_key_per_goal); requiresNutrient is declared in medulla core (nutrition-v1, with the chain bearerOf . requirementForNutrient), so the join carries no engine wait"
  },
  {
   "node": "wger-agent",
   "class": "MealEntry",
   "via": "everyone's diet limits are MealEntries against their NutrientProfiles",
   "join_state": "EXISTS",
   "join_ref": "J117",
   "join_evidence": "meal-nutrition-link contract SCION-SOURCE-INGEST-R926.20 on scion-sdk main @ 95d0ec4; emitters on main: mealie-mcp @ 5d10c7c (MealPlan; CONN-MEALIE-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_recipe_carries_one_normalized_key_per_stated_nutrient), wger-agent @ 5495fcf (NutritionTarget; CONN-WGER-AGENT-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_plan_with_goals_links_its_target_to_one_key_per_goal); requiresNutrient is declared in medulla core (nutrition-v1, with the chain bearerOf . requirementForNutrient), so the join carries no engine wait"
  },
  {
   "node": "nextcloud-agent",
   "class": "AddressBook",
   "via": "the contact lists are the AddressBooks and ContactCards",
   "join_state": "EXISTS",
   "join_ref": "J102",
   "join_evidence": "identity-alias-links contract SCION-SOURCE-INGEST-R926.13 on scion-sdk main @ 95d0ec4; emitters on main: keycloak-agent @ 4b8a4e6 (User; CONN-KEYCLOAK-AGENT-CONNECTOR-CONTENT-R006; tests/test_link_emission.py::test_a_user_mints_the_shared_person_key_through_the_contract), gramps-mcp @ cfa2180 (Person; CONN-GRAMPS-MCP-CONNECTOR-CONTENT-R006; tests/test_identity_alias_link.py::test_the_email_entry_alone_mints_the_case_folded_key); aliasOf is declared in medulla core (core-foundation-v1 and identity-links-v1), so the join carries no engine wait"
  },
  {
   "node": "microsoft-agent",
   "class": "Calendar",
   "via": "the trip dates are checked against everyone's calendars",
   "join_state": "EXISTS",
   "join_ref": "J116",
   "join_evidence": "process-instance-link contract SCION-SOURCE-INGEST-R926.11 on scion-sdk main @ 95d0ec4; emitters on main: camunda-mcp @ fea2785 (CamundaProcessDefinition; CONN-CAMUNDA-MCP-CONNECTOR-CONTENT-R007; tests/test_link_emission.py::test_definitions_of_one_key_share_the_process_key_node), archimate-mcp @ d3d38b2 (ArchimateElement; CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R006; tests/test_link_emission.py::test_an_application_element_mints_the_shared_application_key), leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no loadsProcess (the derived-property row is planned in the gap-ledger, M-7)"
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
   "join_state": "EXISTS",
   "join_ref": "J108",
   "join_evidence": "workload-inventory-link contract SCION-SOURCE-INGEST-R926.7 on scion-sdk main @ 95d0ec4; emitters on main: ansible-tower-mcp @ b90f5c2 (Host; CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_host_mints_the_shared_host_key_through_the_contract), home-assistant-agent @ 3aadadf (Device; CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008; tests/test_device_link_emission.py::test_a_device_with_a_hardware_address_carries_both_key_edges), portainer-agent @ 9d92a58, spark-mcp @ a16b94e, objectstore-mcp @ 3b1aa10, fan-manager @ 26782dd; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHost (the derived-property row is planned in the gap-ledger, M-3)"
  },
  {
   "node": "jellyfin-mcp",
   "class": "MediaLibrary",
   "via": "the slideshow of old photos plays from the media library",
   "join_state": "EXISTS",
   "join_ref": "J118",
   "join_evidence": "media-library-link contract SCION-SOURCE-INGEST-R926.15 on scion-sdk main @ 95d0ec4; emitters on main: hdhomerun-mcp @ 0ffb937 (Recording; CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R008; tests/test_media_link_emission.py::test_a_recorded_movie_carries_the_key_the_contract_mints), media-downloader @ 0429798 (MediaArtifact; CONN-MEDIA-DOWNLOADER-R003; tests/test_media_link_emission.py::test_a_download_carries_the_key_the_contract_mints), audiobookshelf-mcp @ efb257c, owncast-agent @ 4b66b15, rom-manager @ 327541e, jellyfin-mcp @ 800dcef; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameMediaItem (the derived-property row is planned in the gap-ledger, M-11)"
  },
  {
   "node": "listmonk-api",
   "class": "Campaign",
   "via": "the invitations go out as a Campaign of the SubscriptionList",
   "join_state": "EXISTS",
   "join_ref": "J111",
   "join_evidence": "incident-timeline-link contract SCION-SOURCE-INGEST-R926.5 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (Incident, ChangeRequest; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_incidents_and_changes_share_the_number_key_nodes), mattermost-mcp @ e600521 (Channel; CONN-MATTERMOST-MCP-CONNECTOR-CONTENT-R004; tests/test_link_emission.py::test_a_channel_references_the_shared_incident_and_change_key_nodes), listmonk-api @ c7155fa; waits on the engine property declaration: medulla core @ c08fdc7 declares no timelineChannel (the derived-property row is planned in the gap-ledger, M-1)"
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
 "missing": [],
 "domains": [
  "home-and-family"
 ],
 "competency_question": {
  "id": "CQ-UC-Q7",
  "question": "Which nodes of the reunion-planning walk are linked on main, and what do they gate?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "EXISTS"
    }
   ],
   "collect": "node"
  },
  "expected": [
   "gramps-mcp",
   "immich-api",
   "mealie-mcp",
   "wger-agent",
   "nextcloud-agent",
   "microsoft-agent",
   "weather-observations-mcp",
   "transit-mobility-mcp",
   "flight-sources-mcp",
   "home-assistant-agent",
   "jellyfin-mcp",
   "listmonk-api",
   "medulla-image",
   "medulla-geo",
   "medulla-decision-rank"
  ]
 }
}
```

## UC-Q8 — Design the enclosure and board for this sensor (planned)

**Role:** maker · **Showcase:** 8 · **Domains:** making-hardware, engineering · **Hops:** 7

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

- `pcb-fabrication` → served on main by tracewright-connector (CONN-TRACEWRIGHT-CONNECTOR-R004); the join waits on repository-manager naming the carrier in the workspace manifest
- `firmware-toolchain` → served on main by firmwright-connector (CONN-FIRMWRIGHT-CONNECTOR-R004); the join waits on repository-manager naming the carrier in the workspace manifest

### Competency question (executable form)

> Can the sensor design chain be walked end to end, in order, over the fixture graph, and which classes does it traverse?

Run against the fixture graph built from this question's own hop chain: walk contiguous subsequence craft-suite-api → blender-connector → medulla-shacl → medulla-document → emerald-exchange → medulla-finance-market → medulla-decision-rank; filter none; collect `class`. Expected: 7 result(s). The machine-readable form is the `competency_question` block of the metadata below.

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
 ],
 "domains": [
  "making-hardware",
  "engineering"
 ],
 "competency_question": {
  "id": "CQ-UC-Q8",
  "question": "Can the sensor design chain be walked end to end, in order, over the fixture graph, and which classes does it traverse?",
  "query": {
   "fixture": "hop-chain",
   "path": [
    "craft-suite-api",
    "blender-connector",
    "medulla-shacl",
    "medulla-document",
    "emerald-exchange",
    "medulla-finance-market",
    "medulla-decision-rank"
   ],
   "where": [],
   "collect": "class"
  },
  "expected": [
   "CadDrawing",
   "MediaItem",
   "NodeShape",
   "Document",
   "Account",
   "Quote",
   "RankedOption"
  ]
 }
}
```

## UC-Q9 — Fifteen thousand acres: which parcels become what, in what order (flagship)

**Role:** city planner · **Showcase:** 9 · **Domains:** land-and-cities, earth-and-safety, finance, engineering · **Hops:** 39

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
| 14 | `medulla-virtual-graph` | VirtualMapping | the county, city and state parcel sources present one virtual graph over the holding | EXISTS · engine grounding |
| 15 | `medulla-federation` | FederationPlan | the county assessor, the city GIS and the state regulators federate as linked source connections | EXISTS · engine grounding |
| 16 | `medulla-owl-reasoner` | ClassAssertion | OWL infers parcel to watershed to flood exposure to insurance and drainage cost | EXISTS · engine grounding |
| 17 | `medulla-shacl` | NodeShape | every parcel has title, zoning, flood class and utility access or the shape rejects it | EXISTS · engine grounding |
| 18 | `medulla-shex` | ShapeExpression | the parcel and permit record shapes validate at the graph boundary before the plan is written | EXISTS · engine grounding |
| 19 | `medulla-prover` | Claim | Lean proves the plan meets every zoning, setback, density and drainage constraint (checked through the lean-mcp transport) | EXISTS · engine grounding |
| 20 | `medulla-quantum` | QuantumProgram | the quantum optimiser proposes parcel-to-use assignments (proposal only) | EXISTS · engine grounding |
| 21 | `medulla-decision-rank` | RankedOption | statistical decisions rank the phases under flood, storm and price uncertainty | EXISTS · engine grounding |
| 22 | `medulla-decision-policy` | HardConstraint | the capital budget, the conservation floor and the drainage limits are hard constraints | EXISTS · engine grounding |
| 23 | `medulla-decision-outcomes` | Outcome | the 30-year outcomes and what re-ranks the phases are sealed per review | EXISTS · engine grounding |
| 24 | `medulla-document` | Document | the deed corpus, the permit packets and the plan sheets are documents with pages and spans | EXISTS · J071 |
| 25 | `medulla-image` | Image | the aerial imagery and the site photos carry regions and perceptual hashes for change confirmation | EXISTS · engine grounding |
| 26 | `craft-suite-api` | CadDrawing | the site plans and the massing are CAD drawings | EXISTS · J068 |
| 27 | `blender-connector` | MediaItem | the renders of the plan are media items | EXISTS · J021 |
| 28 | `firefly-iii-mcp` | Budget | the capital plan of the holding is the budget spine | EXISTS · J070 |
| 29 | `erpnext-agent` | DocumentLifecycle | the cost lines, materials and vendor documents carry their lifecycle | EXISTS · J021 |
| 30 | `emerald-exchange` | Account | the land and material prices are quoted from the market side | EXISTS · J004 |
| 31 | `salesforce-agent` | Opportunity | the buyers, builders and tenants are the CRM opportunities | EXISTS · J112 |
| 32 | `twenty-mcp` | Company | the same counterparties are tracked in the second CRM | EXISTS · J112 |
| 33 | `paperless-ngx-mcp` | PaperlessDocumentReference | the deeds, surveys and easements are archived references | EXISTS · J021 |
| 34 | `stirlingpdf-agent` | PdfPipeline | the recorded deeds and plats are normalized through the PDF pipeline | EXISTS · J005 |
| 35 | `nextcloud-agent` | File | the plan files and versions are shared from the file hub | EXISTS · J112 |
| 36 | `plane-agent` | Issue | the due-diligence tasks per parcel are plane Issues | EXISTS · J003 |
| 37 | `listmonk-api` | Campaign | the buyer outreach runs as campaigns | EXISTS · J111 · waits on the engine property declaration |
| 38 | `postiz-agent` | Message | the public progress posts are messages of the outreach | EXISTS · J034 |
| 39 | `medulla-mining` | FrequentItemset | the growth and permitting patterns are mined from the change history to propose the next phases | EXISTS · engine grounding |

### Checks

- **OWL** — parcel to watershed to flood exposure to insurance and drainage cost is inferred
- **SHACL** — every parcel has title, zoning, flood class and utility access
- **ShEx** — the parcel and permit record shapes validate at the graph boundary before the plan is written
- **Lean** — the plan meets every zoning, setback, density and drainage constraint (prover claim through the lean-mcp transport)
- **statistical decision** — the phases are ranked under flood, storm and price uncertainty; the quantum optimiser proposes parcel-to-use assignments and the exact solver confirms

### Actions (each with its approval step)

1. write the phased plan — *approval:* the landowner board approves the plan; the planner of record signs each phase
2. open due-diligence tasks per parcel — *approval:* the due-diligence lead accepts the task set
3. draft the permit packets — *approval:* the permitting counsel reviews before filing
4. schedule buyer outreach — *approval:* the sales lead approves the contact list
5. keep the plan live: new floods, crime trends, permits and prices re-rank the phases automatically — *approval:* re-ranking is automatic; any phase change over the constraint budget needs board approval

### Agent graph

1. land agent assembles the parcel evidence base (public feeds plus the public-data carriers named below)
2. risk agent computes flood, storm, heat and growth exposure
3. optimiser agent proposes the parcel-to-use assignment (proposal only; exact solver confirms)
4. plan agent writes the phased plan and the permit packets (human approval gates)
5. data agent keeps the virtual graph over the county, city and state sources live (federation plans, source authority) while the plan is written
6. outreach agent schedules buyers and builders (human approval gate)
7. watch agent re-ranks the phases when new evidence lands

### Missing joins this question exposes

- `parcel-records` → served on main by deedline-connector (CONN-DEEDLINE-CONNECTOR-R004); the join waits on repository-manager naming the carrier in the workspace manifest
- `zoning-land-use` → served on main by deedline-connector (CONN-DEEDLINE-CONNECTOR-R005); the join waits on repository-manager naming the carrier in the workspace manifest
- `flood-hazard` → served on main by breakwater-connector (CONN-BREAKWATER-CONNECTOR-R004); the join waits on repository-manager naming the carrier in the workspace manifest
- `storm-tracks` → served on main by breakwater-connector (CONN-BREAKWATER-CONNECTOR-R005); the join waits on repository-manager naming the carrier in the workspace manifest
- `crime-incidents` → served on main by townsquare-connector (CONN-TOWNSQUARE-CONNECTOR-R004); the join waits on repository-manager naming the carrier in the workspace manifest
- `census-community` → served on main by townsquare-connector (ACS 5-year census source); the join waits on repository-manager naming the carrier in the workspace manifest
- `soils` → served on main by stratigraph-connector (CONN-STRATIGRAPH-CONNECTOR-R004); the join waits on repository-manager naming the carrier in the workspace manifest
- `elevation-lidar` → served on main by stratigraph-connector (CONN-STRATIGRAPH-CONNECTOR-R005); the join waits on repository-manager naming the carrier in the workspace manifest
- `wetlands` → served on main by stratigraph-connector (CONN-STRATIGRAPH-CONNECTOR-R006); the join waits on repository-manager naming the carrier in the workspace manifest
- `protected-species` → served on main by fieldguide-connector (CONN-FIELDGUIDE-CONNECTOR-R004); the join waits on repository-manager naming the carrier in the workspace manifest
- `environmental-sites` → served on main by utilityline-connector (CONN-UTILITYLINE-CONNECTOR-R007); the join waits on repository-manager naming the carrier in the workspace manifest
- `oil-gas-wells` → served on main by utilityline-connector (CONN-UTILITYLINE-CONNECTOR-R006); the join waits on repository-manager naming the carrier in the workspace manifest
- `power-grid` → served on main by utilityline-connector (CONN-UTILITYLINE-CONNECTOR-R004); the join waits on repository-manager naming the carrier in the workspace manifest
- `groundwater` → served on main by utilityline-connector (CONN-UTILITYLINE-CONNECTOR-R005); the join waits on repository-manager naming the carrier in the workspace manifest
- `broadband` → served on main by townsquare-connector (CONN-TOWNSQUARE-CONNECTOR-R006); the join waits on repository-manager naming the carrier in the workspace manifest
- `school-districts` → served on main by townsquare-connector (CONN-TOWNSQUARE-CONNECTOR-R005); the join waits on repository-manager naming the carrier in the workspace manifest
- `permits-comparables` → served on main by deedline-connector (CONN-DEEDLINE-CONNECTOR-R006); the join waits on repository-manager naming the carrier in the workspace manifest
- `living-city-render` → proposed ARBORA-LIVING-CITY-R001 (ARBORA-arbora): living-city venue

### Competency question (executable form)

> Which entities on the counterparty and outreach spine of the parcel plan have a join on main?

Run against the fixture graph built from this question's own hop chain: walk contiguous subsequence salesforce-agent → twenty-mcp → paperless-ngx-mcp → stirlingpdf-agent → nextcloud-agent → plane-agent → listmonk-api → postiz-agent; filter join_state == 'EXISTS'; collect `class`. Expected: 8 result(s). The machine-readable form is the `competency_question` block of the metadata below.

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
   "node": "medulla-virtual-graph",
   "class": "VirtualMapping",
   "via": "the county, city and state parcel sources present one virtual graph over the holding",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-virtual-graph: OBDA mappings and source authority (specs/unified-data-plane, specs/source-authority)"
  },
  {
   "node": "medulla-federation",
   "class": "FederationPlan",
   "via": "the county assessor, the city GIS and the state regulators federate as linked source connections",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-federation: federated plans across sources (specs/federated-query-and-reasoning)"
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
   "node": "medulla-shex",
   "class": "ShapeExpression",
   "via": "the parcel and permit record shapes validate at the graph boundary before the plan is written",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shex: Method::ShexValidate (docs/capabilities.md)"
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
   "node": "medulla-document",
   "class": "Document",
   "via": "the deed corpus, the permit packets and the plan sheets are documents with pages and spans",
   "join_state": "EXISTS",
   "join_ref": "J071"
  },
  {
   "node": "medulla-image",
   "class": "Image",
   "via": "the aerial imagery and the site photos carry regions and perceptual hashes for change confirmation",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-image (docs/capabilities.md)"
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
   "join_state": "EXISTS",
   "join_ref": "J112",
   "join_evidence": "customer-commitment-link contract SCION-SOURCE-INGEST-R926.8 on scion-sdk main @ 95d0ec4; emitters on main: twenty-mcp @ a248ba6 (Company; CONN-TWENTY-MCP-R003; tests/test_commitment_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), leanix-agent @ 0d74cf2; coversService is declared in medulla core (commercial-v1), so the join carries no engine wait"
  },
  {
   "node": "twenty-mcp",
   "class": "Company",
   "via": "the same counterparties are tracked in the second CRM",
   "join_state": "EXISTS",
   "join_ref": "J112",
   "join_evidence": "customer-commitment-link contract SCION-SOURCE-INGEST-R926.8 on scion-sdk main @ 95d0ec4; emitters on main: twenty-mcp @ a248ba6 (Company; CONN-TWENTY-MCP-R003; tests/test_commitment_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), leanix-agent @ 0d74cf2; coversService is declared in medulla core (commercial-v1), so the join carries no engine wait"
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
   "join_state": "EXISTS",
   "join_ref": "J112",
   "join_evidence": "customer-commitment-link contract SCION-SOURCE-INGEST-R926.8 on scion-sdk main @ 95d0ec4; emitters on main: twenty-mcp @ a248ba6 (Company; CONN-TWENTY-MCP-R003; tests/test_commitment_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), leanix-agent @ 0d74cf2; coversService is declared in medulla core (commercial-v1), so the join carries no engine wait"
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
   "join_state": "EXISTS",
   "join_ref": "J111",
   "join_evidence": "incident-timeline-link contract SCION-SOURCE-INGEST-R926.5 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (Incident, ChangeRequest; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_incidents_and_changes_share_the_number_key_nodes), mattermost-mcp @ e600521 (Channel; CONN-MATTERMOST-MCP-CONNECTOR-CONTENT-R004; tests/test_link_emission.py::test_a_channel_references_the_shared_incident_and_change_key_nodes), listmonk-api @ c7155fa; waits on the engine property declaration: medulla core @ c08fdc7 declares no timelineChannel (the derived-property row is planned in the gap-ledger, M-1)"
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
 "hop_count": 39,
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
   "layer": "ShEx",
   "what": "the parcel and permit record shapes validate at the graph boundary before the plan is written"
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
  "data agent keeps the virtual graph over the county, city and state sources live (federation plans, source authority) while the plan is written",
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
  "school-districts",
  "permits-comparables",
  "living-city-render"
 ],
 "domains": [
  "land-and-cities",
  "earth-and-safety",
  "finance",
  "engineering"
 ],
 "competency_question": {
  "id": "CQ-UC-Q9",
  "question": "Which entities on the counterparty and outreach spine of the parcel plan have a join on main?",
  "query": {
   "fixture": "hop-chain",
   "path": [
    "salesforce-agent",
    "twenty-mcp",
    "paperless-ngx-mcp",
    "stirlingpdf-agent",
    "nextcloud-agent",
    "plane-agent",
    "listmonk-api",
    "postiz-agent"
   ],
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "EXISTS"
    }
   ],
   "collect": "class"
  },
  "expected": [
   "Opportunity",
   "Company",
   "PaperlessDocumentReference",
   "PdfPipeline",
   "File",
   "Issue",
   "Campaign",
   "Message"
  ]
 }
}
```

## UC-Q10 — The data platform is degraded: where is the data and what do we do

**Role:** data engineer · **Domains:** data-platforms, engineering · **Hops:** 18

> The analytics platform is degraded overnight. Which pipelines and dashboards are affected, where does the data live, and what do we repair first?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `grafana-mcp` | Panel | the degraded dashboards are Panels over their data sources | EXISTS · J115 · waits on the engine property declaration |
| 2 | `uptime-kuma-agent` | UptimeMonitor | the availability monitors show which endpoints failed since when | EXISTS · J052 |
| 3 | `sql-mcp` | DatabaseSchema | the warehouse schemas behind the dashboards are DatabaseSchemas | EXISTS · J113 · waits on the engine property declaration |
| 4 | `kafka-mcp` | Topic | the streaming topics and their consumer groups are the moving parts | EXISTS · J052 |
| 5 | `trino-mcp` | SparqlEndpoint | the federation engine queries across the sources | EXISTS · J060 |
| 6 | `spark-mcp` | Dataset | the batch jobs that feed the warehouse are the datasets of the cluster | EXISTS · J108 · waits on the engine property declaration |
| 7 | `lakekeeper-mcp` | DataCatalog | the lake catalog holds the table metadata and its assets | EXISTS · J018 |
| 8 | `objectstore-mcp` | Collection | the raw buckets are the object-store collections | EXISTS · J108 · waits on the engine property declaration |
| 9 | `documentdb-mcp` | DatabaseServer | the document store serves its databases from the same servers | EXISTS · J052 |
| 10 | `data-science-mcp` | Dataset | the feature pipelines downstream of the degraded tables are its datasets | EXISTS · J113 · waits on the engine property declaration |
| 11 | `ansible-tower-mcp` | Job | the repair jobs run as job templates of the automation tower | EXISTS · J108 · waits on the engine property declaration |
| 12 | `tunnel-manager` | Tunnel | the private routes to the sources are the tunnels | EXISTS · J109 · waits on the engine property declaration |
| 13 | `portainer-agent` | EndpointGroup | the platform endpoints hosting the services are the EndpointGroups | EXISTS · J108 · waits on the engine property declaration |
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
None remain: every join this question exposes is on main; the steps that wait on the engine property declaration carry that tag in the hop chain above.

### Competency question (executable form)

> Which nodes of the degraded-platform walk are linked on main, and what do they gate?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'EXISTS'; collect `node`. Expected: 18 result(s). The machine-readable form is the `competency_question` block of the metadata below.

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
   "join_state": "EXISTS",
   "join_ref": "J115",
   "join_evidence": "service-slo-link contract SCION-SOURCE-INGEST-R926.6 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), grafana-mcp @ 532ba24 (Dashboard; CONN-GRAFANA-MCP-R013; tests/test_service_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), langfuse-agent @ 64129c4, uptime-kuma-agent @ 0795a72, clarity-api @ cc565df, leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no observesService (the derived-property row is planned in the gap-ledger, M-2)"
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
   "join_state": "EXISTS",
   "join_ref": "J113",
   "join_evidence": "code-data-link contract SCION-SOURCE-INGEST-R926.9 on scion-sdk main @ 95d0ec4; emitters on main: sql-mcp @ c42ec95 (DatabaseTable; CONN-SQL-MCP-CONNECTOR-CONTENT-R009; tests/test_link_emission.py::test_a_table_carries_the_normalized_key_of_each_contract), vector-mcp @ 0eee79d (VectorCollection; CONN-VECTOR-MCP-CONNECTOR-CONTENT-R003; tests/test_link_emission.py::test_a_collection_carries_the_normalized_key_of_its_store_and_name); waits on the engine property declaration: medulla core @ c08fdc7 declares no readsData (only readsDataset for transformation runs; the derived-property row is planned in the gap-ledger, M-5)"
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
   "join_state": "EXISTS",
   "join_ref": "J108",
   "join_evidence": "workload-inventory-link contract SCION-SOURCE-INGEST-R926.7 on scion-sdk main @ 95d0ec4; emitters on main: ansible-tower-mcp @ b90f5c2 (Host; CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_host_mints_the_shared_host_key_through_the_contract), home-assistant-agent @ 3aadadf (Device; CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008; tests/test_device_link_emission.py::test_a_device_with_a_hardware_address_carries_both_key_edges), portainer-agent @ 9d92a58, spark-mcp @ a16b94e, objectstore-mcp @ 3b1aa10, fan-manager @ 26782dd; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHost (the derived-property row is planned in the gap-ledger, M-3)"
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
   "join_state": "EXISTS",
   "join_ref": "J108",
   "join_evidence": "workload-inventory-link contract SCION-SOURCE-INGEST-R926.7 on scion-sdk main @ 95d0ec4; emitters on main: ansible-tower-mcp @ b90f5c2 (Host; CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_host_mints_the_shared_host_key_through_the_contract), home-assistant-agent @ 3aadadf (Device; CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008; tests/test_device_link_emission.py::test_a_device_with_a_hardware_address_carries_both_key_edges), portainer-agent @ 9d92a58, spark-mcp @ a16b94e, objectstore-mcp @ 3b1aa10, fan-manager @ 26782dd; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHost (the derived-property row is planned in the gap-ledger, M-3)"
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
   "join_state": "EXISTS",
   "join_ref": "J113",
   "join_evidence": "code-data-link contract SCION-SOURCE-INGEST-R926.9 on scion-sdk main @ 95d0ec4; emitters on main: sql-mcp @ c42ec95 (DatabaseTable; CONN-SQL-MCP-CONNECTOR-CONTENT-R009; tests/test_link_emission.py::test_a_table_carries_the_normalized_key_of_each_contract), vector-mcp @ 0eee79d (VectorCollection; CONN-VECTOR-MCP-CONNECTOR-CONTENT-R003; tests/test_link_emission.py::test_a_collection_carries_the_normalized_key_of_its_store_and_name); waits on the engine property declaration: medulla core @ c08fdc7 declares no readsData (only readsDataset for transformation runs; the derived-property row is planned in the gap-ledger, M-5)"
  },
  {
   "node": "ansible-tower-mcp",
   "class": "Job",
   "via": "the repair jobs run as job templates of the automation tower",
   "join_state": "EXISTS",
   "join_ref": "J108",
   "join_evidence": "workload-inventory-link contract SCION-SOURCE-INGEST-R926.7 on scion-sdk main @ 95d0ec4; emitters on main: ansible-tower-mcp @ b90f5c2 (Host; CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_host_mints_the_shared_host_key_through_the_contract), home-assistant-agent @ 3aadadf (Device; CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008; tests/test_device_link_emission.py::test_a_device_with_a_hardware_address_carries_both_key_edges), portainer-agent @ 9d92a58, spark-mcp @ a16b94e, objectstore-mcp @ 3b1aa10, fan-manager @ 26782dd; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHost (the derived-property row is planned in the gap-ledger, M-3)"
  },
  {
   "node": "tunnel-manager",
   "class": "Tunnel",
   "via": "the private routes to the sources are the tunnels",
   "join_state": "EXISTS",
   "join_ref": "J109",
   "join_evidence": "network-edge-link contract SCION-SOURCE-INGEST-R926.10 on scion-sdk main @ 95d0ec4; emitters on main: caddy-mcp @ a58cdd7 (Upstream; CONN-CADDY-MCP-R003; tests/test_link_emission.py::test_an_upstream_source_record_mints_the_key_of_its_dial_host), cloudflare-mcp @ 5c7a149 (CloudflareOperation; CONN-CLOUDFLARE-MCP-R026; tests/test_link_emission.py::test_a_record_mints_the_shared_hostname_key_through_the_contract), adguard-home-agent @ a25584b, technitium-dns-mcp @ 8885b7a; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHostname (the derived-property row is planned in the gap-ledger, M-6)"
  },
  {
   "node": "portainer-agent",
   "class": "EndpointGroup",
   "via": "the platform endpoints hosting the services are the EndpointGroups",
   "join_state": "EXISTS",
   "join_ref": "J108",
   "join_evidence": "workload-inventory-link contract SCION-SOURCE-INGEST-R926.7 on scion-sdk main @ 95d0ec4; emitters on main: ansible-tower-mcp @ b90f5c2 (Host; CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_host_mints_the_shared_host_key_through_the_contract), home-assistant-agent @ 3aadadf (Device; CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008; tests/test_device_link_emission.py::test_a_device_with_a_hardware_address_carries_both_key_edges), portainer-agent @ 9d92a58, spark-mcp @ a16b94e, objectstore-mcp @ 3b1aa10, fan-manager @ 26782dd; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHost (the derived-property row is planned in the gap-ledger, M-3)"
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
 "missing": [],
 "domains": [
  "data-platforms",
  "engineering"
 ],
 "competency_question": {
  "id": "CQ-UC-Q10",
  "question": "Which nodes of the degraded-platform walk are linked on main, and what do they gate?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "EXISTS"
    }
   ],
   "collect": "node"
  },
  "expected": [
   "grafana-mcp",
   "uptime-kuma-agent",
   "sql-mcp",
   "kafka-mcp",
   "trino-mcp",
   "spark-mcp",
   "lakekeeper-mcp",
   "objectstore-mcp",
   "documentdb-mcp",
   "data-science-mcp",
   "ansible-tower-mcp",
   "tunnel-manager",
   "portainer-agent",
   "medulla-federation",
   "medulla-virtual-graph",
   "medulla-tsdb",
   "medulla-shacl",
   "medulla-decision-rank"
  ]
 }
}
```

## UC-Q11 — A cable repair and a port congestion land the same week

**Role:** logistics analyst · **Domains:** land-and-cities, engineering, earth-and-safety · **Hops:** 15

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
| 15 | `mattermost-mcp` | Channel | the operator messages go to the coordination channels | EXISTS · J111 · waits on the engine property declaration |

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
None remain: every join this question exposes is on main; the steps that wait on the engine property declaration carry that tag in the hop chain above.

### Competency question (executable form)

> Which nodes of the cable-and-congestion walk are linked on main, and what do they gate?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'EXISTS'; collect `node`. Expected: 14 result(s). The machine-readable form is the `competency_question` block of the metadata below.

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
   "join_state": "EXISTS",
   "join_ref": "J111",
   "join_evidence": "incident-timeline-link contract SCION-SOURCE-INGEST-R926.5 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (Incident, ChangeRequest; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_incidents_and_changes_share_the_number_key_nodes), mattermost-mcp @ e600521 (Channel; CONN-MATTERMOST-MCP-CONNECTOR-CONTENT-R004; tests/test_link_emission.py::test_a_channel_references_the_shared_incident_and_change_key_nodes), listmonk-api @ c7155fa; waits on the engine property declaration: medulla core @ c08fdc7 declares no timelineChannel (the derived-property row is planned in the gap-ledger, M-1)"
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
 "missing": [],
 "domains": [
  "land-and-cities",
  "engineering",
  "earth-and-safety"
 ],
 "competency_question": {
  "id": "CQ-UC-Q11",
  "question": "Which nodes of the cable-and-congestion walk are linked on main, and what do they gate?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "EXISTS"
    }
   ],
   "collect": "node"
  },
  "expected": [
   "medulla-geo",
   "static-infra-content",
   "flight-sources-mcp",
   "transit-mobility-mcp",
   "weather-observations-mcp",
   "public-cameras-mcp",
   "geo-news-mcp",
   "medulla-tsdb",
   "medulla-federation",
   "medulla-virtual-graph",
   "medulla-owl-reasoner",
   "medulla-shacl",
   "medulla-decision-rank",
   "mattermost-mcp"
  ]
 }
}
```

## UC-Q12 — Launch week: what goes up, what comes down, who studies it

**Role:** space analyst · **Domains:** science-research, engineering · **Hops:** 12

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

### Competency question (executable form)

> Can the launch-week chain be walked end to end, in order, over the fixture graph?

Run against the fixture graph built from this question's own hop chain: walk contiguous subsequence launches-mcp → orbital-catalog-mcp → earth-observation-mcp → flight-sources-mcp → scholarx → medulla-geo → medulla-tsdb → medulla-owl-reasoner → medulla-mining → medulla-federation → medulla-document → medulla-decision-rank; filter none; collect `class`. Expected: 12 result(s). The machine-readable form is the `competency_question` block of the metadata below.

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
 "missing": [],
 "domains": [
  "science-research",
  "engineering"
 ],
 "competency_question": {
  "id": "CQ-UC-Q12",
  "question": "Can the launch-week chain be walked end to end, in order, over the fixture graph?",
  "query": {
   "fixture": "hop-chain",
   "path": [
    "launches-mcp",
    "orbital-catalog-mcp",
    "earth-observation-mcp",
    "flight-sources-mcp",
    "scholarx",
    "medulla-geo",
    "medulla-tsdb",
    "medulla-owl-reasoner",
    "medulla-mining",
    "medulla-federation",
    "medulla-document",
    "medulla-decision-rank"
   ],
   "where": [],
   "collect": "class"
  },
  "expected": [
   "SpaceLaunchEvent",
   "SpaceObject",
   "CoverageVolume",
   "Fix",
   "Paper",
   "Geometry",
   "TimeBucket",
   "ClassAssertion",
   "FrequentItemset",
   "FederationPlan",
   "Document",
   "RankedOption"
  ]
 }
}
```

## UC-Q13 — The media library is a mess: organize it, index it, and make it talk

**Role:** media curator · **Domains:** media, home-and-family · **Hops:** 21

> The home media library is duplicated, mislabeled and half unplayable. Organize it, index what is in it, and make the audio and video searchable.

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `jellyfin-mcp` | MediaLibrary | the served library is the MediaLibrary with its collections | EXISTS · J118 · waits on the engine property declaration |
| 2 | `arr-mcp` | AssetInstance | the acquisition automation holds the library assets and their collection settings | EXISTS · J011 |
| 3 | `qbittorrent-agent` | AssetInstance | the downloads in flight are the same asset kind on the transfer side | EXISTS · J011 |
| 4 | `media-downloader` | MediaItem | the incoming media is the downloader's item queue | EXISTS · J118 · waits on the engine property declaration |
| 5 | `audiobookshelf-mcp` | Library | the audiobooks are their own library with its items | EXISTS · J118 · waits on the engine property declaration |
| 6 | `hdhomerun-mcp` | MediaItem | the live television captures are media items of the tuners | EXISTS · J118 · waits on the engine property declaration |
| 7 | `owncast-agent` | MediaItem | the stream archive is media items of the streaming events | EXISTS · J118 · waits on the engine property declaration |
| 8 | `rom-manager` | MediaItem | the retro collection is organized by its own metadata rules | EXISTS · J118 · waits on the engine property declaration |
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
| 20 | `immich-api` | ImmichAsset | the family photos that belong to the same events are assets of the photo library | EXISTS · J118 · waits on the engine property declaration |
| 21 | `nextcloud-agent` | File | the shared files behind the library live in the file hub | EXISTS · J118 · waits on the engine property declaration |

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
None remain: every join this question exposes is on main; the steps that wait on the engine property declaration carry that tag in the hop chain above.

### Competency question (executable form)

> Which classes on the media-library chain have a join on main?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'EXISTS'; collect `class`. Expected: 21 result(s). The machine-readable form is the `competency_question` block of the metadata below.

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
   "join_state": "EXISTS",
   "join_ref": "J118",
   "join_evidence": "media-library-link contract SCION-SOURCE-INGEST-R926.15 on scion-sdk main @ 95d0ec4; emitters on main: hdhomerun-mcp @ 0ffb937 (Recording; CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R008; tests/test_media_link_emission.py::test_a_recorded_movie_carries_the_key_the_contract_mints), media-downloader @ 0429798 (MediaArtifact; CONN-MEDIA-DOWNLOADER-R003; tests/test_media_link_emission.py::test_a_download_carries_the_key_the_contract_mints), audiobookshelf-mcp @ efb257c, owncast-agent @ 4b66b15, rom-manager @ 327541e, jellyfin-mcp @ 800dcef; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameMediaItem (the derived-property row is planned in the gap-ledger, M-11)"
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
   "join_state": "EXISTS",
   "join_ref": "J118",
   "join_evidence": "media-library-link contract SCION-SOURCE-INGEST-R926.15 on scion-sdk main @ 95d0ec4; emitters on main: hdhomerun-mcp @ 0ffb937 (Recording; CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R008; tests/test_media_link_emission.py::test_a_recorded_movie_carries_the_key_the_contract_mints), media-downloader @ 0429798 (MediaArtifact; CONN-MEDIA-DOWNLOADER-R003; tests/test_media_link_emission.py::test_a_download_carries_the_key_the_contract_mints), audiobookshelf-mcp @ efb257c, owncast-agent @ 4b66b15, rom-manager @ 327541e, jellyfin-mcp @ 800dcef; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameMediaItem (the derived-property row is planned in the gap-ledger, M-11)"
  },
  {
   "node": "audiobookshelf-mcp",
   "class": "Library",
   "via": "the audiobooks are their own library with its items",
   "join_state": "EXISTS",
   "join_ref": "J118",
   "join_evidence": "media-library-link contract SCION-SOURCE-INGEST-R926.15 on scion-sdk main @ 95d0ec4; emitters on main: hdhomerun-mcp @ 0ffb937 (Recording; CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R008; tests/test_media_link_emission.py::test_a_recorded_movie_carries_the_key_the_contract_mints), media-downloader @ 0429798 (MediaArtifact; CONN-MEDIA-DOWNLOADER-R003; tests/test_media_link_emission.py::test_a_download_carries_the_key_the_contract_mints), audiobookshelf-mcp @ efb257c, owncast-agent @ 4b66b15, rom-manager @ 327541e, jellyfin-mcp @ 800dcef; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameMediaItem (the derived-property row is planned in the gap-ledger, M-11)"
  },
  {
   "node": "hdhomerun-mcp",
   "class": "MediaItem",
   "via": "the live television captures are media items of the tuners",
   "join_state": "EXISTS",
   "join_ref": "J118",
   "join_evidence": "media-library-link contract SCION-SOURCE-INGEST-R926.15 on scion-sdk main @ 95d0ec4; emitters on main: hdhomerun-mcp @ 0ffb937 (Recording; CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R008; tests/test_media_link_emission.py::test_a_recorded_movie_carries_the_key_the_contract_mints), media-downloader @ 0429798 (MediaArtifact; CONN-MEDIA-DOWNLOADER-R003; tests/test_media_link_emission.py::test_a_download_carries_the_key_the_contract_mints), audiobookshelf-mcp @ efb257c, owncast-agent @ 4b66b15, rom-manager @ 327541e, jellyfin-mcp @ 800dcef; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameMediaItem (the derived-property row is planned in the gap-ledger, M-11)"
  },
  {
   "node": "owncast-agent",
   "class": "MediaItem",
   "via": "the stream archive is media items of the streaming events",
   "join_state": "EXISTS",
   "join_ref": "J118",
   "join_evidence": "media-library-link contract SCION-SOURCE-INGEST-R926.15 on scion-sdk main @ 95d0ec4; emitters on main: hdhomerun-mcp @ 0ffb937 (Recording; CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R008; tests/test_media_link_emission.py::test_a_recorded_movie_carries_the_key_the_contract_mints), media-downloader @ 0429798 (MediaArtifact; CONN-MEDIA-DOWNLOADER-R003; tests/test_media_link_emission.py::test_a_download_carries_the_key_the_contract_mints), audiobookshelf-mcp @ efb257c, owncast-agent @ 4b66b15, rom-manager @ 327541e, jellyfin-mcp @ 800dcef; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameMediaItem (the derived-property row is planned in the gap-ledger, M-11)"
  },
  {
   "node": "rom-manager",
   "class": "MediaItem",
   "via": "the retro collection is organized by its own metadata rules",
   "join_state": "EXISTS",
   "join_ref": "J118",
   "join_evidence": "media-library-link contract SCION-SOURCE-INGEST-R926.15 on scion-sdk main @ 95d0ec4; emitters on main: hdhomerun-mcp @ 0ffb937 (Recording; CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R008; tests/test_media_link_emission.py::test_a_recorded_movie_carries_the_key_the_contract_mints), media-downloader @ 0429798 (MediaArtifact; CONN-MEDIA-DOWNLOADER-R003; tests/test_media_link_emission.py::test_a_download_carries_the_key_the_contract_mints), audiobookshelf-mcp @ efb257c, owncast-agent @ 4b66b15, rom-manager @ 327541e, jellyfin-mcp @ 800dcef; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameMediaItem (the derived-property row is planned in the gap-ledger, M-11)"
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
   "join_state": "EXISTS",
   "join_ref": "J118",
   "join_evidence": "media-library-link contract SCION-SOURCE-INGEST-R926.15 on scion-sdk main @ 95d0ec4; emitters on main: hdhomerun-mcp @ 0ffb937 (Recording; CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R008; tests/test_media_link_emission.py::test_a_recorded_movie_carries_the_key_the_contract_mints), media-downloader @ 0429798 (MediaArtifact; CONN-MEDIA-DOWNLOADER-R003; tests/test_media_link_emission.py::test_a_download_carries_the_key_the_contract_mints), audiobookshelf-mcp @ efb257c, owncast-agent @ 4b66b15, rom-manager @ 327541e, jellyfin-mcp @ 800dcef; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameMediaItem (the derived-property row is planned in the gap-ledger, M-11)"
  },
  {
   "node": "nextcloud-agent",
   "class": "File",
   "via": "the shared files behind the library live in the file hub",
   "join_state": "EXISTS",
   "join_ref": "J118",
   "join_evidence": "media-library-link contract SCION-SOURCE-INGEST-R926.15 on scion-sdk main @ 95d0ec4; emitters on main: hdhomerun-mcp @ 0ffb937 (Recording; CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R008; tests/test_media_link_emission.py::test_a_recorded_movie_carries_the_key_the_contract_mints), media-downloader @ 0429798 (MediaArtifact; CONN-MEDIA-DOWNLOADER-R003; tests/test_media_link_emission.py::test_a_download_carries_the_key_the_contract_mints), audiobookshelf-mcp @ efb257c, owncast-agent @ 4b66b15, rom-manager @ 327541e, jellyfin-mcp @ 800dcef; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameMediaItem (the derived-property row is planned in the gap-ledger, M-11)"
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
 "missing": [],
 "domains": [
  "media",
  "home-and-family"
 ],
 "competency_question": {
  "id": "CQ-UC-Q13",
  "question": "Which classes on the media-library chain have a join on main?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "EXISTS"
    }
   ],
   "collect": "class"
  },
  "expected": [
   "MediaLibrary",
   "AssetInstance",
   "AssetInstance",
   "MediaItem",
   "Library",
   "MediaItem",
   "MediaItem",
   "MediaItem",
   "Transcript",
   "Transcript",
   "Video",
   "Image",
   "Document",
   "SynthesizedAudio",
   "NodeShape",
   "AssociationRule",
   "ClassAssertion",
   "TimeBucket",
   "FederationPlan",
   "ImmichAsset",
   "File"
  ]
 }
}
```

## UC-Q14 — The home network misbehaves: find it, fix it, keep it fixed

**Role:** home IT operator · **Domains:** home-and-family, security, engineering · **Hops:** 16

> The home network is slow and something keeps waking the machines. Which devices, DNS rules and services are involved, what is safe to change, and how do we keep it fixed?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `frigate-mcp` | FrigateEvent | the motion detections are FrigateEvents with their clips | EXISTS · J108 · waits on the engine property declaration |
| 2 | `home-assistant-agent` | Observation | the device state and sensor readings are the home's own observations | EXISTS · J108 · waits on the engine property declaration |
| 3 | `adguard-home-agent` | AdGuardRewrite | the blocking and rewrite rules are the AdGuardRewrite entries | EXISTS · J109 · waits on the engine property declaration |
| 4 | `technitium-dns-mcp` | DnsZone | the internal zones and their records resolve the same names | EXISTS · J044 |
| 5 | `caddy-mcp` | ReverseProxy | the local services are behind the reverse proxy routes | EXISTS · J109 · waits on the engine property declaration |
| 6 | `cloudflare-mcp` | CloudflareOperation | the edge and the public DNS are the cloudflare operations | EXISTS · J109 · waits on the engine property declaration |
| 7 | `fan-manager` | HardwareNode | the thermals and the fans of the boxes are the hardware state | EXISTS · J108 · waits on the engine property declaration |
| 8 | `systems-manager` | SystemService | the packages and services that wake at night are the system state | EXISTS · J108 · waits on the engine property declaration |
| 9 | `tunnel-manager` | Tunnel | the remote-access tunnels are the way in from outside | EXISTS · J109 · waits on the engine property declaration |
| 10 | `grafana-mcp` | Panel | the panels show the traffic and the wakes over time | EXISTS · J115 · waits on the engine property declaration |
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
None remain: every join this question exposes is on main; the steps that wait on the engine property declaration carry that tag in the hop chain above.

### Competency question (executable form)

> Which nodes of the home-network walk are linked on main, and what do they gate?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'EXISTS'; collect `node`. Expected: 16 result(s). The machine-readable form is the `competency_question` block of the metadata below.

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
   "join_state": "EXISTS",
   "join_ref": "J108",
   "join_evidence": "workload-inventory-link contract SCION-SOURCE-INGEST-R926.7 on scion-sdk main @ 95d0ec4; emitters on main: ansible-tower-mcp @ b90f5c2 (Host; CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_host_mints_the_shared_host_key_through_the_contract), home-assistant-agent @ 3aadadf (Device; CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008; tests/test_device_link_emission.py::test_a_device_with_a_hardware_address_carries_both_key_edges), portainer-agent @ 9d92a58, spark-mcp @ a16b94e, objectstore-mcp @ 3b1aa10, fan-manager @ 26782dd; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHost (the derived-property row is planned in the gap-ledger, M-3)"
  },
  {
   "node": "home-assistant-agent",
   "class": "Observation",
   "via": "the device state and sensor readings are the home's own observations",
   "join_state": "EXISTS",
   "join_ref": "J108",
   "join_evidence": "workload-inventory-link contract SCION-SOURCE-INGEST-R926.7 on scion-sdk main @ 95d0ec4; emitters on main: ansible-tower-mcp @ b90f5c2 (Host; CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_host_mints_the_shared_host_key_through_the_contract), home-assistant-agent @ 3aadadf (Device; CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008; tests/test_device_link_emission.py::test_a_device_with_a_hardware_address_carries_both_key_edges), portainer-agent @ 9d92a58, spark-mcp @ a16b94e, objectstore-mcp @ 3b1aa10, fan-manager @ 26782dd; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHost (the derived-property row is planned in the gap-ledger, M-3)"
  },
  {
   "node": "adguard-home-agent",
   "class": "AdGuardRewrite",
   "via": "the blocking and rewrite rules are the AdGuardRewrite entries",
   "join_state": "EXISTS",
   "join_ref": "J109",
   "join_evidence": "network-edge-link contract SCION-SOURCE-INGEST-R926.10 on scion-sdk main @ 95d0ec4; emitters on main: caddy-mcp @ a58cdd7 (Upstream; CONN-CADDY-MCP-R003; tests/test_link_emission.py::test_an_upstream_source_record_mints_the_key_of_its_dial_host), cloudflare-mcp @ 5c7a149 (CloudflareOperation; CONN-CLOUDFLARE-MCP-R026; tests/test_link_emission.py::test_a_record_mints_the_shared_hostname_key_through_the_contract), adguard-home-agent @ a25584b, technitium-dns-mcp @ 8885b7a; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHostname (the derived-property row is planned in the gap-ledger, M-6)"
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
   "join_state": "EXISTS",
   "join_ref": "J109",
   "join_evidence": "network-edge-link contract SCION-SOURCE-INGEST-R926.10 on scion-sdk main @ 95d0ec4; emitters on main: caddy-mcp @ a58cdd7 (Upstream; CONN-CADDY-MCP-R003; tests/test_link_emission.py::test_an_upstream_source_record_mints_the_key_of_its_dial_host), cloudflare-mcp @ 5c7a149 (CloudflareOperation; CONN-CLOUDFLARE-MCP-R026; tests/test_link_emission.py::test_a_record_mints_the_shared_hostname_key_through_the_contract), adguard-home-agent @ a25584b, technitium-dns-mcp @ 8885b7a; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHostname (the derived-property row is planned in the gap-ledger, M-6)"
  },
  {
   "node": "cloudflare-mcp",
   "class": "CloudflareOperation",
   "via": "the edge and the public DNS are the cloudflare operations",
   "join_state": "EXISTS",
   "join_ref": "J109",
   "join_evidence": "network-edge-link contract SCION-SOURCE-INGEST-R926.10 on scion-sdk main @ 95d0ec4; emitters on main: caddy-mcp @ a58cdd7 (Upstream; CONN-CADDY-MCP-R003; tests/test_link_emission.py::test_an_upstream_source_record_mints_the_key_of_its_dial_host), cloudflare-mcp @ 5c7a149 (CloudflareOperation; CONN-CLOUDFLARE-MCP-R026; tests/test_link_emission.py::test_a_record_mints_the_shared_hostname_key_through_the_contract), adguard-home-agent @ a25584b, technitium-dns-mcp @ 8885b7a; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHostname (the derived-property row is planned in the gap-ledger, M-6)"
  },
  {
   "node": "fan-manager",
   "class": "HardwareNode",
   "via": "the thermals and the fans of the boxes are the hardware state",
   "join_state": "EXISTS",
   "join_ref": "J108",
   "join_evidence": "workload-inventory-link contract SCION-SOURCE-INGEST-R926.7 on scion-sdk main @ 95d0ec4; emitters on main: ansible-tower-mcp @ b90f5c2 (Host; CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_host_mints_the_shared_host_key_through_the_contract), home-assistant-agent @ 3aadadf (Device; CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008; tests/test_device_link_emission.py::test_a_device_with_a_hardware_address_carries_both_key_edges), portainer-agent @ 9d92a58, spark-mcp @ a16b94e, objectstore-mcp @ 3b1aa10, fan-manager @ 26782dd; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHost (the derived-property row is planned in the gap-ledger, M-3)"
  },
  {
   "node": "systems-manager",
   "class": "SystemService",
   "via": "the packages and services that wake at night are the system state",
   "join_state": "EXISTS",
   "join_ref": "J108",
   "join_evidence": "workload-inventory-link contract SCION-SOURCE-INGEST-R926.7 on scion-sdk main @ 95d0ec4; emitters on main: ansible-tower-mcp @ b90f5c2 (Host; CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_host_mints_the_shared_host_key_through_the_contract), home-assistant-agent @ 3aadadf (Device; CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008; tests/test_device_link_emission.py::test_a_device_with_a_hardware_address_carries_both_key_edges), portainer-agent @ 9d92a58, spark-mcp @ a16b94e, objectstore-mcp @ 3b1aa10, fan-manager @ 26782dd; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHost (the derived-property row is planned in the gap-ledger, M-3)"
  },
  {
   "node": "tunnel-manager",
   "class": "Tunnel",
   "via": "the remote-access tunnels are the way in from outside",
   "join_state": "EXISTS",
   "join_ref": "J109",
   "join_evidence": "network-edge-link contract SCION-SOURCE-INGEST-R926.10 on scion-sdk main @ 95d0ec4; emitters on main: caddy-mcp @ a58cdd7 (Upstream; CONN-CADDY-MCP-R003; tests/test_link_emission.py::test_an_upstream_source_record_mints_the_key_of_its_dial_host), cloudflare-mcp @ 5c7a149 (CloudflareOperation; CONN-CLOUDFLARE-MCP-R026; tests/test_link_emission.py::test_a_record_mints_the_shared_hostname_key_through_the_contract), adguard-home-agent @ a25584b, technitium-dns-mcp @ 8885b7a; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHostname (the derived-property row is planned in the gap-ledger, M-6)"
  },
  {
   "node": "grafana-mcp",
   "class": "Panel",
   "via": "the panels show the traffic and the wakes over time",
   "join_state": "EXISTS",
   "join_ref": "J115",
   "join_evidence": "service-slo-link contract SCION-SOURCE-INGEST-R926.6 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), grafana-mcp @ 532ba24 (Dashboard; CONN-GRAFANA-MCP-R013; tests/test_service_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), langfuse-agent @ 64129c4, uptime-kuma-agent @ 0795a72, clarity-api @ cc565df, leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no observesService (the derived-property row is planned in the gap-ledger, M-2)"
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
 "missing": [],
 "domains": [
  "home-and-family",
  "security",
  "engineering"
 ],
 "competency_question": {
  "id": "CQ-UC-Q14",
  "question": "Which nodes of the home-network walk are linked on main, and what do they gate?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "EXISTS"
    }
   ],
   "collect": "node"
  },
  "expected": [
   "frigate-mcp",
   "home-assistant-agent",
   "adguard-home-agent",
   "technitium-dns-mcp",
   "caddy-mcp",
   "cloudflare-mcp",
   "fan-manager",
   "systems-manager",
   "tunnel-manager",
   "grafana-mcp",
   "uptime-kuma-agent",
   "medulla-image",
   "medulla-tsdb",
   "medulla-owl-reasoner",
   "medulla-decision-policy",
   "medulla-shacl"
  ]
 }
}
```

## UC-Q15 — The contract wall: what do these statutes and filings obligate us to

**Role:** compliance officer · **Domains:** enterprise-architecture-privacy, finance · **Hops:** 14

> The regulator filed new guidance and our contract wall changed. What do these statutes, filings and contracts obligate us to, by when, and who owns each obligation?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `global-law-connector` | ReferenceTerm | the statutes and guidance are the legal reference set | EXISTS · J110 · waits on the engine property declaration |
| 2 | `legal-peripherals-mcp` | AgencyGuidance | the agency filings and guidance letters are AgencyGuidance documents | EXISTS · J021 |
| 3 | `paperless-ngx-mcp` | PaperlessDocumentReference | the executed contracts are archived references in the document hub | EXISTS · J021 |
| 4 | `stirlingpdf-agent` | PdfOperation | the scanned contracts are normalized through the PDF pipeline | EXISTS · J005 |
| 5 | `medulla-document` | Document | the obligations are cited from governed document spans | EXISTS · J071 |
| 6 | `onetrust-api` | ComplianceIssue | the privacy side of the same filings is the ComplianceIssue set with its assessments | EXISTS · J110 · waits on the engine property declaration |
| 7 | `ciso-assistant-api` | Control | the security controls that answer the obligations are the Control records | EXISTS · J110 · waits on the engine property declaration |
| 8 | `nextcloud-agent` | File | the negotiation drafts and versions are the file hub's files | EXISTS · J112 |
| 9 | `microsoft-agent` | Calendar | the filing deadlines are on the counsel calendar | EXISTS · J116 · waits on the engine property declaration |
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
None remain: every join this question exposes is on main; the steps that wait on the engine property declaration carry that tag in the hop chain above.

### Competency question (executable form)

> Which joins carry the contract wall to its controls, evidence and deadlines on main?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'EXISTS'; collect `join_ref`. Expected: 14 result(s). The machine-readable form is the `competency_question` block of the metadata below.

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
   "join_state": "EXISTS",
   "join_ref": "J110",
   "join_evidence": "control-evidence-link contract SCION-SOURCE-INGEST-R926.12 on scion-sdk main @ 95d0ec4; emitters on main: ciso-assistant-api @ e19cb57 (compliance_assessment; CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_an_assessment_carries_its_framework_slug_and_reference), servicenow-api @ 611fc77 (Incident; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_an_incident_references_the_control_it_evidences); waits on the engine property declaration: medulla core @ c08fdc7 declares no evidencesControl (the derived-property row is planned in the gap-ledger, M-8)"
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
   "join_state": "EXISTS",
   "join_ref": "J110",
   "join_evidence": "control-evidence-link contract SCION-SOURCE-INGEST-R926.12 on scion-sdk main @ 95d0ec4; emitters on main: ciso-assistant-api @ e19cb57 (compliance_assessment; CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_an_assessment_carries_its_framework_slug_and_reference), servicenow-api @ 611fc77 (Incident; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_an_incident_references_the_control_it_evidences); waits on the engine property declaration: medulla core @ c08fdc7 declares no evidencesControl (the derived-property row is planned in the gap-ledger, M-8)"
  },
  {
   "node": "ciso-assistant-api",
   "class": "Control",
   "via": "the security controls that answer the obligations are the Control records",
   "join_state": "EXISTS",
   "join_ref": "J110",
   "join_evidence": "control-evidence-link contract SCION-SOURCE-INGEST-R926.12 on scion-sdk main @ 95d0ec4; emitters on main: ciso-assistant-api @ e19cb57 (compliance_assessment; CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_an_assessment_carries_its_framework_slug_and_reference), servicenow-api @ 611fc77 (Incident; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_an_incident_references_the_control_it_evidences); waits on the engine property declaration: medulla core @ c08fdc7 declares no evidencesControl (the derived-property row is planned in the gap-ledger, M-8)"
  },
  {
   "node": "nextcloud-agent",
   "class": "File",
   "via": "the negotiation drafts and versions are the file hub's files",
   "join_state": "EXISTS",
   "join_ref": "J112",
   "join_evidence": "customer-commitment-link contract SCION-SOURCE-INGEST-R926.8 on scion-sdk main @ 95d0ec4; emitters on main: twenty-mcp @ a248ba6 (Company; CONN-TWENTY-MCP-R003; tests/test_commitment_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), leanix-agent @ 0d74cf2; coversService is declared in medulla core (commercial-v1), so the join carries no engine wait"
  },
  {
   "node": "microsoft-agent",
   "class": "Calendar",
   "via": "the filing deadlines are on the counsel calendar",
   "join_state": "EXISTS",
   "join_ref": "J116",
   "join_evidence": "process-instance-link contract SCION-SOURCE-INGEST-R926.11 on scion-sdk main @ 95d0ec4; emitters on main: camunda-mcp @ fea2785 (CamundaProcessDefinition; CONN-CAMUNDA-MCP-CONNECTOR-CONTENT-R007; tests/test_link_emission.py::test_definitions_of_one_key_share_the_process_key_node), archimate-mcp @ d3d38b2 (ArchimateElement; CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R006; tests/test_link_emission.py::test_an_application_element_mints_the_shared_application_key), leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no loadsProcess (the derived-property row is planned in the gap-ledger, M-7)"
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
 "missing": [],
 "domains": [
  "enterprise-architecture-privacy",
  "finance"
 ],
 "competency_question": {
  "id": "CQ-UC-Q15",
  "question": "Which joins carry the contract wall to its controls, evidence and deadlines on main?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "EXISTS"
    }
   ],
   "collect": "join_ref"
  },
  "expected": [
   "J110",
   "J021",
   "J021",
   "J005",
   "J071",
   "J110",
   "J110",
   "J112",
   "J116",
   "crates/medulla-shacl",
   "crates/medulla-shex: Method::ShexValidate (docs/capabilities.md)",
   "the core mappings on main",
   "crates/medulla-decision-rank",
   "crates/medulla-decision-outcome-types"
  ]
 }
}
```

## UC-Q16 — Write the family history from what survives

**Role:** family historian · **Domains:** home-and-family, science-research, media, identity · **Hops:** 15

> Write the family history from what survives: the tree, the photos, the letters, the recorded voices and the archived web pages. Which claims are sourced, and what is missing?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `gramps-mcp` | Person | the tree is the spine: Persons, Families, Events and Places with their Source citations | EXISTS · J119 · waits on the engine property declaration |
| 2 | `immich-api` | ImmichAsset | the family photos are assets tagged with the people they show | EXISTS · J102 |
| 3 | `world-reference-mcp` | Place | the places and terms are aligned to the reference vocabulary | EXISTS · engine grounding |
| 4 | `scholarx` | Paper | the published genealogies and local histories are the paper set | EXISTS · J021 |
| 5 | `searxng-mcp` | SearchResult | the open web leads are retrieved from the self-hosted engine | EXISTS · J052 |
| 6 | `lucerna-mcp` | SearchResult | the second search surface covers what the first missed | EXISTS · J119 · waits on the engine property declaration |
| 7 | `pulselink-mcp` | SearchResult | the open-web and social research source covers the living memory | EXISTS · J119 · waits on the engine property declaration |
| 8 | `webarchiver` | WebPageScreenshot | the fragile pages are captured with screenshots and link lists | EXISTS · J119 · waits on the engine property declaration |
| 9 | `archivebox-api` | WebSnapshot | the durable captures are the archive snapshots | EXISTS · J119 · waits on the engine property declaration |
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
None remain: every join this question exposes is on main; the steps that wait on the engine property declaration carry that tag in the hop chain above.

### Competency question (executable form)

> Which classes on the family-history chain have a join on main?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'EXISTS'; collect `class`. Expected: 15 result(s). The machine-readable form is the `competency_question` block of the metadata below.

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
   "join_state": "EXISTS",
   "join_ref": "J119",
   "join_evidence": "source-citation-link contract SCION-SOURCE-INGEST-R926.17 on scion-sdk main @ 95d0ec4; emitters on main: archivebox-api @ a70474b (WebSnapshot; CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R012; tests/test_link_emission.py::test_a_snapshot_carries_the_normalized_citation_key), lucerna-mcp @ 648c25f (SearchResult; CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R007; tests/test_link_emission.py::test_a_record_carries_the_normalized_key), webarchiver @ bd181ae, gramps-mcp @ cfa2180, pulselink-mcp @ a7fa510; waits on the engine property declaration: medulla core @ c08fdc7 declares no citesCapture (the derived-property row is planned in the gap-ledger, M-13)"
  },
  {
   "node": "immich-api",
   "class": "ImmichAsset",
   "via": "the family photos are assets tagged with the people they show",
   "join_state": "EXISTS",
   "join_ref": "J102",
   "join_evidence": "identity-alias-links contract SCION-SOURCE-INGEST-R926.13 on scion-sdk main @ 95d0ec4; emitters on main: keycloak-agent @ 4b8a4e6 (User; CONN-KEYCLOAK-AGENT-CONNECTOR-CONTENT-R006; tests/test_link_emission.py::test_a_user_mints_the_shared_person_key_through_the_contract), gramps-mcp @ cfa2180 (Person; CONN-GRAMPS-MCP-CONNECTOR-CONTENT-R006; tests/test_identity_alias_link.py::test_the_email_entry_alone_mints_the_case_folded_key); aliasOf is declared in medulla core (core-foundation-v1 and identity-links-v1), so the join carries no engine wait"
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
   "join_state": "EXISTS",
   "join_ref": "J119",
   "join_evidence": "source-citation-link contract SCION-SOURCE-INGEST-R926.17 on scion-sdk main @ 95d0ec4; emitters on main: archivebox-api @ a70474b (WebSnapshot; CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R012; tests/test_link_emission.py::test_a_snapshot_carries_the_normalized_citation_key), lucerna-mcp @ 648c25f (SearchResult; CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R007; tests/test_link_emission.py::test_a_record_carries_the_normalized_key), webarchiver @ bd181ae, gramps-mcp @ cfa2180, pulselink-mcp @ a7fa510; waits on the engine property declaration: medulla core @ c08fdc7 declares no citesCapture (the derived-property row is planned in the gap-ledger, M-13)"
  },
  {
   "node": "pulselink-mcp",
   "class": "SearchResult",
   "via": "the open-web and social research source covers the living memory",
   "join_state": "EXISTS",
   "join_ref": "J119",
   "join_evidence": "source-citation-link contract SCION-SOURCE-INGEST-R926.17 on scion-sdk main @ 95d0ec4; emitters on main: archivebox-api @ a70474b (WebSnapshot; CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R012; tests/test_link_emission.py::test_a_snapshot_carries_the_normalized_citation_key), lucerna-mcp @ 648c25f (SearchResult; CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R007; tests/test_link_emission.py::test_a_record_carries_the_normalized_key), webarchiver @ bd181ae, gramps-mcp @ cfa2180, pulselink-mcp @ a7fa510; waits on the engine property declaration: medulla core @ c08fdc7 declares no citesCapture (the derived-property row is planned in the gap-ledger, M-13)"
  },
  {
   "node": "webarchiver",
   "class": "WebPageScreenshot",
   "via": "the fragile pages are captured with screenshots and link lists",
   "join_state": "EXISTS",
   "join_ref": "J119",
   "join_evidence": "source-citation-link contract SCION-SOURCE-INGEST-R926.17 on scion-sdk main @ 95d0ec4; emitters on main: archivebox-api @ a70474b (WebSnapshot; CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R012; tests/test_link_emission.py::test_a_snapshot_carries_the_normalized_citation_key), lucerna-mcp @ 648c25f (SearchResult; CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R007; tests/test_link_emission.py::test_a_record_carries_the_normalized_key), webarchiver @ bd181ae, gramps-mcp @ cfa2180, pulselink-mcp @ a7fa510; waits on the engine property declaration: medulla core @ c08fdc7 declares no citesCapture (the derived-property row is planned in the gap-ledger, M-13)"
  },
  {
   "node": "archivebox-api",
   "class": "WebSnapshot",
   "via": "the durable captures are the archive snapshots",
   "join_state": "EXISTS",
   "join_ref": "J119",
   "join_evidence": "source-citation-link contract SCION-SOURCE-INGEST-R926.17 on scion-sdk main @ 95d0ec4; emitters on main: archivebox-api @ a70474b (WebSnapshot; CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R012; tests/test_link_emission.py::test_a_snapshot_carries_the_normalized_citation_key), lucerna-mcp @ 648c25f (SearchResult; CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R007; tests/test_link_emission.py::test_a_record_carries_the_normalized_key), webarchiver @ bd181ae, gramps-mcp @ cfa2180, pulselink-mcp @ a7fa510; waits on the engine property declaration: medulla core @ c08fdc7 declares no citesCapture (the derived-property row is planned in the gap-ledger, M-13)"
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
 "missing": [],
 "domains": [
  "home-and-family",
  "science-research",
  "media",
  "identity"
 ],
 "competency_question": {
  "id": "CQ-UC-Q16",
  "question": "Which classes on the family-history chain have a join on main?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "EXISTS"
    }
   ],
   "collect": "class"
  },
  "expected": [
   "Person",
   "ImmichAsset",
   "Place",
   "Paper",
   "SearchResult",
   "SearchResult",
   "SearchResult",
   "WebPageScreenshot",
   "WebSnapshot",
   "RssFeed",
   "Document",
   "PerceptualHash",
   "Transcript",
   "ClassAssertion",
   "RankedOption"
  ]
 }
}
```

## UC-Q17 — Run the household: meals, money and the week

**Role:** parent · **Domains:** home-and-family, finance · **Hops:** 14

> Plan the week: meals for everyone's diet, the grocery budget, the school runs and the family calendar. What does it cost, and what can we cut?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `mealie-mcp` | MealPlan | the week's meals are a MealPlan of Recipes with Ingredients and a ShoppingList | EXISTS · J117 |
| 2 | `wger-agent` | DailyNutrientSummary | the nutrient summaries and the training load set the diet limits | EXISTS · J117 |
| 3 | `firefly-iii-mcp` | Budget | the grocery budget is the budget spine with its BudgetLimits | EXISTS · J070 |
| 4 | `medulla-finance` | Budget | the budget kernel reads the same budget vocabulary as the ledger | EXISTS · J070 |
| 5 | `medulla-tsdb` | TimeSeries | the grocery price history is a time series as-of the shopping dates | EXISTS · engine grounding |
| 6 | `nextcloud-agent` | CalendarEvent | the family calendar holds the school runs and the activities | EXISTS · J116 · waits on the engine property declaration |
| 7 | `microsoft-agent` | Calendar | the work calendars that collide with the school runs are the Microsoft calendars | EXISTS · J116 · waits on the engine property declaration |
| 8 | `home-assistant-agent` | Event | the home events (the freezer alarm, the filter change) are the household's own events | EXISTS · J108 · waits on the engine property declaration |
| 9 | `weather-observations-mcp` | Prediction | the weather sets the outdoor meals and the school-run risk | EXISTS · engine grounding |
| 10 | `transit-mobility-mcp` | BikeshareStation | the school runs use the transit and bike options when cars fail | EXISTS · engine grounding |
| 11 | `listmonk-api` | SubscriptionList | the family newsletter and the group orders run on the lists | EXISTS · J111 · waits on the engine property declaration |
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
None remain: every join this question exposes is on main; the steps that wait on the engine property declaration carry that tag in the hop chain above.

### Competency question (executable form)

> Which nodes of the household-week walk are linked on main, and what do they gate?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'EXISTS'; collect `node`. Expected: 14 result(s). The machine-readable form is the `competency_question` block of the metadata below.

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
   "join_state": "EXISTS",
   "join_ref": "J117",
   "join_evidence": "meal-nutrition-link contract SCION-SOURCE-INGEST-R926.20 on scion-sdk main @ 95d0ec4; emitters on main: mealie-mcp @ 5d10c7c (MealPlan; CONN-MEALIE-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_recipe_carries_one_normalized_key_per_stated_nutrient), wger-agent @ 5495fcf (NutritionTarget; CONN-WGER-AGENT-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_plan_with_goals_links_its_target_to_one_key_per_goal); requiresNutrient is declared in medulla core (nutrition-v1, with the chain bearerOf . requirementForNutrient), so the join carries no engine wait"
  },
  {
   "node": "wger-agent",
   "class": "DailyNutrientSummary",
   "via": "the nutrient summaries and the training load set the diet limits",
   "join_state": "EXISTS",
   "join_ref": "J117",
   "join_evidence": "meal-nutrition-link contract SCION-SOURCE-INGEST-R926.20 on scion-sdk main @ 95d0ec4; emitters on main: mealie-mcp @ 5d10c7c (MealPlan; CONN-MEALIE-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_recipe_carries_one_normalized_key_per_stated_nutrient), wger-agent @ 5495fcf (NutritionTarget; CONN-WGER-AGENT-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_plan_with_goals_links_its_target_to_one_key_per_goal); requiresNutrient is declared in medulla core (nutrition-v1, with the chain bearerOf . requirementForNutrient), so the join carries no engine wait"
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
   "join_state": "EXISTS",
   "join_ref": "J116",
   "join_evidence": "process-instance-link contract SCION-SOURCE-INGEST-R926.11 on scion-sdk main @ 95d0ec4; emitters on main: camunda-mcp @ fea2785 (CamundaProcessDefinition; CONN-CAMUNDA-MCP-CONNECTOR-CONTENT-R007; tests/test_link_emission.py::test_definitions_of_one_key_share_the_process_key_node), archimate-mcp @ d3d38b2 (ArchimateElement; CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R006; tests/test_link_emission.py::test_an_application_element_mints_the_shared_application_key), leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no loadsProcess (the derived-property row is planned in the gap-ledger, M-7)"
  },
  {
   "node": "microsoft-agent",
   "class": "Calendar",
   "via": "the work calendars that collide with the school runs are the Microsoft calendars",
   "join_state": "EXISTS",
   "join_ref": "J116",
   "join_evidence": "process-instance-link contract SCION-SOURCE-INGEST-R926.11 on scion-sdk main @ 95d0ec4; emitters on main: camunda-mcp @ fea2785 (CamundaProcessDefinition; CONN-CAMUNDA-MCP-CONNECTOR-CONTENT-R007; tests/test_link_emission.py::test_definitions_of_one_key_share_the_process_key_node), archimate-mcp @ d3d38b2 (ArchimateElement; CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R006; tests/test_link_emission.py::test_an_application_element_mints_the_shared_application_key), leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no loadsProcess (the derived-property row is planned in the gap-ledger, M-7)"
  },
  {
   "node": "home-assistant-agent",
   "class": "Event",
   "via": "the home events (the freezer alarm, the filter change) are the household's own events",
   "join_state": "EXISTS",
   "join_ref": "J108",
   "join_evidence": "workload-inventory-link contract SCION-SOURCE-INGEST-R926.7 on scion-sdk main @ 95d0ec4; emitters on main: ansible-tower-mcp @ b90f5c2 (Host; CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_host_mints_the_shared_host_key_through_the_contract), home-assistant-agent @ 3aadadf (Device; CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008; tests/test_device_link_emission.py::test_a_device_with_a_hardware_address_carries_both_key_edges), portainer-agent @ 9d92a58, spark-mcp @ a16b94e, objectstore-mcp @ 3b1aa10, fan-manager @ 26782dd; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHost (the derived-property row is planned in the gap-ledger, M-3)"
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
   "join_state": "EXISTS",
   "join_ref": "J111",
   "join_evidence": "incident-timeline-link contract SCION-SOURCE-INGEST-R926.5 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (Incident, ChangeRequest; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_incidents_and_changes_share_the_number_key_nodes), mattermost-mcp @ e600521 (Channel; CONN-MATTERMOST-MCP-CONNECTOR-CONTENT-R004; tests/test_link_emission.py::test_a_channel_references_the_shared_incident_and_change_key_nodes), listmonk-api @ c7155fa; waits on the engine property declaration: medulla core @ c08fdc7 declares no timelineChannel (the derived-property row is planned in the gap-ledger, M-1)"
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
 "missing": [],
 "domains": [
  "home-and-family",
  "finance"
 ],
 "competency_question": {
  "id": "CQ-UC-Q17",
  "question": "Which nodes of the household-week walk are linked on main, and what do they gate?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "EXISTS"
    }
   ],
   "collect": "node"
  },
  "expected": [
   "mealie-mcp",
   "wger-agent",
   "firefly-iii-mcp",
   "medulla-finance",
   "medulla-tsdb",
   "nextcloud-agent",
   "microsoft-agent",
   "home-assistant-agent",
   "weather-observations-mcp",
   "transit-mobility-mcp",
   "listmonk-api",
   "postiz-agent",
   "medulla-shacl",
   "medulla-decision-rank"
  ]
 }
}
```

## UC-Q18 — Capital allocation under uncertainty

**Role:** CFO · **Domains:** finance, quantum · **Hops:** 22

> Where does the next quarter of capital go — markets, projects or paydown? Rank the options under rate, price and demand uncertainty, and seal what we decided and why.

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `emerald-exchange` | Position | the current positions and their attribution are the market side of the books | EXISTS · J004 |
| 2 | `bellwether-mcp` | MacroPanel | the rate and macro vintages are the panel with its point-in-time series | EXISTS · J112 |
| 3 | `firefly-iii-mcp` | Account | the internal accounts and the cash position are the ledger side | EXISTS · J004 |
| 4 | `erpnext-agent` | DocumentLifecycle | the project budgets and the paydown schedules carry their document lifecycle | EXISTS · J021 |
| 5 | `salesforce-agent` | Opportunity | the demand side: the pipeline opportunities behind the project cases | EXISTS · J112 |
| 6 | `twenty-mcp` | PipelineStage | the second CRM's stage view confirms the same pipeline | EXISTS · J112 |
| 7 | `clarity-api` | ClaritySession | the product usage sessions back the demand signals | EXISTS · J115 · waits on the engine property declaration |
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
None remain: every join this question exposes is on main; the steps that wait on the engine property declaration carry that tag in the hop chain above.

### Competency question (executable form)

> Which joins carry the capital allocation to its sealed decision on main?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'EXISTS'; collect `join_ref`. Expected: 22 result(s). The machine-readable form is the `competency_question` block of the metadata below.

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
   "join_state": "EXISTS",
   "join_ref": "J112",
   "join_evidence": "customer-commitment-link contract SCION-SOURCE-INGEST-R926.8 on scion-sdk main @ 95d0ec4; emitters on main: twenty-mcp @ a248ba6 (Company; CONN-TWENTY-MCP-R003; tests/test_commitment_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), leanix-agent @ 0d74cf2; coversService is declared in medulla core (commercial-v1), so the join carries no engine wait"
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
   "join_state": "EXISTS",
   "join_ref": "J112",
   "join_evidence": "customer-commitment-link contract SCION-SOURCE-INGEST-R926.8 on scion-sdk main @ 95d0ec4; emitters on main: twenty-mcp @ a248ba6 (Company; CONN-TWENTY-MCP-R003; tests/test_commitment_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), leanix-agent @ 0d74cf2; coversService is declared in medulla core (commercial-v1), so the join carries no engine wait"
  },
  {
   "node": "twenty-mcp",
   "class": "PipelineStage",
   "via": "the second CRM's stage view confirms the same pipeline",
   "join_state": "EXISTS",
   "join_ref": "J112",
   "join_evidence": "customer-commitment-link contract SCION-SOURCE-INGEST-R926.8 on scion-sdk main @ 95d0ec4; emitters on main: twenty-mcp @ a248ba6 (Company; CONN-TWENTY-MCP-R003; tests/test_commitment_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), leanix-agent @ 0d74cf2; coversService is declared in medulla core (commercial-v1), so the join carries no engine wait"
  },
  {
   "node": "clarity-api",
   "class": "ClaritySession",
   "via": "the product usage sessions back the demand signals",
   "join_state": "EXISTS",
   "join_ref": "J115",
   "join_evidence": "service-slo-link contract SCION-SOURCE-INGEST-R926.6 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), grafana-mcp @ 532ba24 (Dashboard; CONN-GRAFANA-MCP-R013; tests/test_service_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), langfuse-agent @ 64129c4, uptime-kuma-agent @ 0795a72, clarity-api @ cc565df, leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no observesService (the derived-property row is planned in the gap-ledger, M-2)"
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
 "missing": [],
 "domains": [
  "finance",
  "quantum"
 ],
 "competency_question": {
  "id": "CQ-UC-Q18",
  "question": "Which joins carry the capital allocation to its sealed decision on main?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "EXISTS"
    }
   ],
   "collect": "join_ref"
  },
  "expected": [
   "J004",
   "J112",
   "J004",
   "J021",
   "J112",
   "J112",
   "J115",
   "J073",
   "J073",
   "crates/medulla-finance-quant: pricing, factor and optimizer kernels (specs/finance-primitives)",
   "crates/medulla-quantum-*: deterministic planner, proposal only",
   "crates/medulla-tsdb",
   "crates/medulla-mining",
   "crates/medulla-federation",
   "crates/medulla-virtual-graph",
   "the core mappings on main (finance-v1)",
   "crates/medulla-shacl",
   "crates/medulla-decision-policy",
   "crates/medulla-decision-rank",
   "crates/medulla-decision-outcome-types",
   "J071",
   "J021"
  ]
 }
}
```

## UC-Q19 — The process is leaking: mine where the work really goes

**Role:** operations analyst · **Domains:** data-platforms, engineering · **Hops:** 22

> Our service and change processes keep missing their targets. Mine the event logs: where does the work really go, which steps deviate, and what do we change first?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `camunda-mcp` | BpmnDefinitions | the process models are the BPMN definitions with their lanes and gateways | EXISTS · J021 |
| 2 | `servicenow-api` | Incident | the incident and change records are the served-side events | EXISTS · J021 |
| 3 | `atlassian-agent` | Issue | the delivery work items carry the hand-offs | EXISTS · J003 |
| 4 | `plane-agent` | Cycle | the cycle history shows the planned versus actual flow | EXISTS · J003 |
| 5 | `kafka-mcp` | Topic | the event streams of the tools are the topics with their consumer groups | EXISTS · J052 |
| 6 | `sql-mcp` | DatabaseTable | the tool databases hold the audit tables the mining reads | EXISTS · J113 · waits on the engine property declaration |
| 7 | `langfuse-agent` | Observation | the agent-side runs are the observations with their scores | EXISTS · J115 · waits on the engine property declaration |
| 8 | `data-science-mcp` | Dataset | the mined event log is assembled as a dataset with its splits | EXISTS · engine grounding |
| 9 | `grafana-mcp` | Panel | the process KPIs are the panels the changes must move | EXISTS · J115 · waits on the engine property declaration |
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
| 20 | `mattermost-mcp` | Channel | the findings go to the process owners' channels | EXISTS · J111 · waits on the engine property declaration |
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
None remain: every join this question exposes is on main; the steps that wait on the engine property declaration carry that tag in the hop chain above.

### Competency question (executable form)

> Which classes on the process-mining chain have a join on main?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'EXISTS'; collect `class`. Expected: 22 result(s). The machine-readable form is the `competency_question` block of the metadata below.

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
   "join_state": "EXISTS",
   "join_ref": "J113",
   "join_evidence": "code-data-link contract SCION-SOURCE-INGEST-R926.9 on scion-sdk main @ 95d0ec4; emitters on main: sql-mcp @ c42ec95 (DatabaseTable; CONN-SQL-MCP-CONNECTOR-CONTENT-R009; tests/test_link_emission.py::test_a_table_carries_the_normalized_key_of_each_contract), vector-mcp @ 0eee79d (VectorCollection; CONN-VECTOR-MCP-CONNECTOR-CONTENT-R003; tests/test_link_emission.py::test_a_collection_carries_the_normalized_key_of_its_store_and_name); waits on the engine property declaration: medulla core @ c08fdc7 declares no readsData (only readsDataset for transformation runs; the derived-property row is planned in the gap-ledger, M-5)"
  },
  {
   "node": "langfuse-agent",
   "class": "Observation",
   "via": "the agent-side runs are the observations with their scores",
   "join_state": "EXISTS",
   "join_ref": "J115",
   "join_evidence": "service-slo-link contract SCION-SOURCE-INGEST-R926.6 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), grafana-mcp @ 532ba24 (Dashboard; CONN-GRAFANA-MCP-R013; tests/test_service_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), langfuse-agent @ 64129c4, uptime-kuma-agent @ 0795a72, clarity-api @ cc565df, leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no observesService (the derived-property row is planned in the gap-ledger, M-2)"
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
   "join_state": "EXISTS",
   "join_ref": "J115",
   "join_evidence": "service-slo-link contract SCION-SOURCE-INGEST-R926.6 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), grafana-mcp @ 532ba24 (Dashboard; CONN-GRAFANA-MCP-R013; tests/test_service_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), langfuse-agent @ 64129c4, uptime-kuma-agent @ 0795a72, clarity-api @ cc565df, leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no observesService (the derived-property row is planned in the gap-ledger, M-2)"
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
   "join_state": "EXISTS",
   "join_ref": "J111",
   "join_evidence": "incident-timeline-link contract SCION-SOURCE-INGEST-R926.5 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (Incident, ChangeRequest; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_incidents_and_changes_share_the_number_key_nodes), mattermost-mcp @ e600521 (Channel; CONN-MATTERMOST-MCP-CONNECTOR-CONTENT-R004; tests/test_link_emission.py::test_a_channel_references_the_shared_incident_and_change_key_nodes), listmonk-api @ c7155fa; waits on the engine property declaration: medulla core @ c08fdc7 declares no timelineChannel (the derived-property row is planned in the gap-ledger, M-1)"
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
 "missing": [],
 "domains": [
  "data-platforms",
  "engineering"
 ],
 "competency_question": {
  "id": "CQ-UC-Q19",
  "question": "Which classes on the process-mining chain have a join on main?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "EXISTS"
    }
   ],
   "collect": "class"
  },
  "expected": [
   "BpmnDefinitions",
   "Incident",
   "Issue",
   "Cycle",
   "Topic",
   "DatabaseTable",
   "Observation",
   "Dataset",
   "Panel",
   "DocumentLifecycleState",
   "ProcessDeviation",
   "TimeBucket",
   "VirtualMapping",
   "FederationPlan",
   "NodeShape",
   "Document",
   "HardConstraint",
   "RankedOption",
   "Outcome",
   "Channel",
   "UptimeMonitor",
   "ClassAssertion"
  ]
 }
}
```

## UC-Q20 — One change, every consequence: ship it or revert it

**Role:** platform architect · **Domains:** engineering, enterprise-architecture-privacy · **Hops:** 32

> A platform change touched the build, the deploy path and a governing specification. Walk it from the commit to the sealed verdict: ship, stage or revert — and prove the specs, the proofs and the post-deploy state agree.

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `github-agent` | PullRequest | the change starts as a pull request with its commits | EXISTS · J003 |
| 2 | `gitlab-api` | MergeRequest | the mirrored merge request carries the pipeline checks | EXISTS · J003 |
| 3 | `repository-manager` | GitRepository | the checked-out repository is the GitRepository with its worktrees | EXISTS · J003 |
| 4 | `dockerhub-api` | ContainerImage | the built image is published with its access tokens and vulnerabilities | EXISTS · J017 |
| 5 | `lgtm-mcp` | Alert | the analysis gate reports its alerts on the changed files | EXISTS · J106 · waits on the engine property declaration |
| 6 | `medulla-repository-index` | CodeEntity | the changed symbols are indexed code entities of the repository | INFERRABLE · J083 |
| 7 | `medulla-repository-ingest` | IngestEnvelope | the index commits entities and bridge edges in one scoped envelope | EXISTS · engine grounding |
| 8 | `medulla-sdlc` | ControlGate | the change verdict is a ControlGate verdict of the lifecycle | EXISTS · engine grounding |
| 9 | `medulla-prover` | Claim | the migration claim is justified by the prover | EXISTS · engine grounding |
| 10 | `lean-mcp` | Theorem | the theorem is checked with lean_check; the engine never spawns the toolchain | EXISTS · engine grounding |
| 11 | `aris-mcp` | EpcBusinessRule | the process rule the change touches is an EPC business rule | EXISTS · J021 |
| 12 | `leanix-agent` | FactSheet | the affected application's fact sheet carries its dependencies | EXISTS · J116 · waits on the engine property declaration |
| 13 | `egeria-mcp` | GovernanceRule | the metadata governance rule behind the spec is the GovernanceRule | EXISTS · engine grounding |
| 14 | `plane-agent` | Issue | the delivery work items of the change are plane Issues | EXISTS · J003 |
| 15 | `atlassian-agent` | ConfluencePage | the runbook and the decision record are ConfluencePages | EXISTS · J112 |
| 16 | `servicenow-api` | Change | the change record on the CMDB application is the served-side anchor | EXISTS · J021 |
| 17 | `mattermost-mcp` | Channel | the timeline is posted to the response channels | EXISTS · J111 · waits on the engine property declaration |
| 18 | `uptime-kuma-agent` | UptimeMonitor | the post-deploy monitors show whether the services stayed up | EXISTS · J052 |
| 19 | `grafana-mcp` | Panel | the platform metrics panels show the deploy effect | EXISTS · J115 · waits on the engine property declaration |
| 20 | `langfuse-agent` | Generation | the agent-run behaviour on the new version is the observation set | EXISTS · J115 · waits on the engine property declaration |
| 21 | `salesforce-agent` | Contract | the customer contracts at risk are the Contract records | EXISTS · J112 |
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
None remain: every join this question exposes is on main; the steps that wait on the engine property declaration carry that tag in the hop chain above.

### Competency question (executable form)

> Which nodes of the ship-or-revert walk are linked on main, and what do they gate?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'EXISTS'; collect `node`. Expected: 31 result(s). The machine-readable form is the `competency_question` block of the metadata below.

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
   "join_state": "EXISTS",
   "join_ref": "J106",
   "join_evidence": "secret-repo-reference contract SCION-SOURCE-INGEST-R926.14 on scion-sdk main @ 95d0ec4; emitters on main: github-agent @ 077199c (Repository; CONN-GITHUB-AGENT-CONNECTOR-CONTENT-R011; tests/test_secret_repo_link.py::test_repository_edge_mints_the_shared_key_through_the_contract), openbao-mcp @ d2d4eaa (SecretMount; CONN-OPENBAO-MCP-CONNECTOR-CONTENT-R007; tests/test_secret_repo_link.py::test_mount_edge_mints_the_shared_key_through_the_contract), lgtm-mcp @ cbd4cb1 (Alert; CONN-LGTM-MCP-CONNECTOR-CONTENT-R004); waits on the engine property declaration: medulla core @ c08fdc7 declares no securesRepository (the derived-property row is planned in the gap-ledger, M-10)"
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
   "join_state": "EXISTS",
   "join_ref": "J116",
   "join_evidence": "process-instance-link contract SCION-SOURCE-INGEST-R926.11 on scion-sdk main @ 95d0ec4; emitters on main: camunda-mcp @ fea2785 (CamundaProcessDefinition; CONN-CAMUNDA-MCP-CONNECTOR-CONTENT-R007; tests/test_link_emission.py::test_definitions_of_one_key_share_the_process_key_node), archimate-mcp @ d3d38b2 (ArchimateElement; CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R006; tests/test_link_emission.py::test_an_application_element_mints_the_shared_application_key), leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no loadsProcess (the derived-property row is planned in the gap-ledger, M-7)"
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
   "join_state": "EXISTS",
   "join_ref": "J112",
   "join_evidence": "customer-commitment-link contract SCION-SOURCE-INGEST-R926.8 on scion-sdk main @ 95d0ec4; emitters on main: twenty-mcp @ a248ba6 (Company; CONN-TWENTY-MCP-R003; tests/test_commitment_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), leanix-agent @ 0d74cf2; coversService is declared in medulla core (commercial-v1), so the join carries no engine wait"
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
   "join_state": "EXISTS",
   "join_ref": "J111",
   "join_evidence": "incident-timeline-link contract SCION-SOURCE-INGEST-R926.5 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (Incident, ChangeRequest; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_incidents_and_changes_share_the_number_key_nodes), mattermost-mcp @ e600521 (Channel; CONN-MATTERMOST-MCP-CONNECTOR-CONTENT-R004; tests/test_link_emission.py::test_a_channel_references_the_shared_incident_and_change_key_nodes), listmonk-api @ c7155fa; waits on the engine property declaration: medulla core @ c08fdc7 declares no timelineChannel (the derived-property row is planned in the gap-ledger, M-1)"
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
   "join_state": "EXISTS",
   "join_ref": "J115",
   "join_evidence": "service-slo-link contract SCION-SOURCE-INGEST-R926.6 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), grafana-mcp @ 532ba24 (Dashboard; CONN-GRAFANA-MCP-R013; tests/test_service_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), langfuse-agent @ 64129c4, uptime-kuma-agent @ 0795a72, clarity-api @ cc565df, leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no observesService (the derived-property row is planned in the gap-ledger, M-2)"
  },
  {
   "node": "langfuse-agent",
   "class": "Generation",
   "via": "the agent-run behaviour on the new version is the observation set",
   "join_state": "EXISTS",
   "join_ref": "J115",
   "join_evidence": "service-slo-link contract SCION-SOURCE-INGEST-R926.6 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), grafana-mcp @ 532ba24 (Dashboard; CONN-GRAFANA-MCP-R013; tests/test_service_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), langfuse-agent @ 64129c4, uptime-kuma-agent @ 0795a72, clarity-api @ cc565df, leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no observesService (the derived-property row is planned in the gap-ledger, M-2)"
  },
  {
   "node": "salesforce-agent",
   "class": "Contract",
   "via": "the customer contracts at risk are the Contract records",
   "join_state": "EXISTS",
   "join_ref": "J112",
   "join_evidence": "customer-commitment-link contract SCION-SOURCE-INGEST-R926.8 on scion-sdk main @ 95d0ec4; emitters on main: twenty-mcp @ a248ba6 (Company; CONN-TWENTY-MCP-R003; tests/test_commitment_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), leanix-agent @ 0d74cf2; coversService is declared in medulla core (commercial-v1), so the join carries no engine wait"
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
 "missing": [],
 "domains": [
  "engineering",
  "enterprise-architecture-privacy"
 ],
 "competency_question": {
  "id": "CQ-UC-Q20",
  "question": "Which nodes of the ship-or-revert walk are linked on main, and what do they gate?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "EXISTS"
    }
   ],
   "collect": "node"
  },
  "expected": [
   "github-agent",
   "gitlab-api",
   "repository-manager",
   "dockerhub-api",
   "lgtm-mcp",
   "medulla-repository-ingest",
   "medulla-sdlc",
   "medulla-prover",
   "lean-mcp",
   "aris-mcp",
   "leanix-agent",
   "egeria-mcp",
   "plane-agent",
   "atlassian-agent",
   "servicenow-api",
   "mattermost-mcp",
   "uptime-kuma-agent",
   "grafana-mcp",
   "langfuse-agent",
   "salesforce-agent",
   "medulla-document",
   "medulla-shacl",
   "medulla-shex",
   "medulla-owl-reasoner",
   "medulla-federation",
   "medulla-virtual-graph",
   "medulla-tsdb",
   "medulla-mining",
   "medulla-decision-rank",
   "medulla-decision-policy",
   "medulla-decision-outcomes"
  ]
 }
}
```

## UC-Q21 — An executive leaves today: offboard without breaking anything

**Role:** IT and compliance lead · **Domains:** identity, security, enterprise-architecture-privacy · **Hops:** 22

> An executive is leaving today. Which accounts, tokens, vault items, files, contracts and controls are still keyed to that person, what does the offboarding policy require, and close it without breaking a running service.

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `microsoft-agent` | User | the departing executive's directory account; M365 is the employment system of record | EXISTS · J102 |
| 2 | `keycloak-agent` | User | the same executive is a User of the IdP realm that mints their sessions | EXISTS · J040 |
| 3 | `okta-agent` | User | the federated IdP carries the same population; their sessions and factors are governed by Policy | EXISTS · J027 |
| 4 | `vaultwarden-mcp` | VaultwardenLoginItem | the personal vault logins keyed to them | EXISTS · J017 |
| 5 | `openbao-mcp` | Credential | the service credentials they administered in the secret store | EXISTS · J052 |
| 6 | `github-agent` | Person | their code authorship and the deploy tokens keyed to them | EXISTS · J102 |
| 7 | `dockerhub-api` | AccessToken | the registry tokens they hold publish container images | EXISTS · J017 |
| 8 | `container-manager-mcp` | Deployment | the workloads their tokens push run as Deployments | EXISTS · J107 · waits on the engine property declaration |
| 9 | `portainer-agent` | Container | the platform inventory shows the same Containers on their Endpoints | EXISTS · J108 · waits on the engine property declaration |
| 10 | `tunnel-manager` | SshKey | the SSH keys and tunnels they opened remain | EXISTS · J049 |
| 11 | `nextcloud-agent` | FileVersion | the files and versions they own or shared | EXISTS · J023 |
| 12 | `onetrust-api` | DataSubjectRequest | the data-subject requests and consents that name them | EXISTS · J062 |
| 13 | `ciso-assistant-api` | Control | the offboarding controls — access review, token rotation, handover — are Framework Controls | EXISTS · J110 · waits on the engine property declaration |
| 14 | `legal-peripherals-mcp` | Obligation | the obligations that survive departure: NDA, IP assignment, handover | EXISTS · J021 |
| 15 | `servicenow-api` | KnowledgeArticle | the handover knowledge articles they authored | EXISTS · J021 |
| 16 | `mattermost-mcp` | Channel | the offboarding timeline posts to the response Channel of the Team | EXISTS · J111 · waits on the engine property declaration |
| 17 | `medulla-owl-reasoner` | ClassAssertion | the departure closure (person to accounts to tokens to workloads to data) is a transitive access chain | EXISTS · engine grounding |
| 18 | `medulla-shacl` | NodeShape | every account carries an owner, a rotation and a revocation or the shape rejects the state | EXISTS · engine grounding |
| 19 | `medulla-prover` | Claim | the rotation order never leaves a running service without a valid credential: the prover checks the claim | EXISTS · engine grounding |
| 20 | `medulla-decision-policy` | HardConstraint | the offboarding policy's hard constraints: no orphaned credentials, no shared logins left behind | EXISTS · engine grounding |
| 21 | `medulla-decision-outcomes` | Outcome | the offboarding verdict and what was revoked are sealed as decision outcomes | EXISTS · engine grounding |
| 22 | `medulla-document` | Document | the offboarding packet and the handover record are documents with spans | EXISTS · J071 |

### Checks

- **OWL** — the departure closure is materialized through the identity and access vocabulary (identity-v1)
- **SHACL** — every account has an owner, a rotation and a revocation; the commit-path guard rejects a violating state
- **Lean** — the rotation order provably never leaves a running service without a valid credential (medulla-prover claim through the lean-mcp transport)

### Actions (each with its approval step)

1. rotate the tokens and revoke the vault copies — *approval:* the security lead approves each rotation; the vault owner is notified
2. revoke sessions and factor challenges in both IdPs — *approval:* the identity owner approves; the service owner co-signs
3. close the directory account and hand over the files and knowledge articles — *approval:* the IT lead approves the closure; the department head accepts the handover
4. file the offboarding verdict and post the timeline — *approval:* the compliance officer accepts the control verdicts

### Agent graph

1. identity agent walks the directory account through both IdPs and assembles the reachability query
2. secret agent proposes the rotation order and stages the secret-store writes (human approval gate)
3. platform agent rolls the affected workloads and closes the tunnels (human approval gate)
4. compliance agent files the obligations, the control verdicts and the timeline (human approval gate)

### Missing joins this question exposes
None remain: every join this question exposes is on main; the steps that wait on the engine property declaration carry that tag in the hop chain above.

### Competency question (executable form)

> Which joins carry the offboarding chain from the directory account to the sealed verdict on main?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'EXISTS'; collect `join_ref`. Expected: 22 result(s). The machine-readable form is the `competency_question` block of the metadata below.

```json
{
 "id": "UC-Q21",
 "title": "An executive leaves today: offboard without breaking anything",
 "role": "IT and compliance lead",
 "showcase": null,
 "question": "An executive is leaving today. Which accounts, tokens, vault items, files, contracts and controls are still keyed to that person, what does the offboarding policy require, and close it without breaking a running service.",
 "hops": [
  {
   "node": "microsoft-agent",
   "class": "User",
   "via": "the departing executive's directory account; M365 is the employment system of record",
   "join_state": "EXISTS",
   "join_ref": "J102",
   "join_evidence": "identity-alias-links contract SCION-SOURCE-INGEST-R926.13 on scion-sdk main @ 95d0ec4; emitters on main: keycloak-agent @ 4b8a4e6 (User; CONN-KEYCLOAK-AGENT-CONNECTOR-CONTENT-R006; tests/test_link_emission.py::test_a_user_mints_the_shared_person_key_through_the_contract), gramps-mcp @ cfa2180 (Person; CONN-GRAMPS-MCP-CONNECTOR-CONTENT-R006; tests/test_identity_alias_link.py::test_the_email_entry_alone_mints_the_case_folded_key); aliasOf is declared in medulla core (core-foundation-v1 and identity-links-v1), so the join carries no engine wait"
  },
  {
   "node": "keycloak-agent",
   "class": "User",
   "via": "the same executive is a User of the IdP realm that mints their sessions",
   "join_state": "EXISTS",
   "join_ref": "J040",
   "join_evidence": "connector ontology packs subClassOf core:Person (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "okta-agent",
   "class": "User",
   "via": "the federated IdP carries the same population; their sessions and factors are governed by Policy",
   "join_state": "EXISTS",
   "join_ref": "J027",
   "join_evidence": "connector ontology packs subClassOf core:IdentityUser (identity-v1); mapping exists on main"
  },
  {
   "node": "vaultwarden-mcp",
   "class": "VaultwardenLoginItem",
   "via": "the personal vault logins keyed to them",
   "join_state": "EXISTS",
   "join_ref": "J017",
   "join_evidence": "connector ontology packs subClassOf core:Credential (hr-v1); mapping exists on main"
  },
  {
   "node": "openbao-mcp",
   "class": "Credential",
   "via": "the service credentials they administered in the secret store",
   "join_state": "EXISTS",
   "join_ref": "J052",
   "join_evidence": "connector ontology packs subClassOf core:Server (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "github-agent",
   "class": "Person",
   "via": "their code authorship and the deploy tokens keyed to them",
   "join_state": "EXISTS",
   "join_ref": "J102",
   "join_evidence": "identity-alias-links contract SCION-SOURCE-INGEST-R926.13 on scion-sdk main @ 95d0ec4; emitters on main: keycloak-agent @ 4b8a4e6 (User; CONN-KEYCLOAK-AGENT-CONNECTOR-CONTENT-R006; tests/test_link_emission.py::test_a_user_mints_the_shared_person_key_through_the_contract), gramps-mcp @ cfa2180 (Person; CONN-GRAMPS-MCP-CONNECTOR-CONTENT-R006; tests/test_identity_alias_link.py::test_the_email_entry_alone_mints_the_case_folded_key); aliasOf is declared in medulla core (core-foundation-v1 and identity-links-v1), so the join carries no engine wait"
  },
  {
   "node": "dockerhub-api",
   "class": "AccessToken",
   "via": "the registry tokens they hold publish container images",
   "join_state": "EXISTS",
   "join_ref": "J017",
   "join_evidence": "connector ontology packs subClassOf core:Credential (hr-v1); mapping exists on main"
  },
  {
   "node": "container-manager-mcp",
   "class": "Deployment",
   "via": "the workloads their tokens push run as Deployments",
   "join_state": "EXISTS",
   "join_ref": "J107",
   "join_evidence": "workload-identity-link contract SCION-SOURCE-INGEST-R926.18 on scion-sdk main @ 95d0ec4; emitters on main: keycloak-agent @ 4b8a4e6 (Client; CONN-KEYCLOAK-AGENT-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_client_mints_the_shared_app_key_through_the_contract), portainer-agent @ 9d92a58 (Stack; CONN-PORTAINER-AGENT-CONNECTOR-CONTENT-R009; tests/test_link_emission.py::test_a_stack_references_the_shared_app_key_through_its_app_id_entry), okta-agent @ 60ba7ae (Application; CONN-OKTA-AGENT-CONNECTOR-CONTENT-R005); waits on the engine property declaration: medulla core @ c08fdc7 declares no protectedByApp (the derived-property row is planned in the gap-ledger, M-14)"
  },
  {
   "node": "portainer-agent",
   "class": "Container",
   "via": "the platform inventory shows the same Containers on their Endpoints",
   "join_state": "EXISTS",
   "join_ref": "J108",
   "join_evidence": "workload-inventory-link contract SCION-SOURCE-INGEST-R926.7 on scion-sdk main @ 95d0ec4; emitters on main: ansible-tower-mcp @ b90f5c2 (Host; CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_host_mints_the_shared_host_key_through_the_contract), home-assistant-agent @ 3aadadf (Device; CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008; tests/test_device_link_emission.py::test_a_device_with_a_hardware_address_carries_both_key_edges), portainer-agent @ 9d92a58, spark-mcp @ a16b94e, objectstore-mcp @ 3b1aa10, fan-manager @ 26782dd; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHost (the derived-property row is planned in the gap-ledger, M-3)"
  },
  {
   "node": "tunnel-manager",
   "class": "SshKey",
   "via": "the SSH keys and tunnels they opened remain",
   "join_state": "EXISTS",
   "join_ref": "J049",
   "join_evidence": "connector ontology packs subClassOf core:Resource (software-v1); mapping exists on main"
  },
  {
   "node": "nextcloud-agent",
   "class": "FileVersion",
   "via": "the files and versions they own or shared",
   "join_state": "EXISTS",
   "join_ref": "J023",
   "join_evidence": "connector ontology packs subClassOf core:File (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "onetrust-api",
   "class": "DataSubjectRequest",
   "via": "the data-subject requests and consents that name them",
   "join_state": "EXISTS",
   "join_ref": "J062",
   "join_evidence": "connector ontology packs subClassOf core:Task (service_operations-v1); mapping exists on main"
  },
  {
   "node": "ciso-assistant-api",
   "class": "Control",
   "via": "the offboarding controls \u2014 access review, token rotation, handover \u2014 are Framework Controls",
   "join_state": "EXISTS",
   "join_ref": "J110",
   "join_evidence": "control-evidence-link contract SCION-SOURCE-INGEST-R926.12 on scion-sdk main @ 95d0ec4; emitters on main: ciso-assistant-api @ e19cb57 (compliance_assessment; CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_an_assessment_carries_its_framework_slug_and_reference), servicenow-api @ 611fc77 (Incident; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_an_incident_references_the_control_it_evidences); waits on the engine property declaration: medulla core @ c08fdc7 declares no evidencesControl (the derived-property row is planned in the gap-ledger, M-8)"
  },
  {
   "node": "legal-peripherals-mcp",
   "class": "Obligation",
   "via": "the obligations that survive departure: NDA, IP assignment, handover",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "servicenow-api",
   "class": "KnowledgeArticle",
   "via": "the handover knowledge articles they authored",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "mattermost-mcp",
   "class": "Channel",
   "via": "the offboarding timeline posts to the response Channel of the Team",
   "join_state": "EXISTS",
   "join_ref": "J111",
   "join_evidence": "incident-timeline-link contract SCION-SOURCE-INGEST-R926.5 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (Incident, ChangeRequest; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_incidents_and_changes_share_the_number_key_nodes), mattermost-mcp @ e600521 (Channel; CONN-MATTERMOST-MCP-CONNECTOR-CONTENT-R004; tests/test_link_emission.py::test_a_channel_references_the_shared_incident_and_change_key_nodes), listmonk-api @ c7155fa; waits on the engine property declaration: medulla core @ c08fdc7 declares no timelineChannel (the derived-property row is planned in the gap-ledger, M-1)"
  },
  {
   "node": "medulla-owl-reasoner",
   "class": "ClassAssertion",
   "via": "the departure closure (person to accounts to tokens to workloads to data) is a transitive access chain",
   "join_state": "EXISTS",
   "join_ref": "the core mappings on main: identity-v1 and the access vocabulary",
   "join_evidence": "the core mappings on main: identity-v1 and the access vocabulary"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every account carries an owner, a rotation and a revocation or the shape rejects the state",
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
   "node": "medulla-decision-policy",
   "class": "HardConstraint",
   "via": "the offboarding policy's hard constraints: no orphaned credentials, no shared logins left behind",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-policy: bounded exact solve (specs/decision-engine)",
   "join_evidence": "crates/medulla-decision-policy: bounded exact solve (specs/decision-engine)"
  },
  {
   "node": "medulla-decision-outcomes",
   "class": "Outcome",
   "via": "the offboarding verdict and what was revoked are sealed as decision outcomes",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-outcome-types: outcomes, guards and trust marks (specs/decision-engine)",
   "join_evidence": "crates/medulla-decision-outcome-types: outcomes, guards and trust marks (specs/decision-engine)"
  },
  {
   "node": "medulla-document",
   "class": "Document",
   "via": "the offboarding packet and the handover record are documents with spans",
   "join_state": "EXISTS",
   "join_ref": "J071",
   "join_evidence": "capability classes and connector superclasses both name core:Document on main"
  }
 ],
 "hop_count": 22,
 "checks": [
  {
   "layer": "OWL",
   "what": "the departure closure is materialized through the identity and access vocabulary (identity-v1)"
  },
  {
   "layer": "SHACL",
   "what": "every account has an owner, a rotation and a revocation; the commit-path guard rejects a violating state"
  },
  {
   "layer": "Lean",
   "what": "the rotation order provably never leaves a running service without a valid credential (medulla-prover claim through the lean-mcp transport)"
  }
 ],
 "actions": [
  {
   "action": "rotate the tokens and revoke the vault copies",
   "approval": "the security lead approves each rotation; the vault owner is notified"
  },
  {
   "action": "revoke sessions and factor challenges in both IdPs",
   "approval": "the identity owner approves; the service owner co-signs"
  },
  {
   "action": "close the directory account and hand over the files and knowledge articles",
   "approval": "the IT lead approves the closure; the department head accepts the handover"
  },
  {
   "action": "file the offboarding verdict and post the timeline",
   "approval": "the compliance officer accepts the control verdicts"
  }
 ],
 "agents": [
  "identity agent walks the directory account through both IdPs and assembles the reachability query",
  "secret agent proposes the rotation order and stages the secret-store writes (human approval gate)",
  "platform agent rolls the affected workloads and closes the tunnels (human approval gate)",
  "compliance agent files the obligations, the control verdicts and the timeline (human approval gate)"
 ],
 "missing": [],
 "domains": [
  "identity",
  "security",
  "enterprise-architecture-privacy"
 ],
 "competency_question": {
  "id": "CQ-UC-Q21",
  "question": "Which joins carry the offboarding chain from the directory account to the sealed verdict on main?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "EXISTS"
    }
   ],
   "collect": "join_ref"
  },
  "expected": [
   "J102",
   "J040",
   "J027",
   "J017",
   "J052",
   "J102",
   "J017",
   "J107",
   "J108",
   "J049",
   "J023",
   "J062",
   "J110",
   "J021",
   "J021",
   "J111",
   "the core mappings on main: identity-v1 and the access vocabulary",
   "crates/medulla-shacl: Method::ShaclValidate and the commit-write guard (docs/capabilities.md)",
   "crates/medulla-prover: Method::JustifyClaim with the lean-mcp client adapter (specs/lean-justification-engine)",
   "crates/medulla-decision-policy: bounded exact solve (specs/decision-engine)",
   "crates/medulla-decision-outcome-types: outcomes, guards and trust marks (specs/decision-engine)",
   "J071"
  ]
 }
}
```

## UC-Q22 — The seedling rig: sense, act, learn, transplant

**Role:** maker and grower · **Domains:** robotics, making-hardware, science-research · **Hops:** 16

> The seedling rig runs itself: lights, misting, heat and a camera over the trays. Design the rig and its controller, grow the seedlings, read the germination data, and decide when each tray transplants.

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `craft-suite-api` | CadDrawing | the rig frame, the tray holders and the misting manifold are CAD drawings | EXISTS · J068 |
| 2 | `blender-connector` | Render | the light distribution and the canopy shade are rendered from the scene | EXISTS · J021 |
| 3 | `home-assistant-agent` | Device | the grow lights, the misting valve and the circulation fans are Devices in the grow Area | MISSING · gap:robot-device-link |
| 4 | `frigate-mcp` | FrigateDetection | the tray camera's detections mark emergence and leaf stage | EXISTS · J037 |
| 5 | `world-reference-mcp` | Taxon | the species and cultivars are Taxa with reference terms | EXISTS · engine grounding |
| 6 | `scholarx` | Paper | the germination and light-spectrum studies are papers | EXISTS · J021 |
| 7 | `medulla-image` | Image | the tray photos are images; the perceptual hash dedupes the time-lapse | EXISTS · engine grounding |
| 8 | `medulla-tsdb` | TimeSeries | light, humidity, temperature and EC are time series per tray | EXISTS · engine grounding |
| 9 | `medulla-video` | Video | the time-lapse of emergence is a video with tracks and keyframes | EXISTS · engine grounding |
| 10 | `medulla-mining` | AssociationRule | the germination patterns (temperature × humidity × species) are mined as association rules | EXISTS · engine grounding |
| 11 | `medulla-shacl` | NodeShape | every tray keeps species, substrate, sowing date and light schedule or the shape rejects it | EXISTS · engine grounding |
| 12 | `medulla-decision-policy` | HardConstraint | the dark hours, the maximum EC and the transplant temperature are hard constraints | EXISTS · engine grounding |
| 13 | `medulla-decision-rank` | RankedOption | the transplant windows are ranked under light, heat and order deadlines | EXISTS · engine grounding |
| 14 | `medulla-decision-outcomes` | Outcome | the tray verdicts and what re-ranks them are sealed per review | EXISTS · engine grounding |
| 15 | `medulla-prover` | Claim | the transplant claim: no tray transplants into a frost window or under the dark limit | EXISTS · engine grounding |
| 16 | `medulla-document` | Document | the grow log and the seed packet provenance are documents with spans | EXISTS · J071 |

### Checks

- **SHACL** — every tray keeps species, substrate, sowing date and light schedule
- **Lean** — no tray transplants into a frost window or under the dark limit (prover claim through the lean-mcp transport)
- **statistical decision** — transplant windows ranked under light, heat and deadline constraints

### Actions (each with its approval step)

1. print and assemble the rig frame and manifold — *approval:* the maker approves the build; the controller firmware is flashed under the toolchain gate
2. run the grow cycle and watch the trays — *approval:* the grower accepts each light and misting schedule change
3. schedule the transplant windows — *approval:* the grower approves each transplant; the order deadline is a hard constraint

### Agent graph

1. rig agent assembles the design, the controller firmware and the device inventory
2. sense agent reads the time-lapse, the detections and the tray time series
3. decide agent ranks the transplant windows under the hard constraints (human approval gate)
4. watch agent re-ranks when new germination data lands

### Missing joins this question exposes

- `robot-device-link` → SCION-ROBOT-DEVICE-R001 filed in scion-sdk (3a7edf06); the join waits on firmwright-connector: the device side emits on main, the board side never landed
- `firmware-toolchain` → served on main by firmwright-connector (CONN-FIRMWRIGHT-CONNECTOR-R004); the join waits on repository-manager naming the carrier in the workspace manifest

### Competency question (executable form)

> Can the seedling-rig chain be walked end to end, in order, over the fixture graph?

Run against the fixture graph built from this question's own hop chain: walk contiguous subsequence craft-suite-api → blender-connector → home-assistant-agent → frigate-mcp → world-reference-mcp → scholarx → medulla-image → medulla-tsdb → medulla-video → medulla-mining → medulla-shacl → medulla-decision-policy → medulla-decision-rank → medulla-decision-outcomes → medulla-prover → medulla-document; filter none; collect `class`. Expected: 16 result(s). The machine-readable form is the `competency_question` block of the metadata below.

```json
{
 "id": "UC-Q22",
 "title": "The seedling rig: sense, act, learn, transplant",
 "role": "maker and grower",
 "showcase": null,
 "question": "The seedling rig runs itself: lights, misting, heat and a camera over the trays. Design the rig and its controller, grow the seedlings, read the germination data, and decide when each tray transplants.",
 "hops": [
  {
   "node": "craft-suite-api",
   "class": "CadDrawing",
   "via": "the rig frame, the tray holders and the misting manifold are CAD drawings",
   "join_state": "EXISTS",
   "join_ref": "J068",
   "join_evidence": "connector ontology packs subClassOf core:WorkflowStep (sdlc_lifecycle-v1); mapping exists on main"
  },
  {
   "node": "blender-connector",
   "class": "Render",
   "via": "the light distribution and the canopy shade are rendered from the scene",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "home-assistant-agent",
   "class": "Device",
   "via": "the grow lights, the misting valve and the circulation fans are Devices in the grow Area",
   "join_state": "MISSING",
   "join_ref": "gap:robot-device-link",
   "join_evidence": "No contract key links a physical robot or actuator device to its controller, telemetry and missions on main; UC-Q22, UC-Q23 and UC-Q24 need the device-to-controller walk. Per the consolidation rule the data-side rows extend the queued firmwright-connector (controller firmware) and the existing home-automation fleet surface; the link contract itself is shared, so the prefix follows SCION-."
  },
  {
   "node": "frigate-mcp",
   "class": "FrigateDetection",
   "via": "the tray camera's detections mark emergence and leaf stage",
   "join_state": "EXISTS",
   "join_ref": "J037",
   "join_evidence": "connector ontology packs subClassOf core:Observation (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "world-reference-mcp",
   "class": "Taxon",
   "via": "the species and cultivars are Taxa with reference terms",
   "join_state": "EXISTS",
   "join_ref": "the reference streams declare their mappings on main (world-reference-mcp)",
   "join_evidence": "the reference streams declare their mappings on main (world-reference-mcp)"
  },
  {
   "node": "scholarx",
   "class": "Paper",
   "via": "the germination and light-spectrum studies are papers",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "medulla-image",
   "class": "Image",
   "via": "the tray photos are images; the perceptual hash dedupes the time-lapse",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-image (docs/capabilities.md)",
   "join_evidence": "crates/medulla-image (docs/capabilities.md)"
  },
  {
   "node": "medulla-tsdb",
   "class": "TimeSeries",
   "via": "light, humidity, temperature and EC are time series per tray",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tsdb: time_bucket aggregates and ASOF joins (docs/capabilities.md)",
   "join_evidence": "crates/medulla-tsdb: time_bucket aggregates and ASOF joins (docs/capabilities.md)"
  },
  {
   "node": "medulla-video",
   "class": "Video",
   "via": "the time-lapse of emergence is a video with tracks and keyframes",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-video (docs/capabilities.md)",
   "join_evidence": "crates/medulla-video (docs/capabilities.md)"
  },
  {
   "node": "medulla-mining",
   "class": "AssociationRule",
   "via": "the germination patterns (temperature \u00d7 humidity \u00d7 species) are mined as association rules",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-mining: itemsets, rules and deviations (ontology process_intelligence-v1)",
   "join_evidence": "crates/medulla-mining: itemsets, rules and deviations (ontology process_intelligence-v1)"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every tray keeps species, substrate, sowing date and light schedule or the shape rejects it",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl: shapes and the commit-path guard",
   "join_evidence": "crates/medulla-shacl: shapes and the commit-path guard"
  },
  {
   "node": "medulla-decision-policy",
   "class": "HardConstraint",
   "via": "the dark hours, the maximum EC and the transplant temperature are hard constraints",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-policy: bounded exact solve (specs/decision-engine)",
   "join_evidence": "crates/medulla-decision-policy: bounded exact solve (specs/decision-engine)"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "the transplant windows are ranked under light, heat and order deadlines",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank: Method::Decide",
   "join_evidence": "crates/medulla-decision-rank: Method::Decide"
  },
  {
   "node": "medulla-decision-outcomes",
   "class": "Outcome",
   "via": "the tray verdicts and what re-ranks them are sealed per review",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-outcome-types",
   "join_evidence": "crates/medulla-decision-outcome-types"
  },
  {
   "node": "medulla-prover",
   "class": "Claim",
   "via": "the transplant claim: no tray transplants into a frost window or under the dark limit",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-prover: Method::JustifyClaim",
   "join_evidence": "crates/medulla-prover: Method::JustifyClaim"
  },
  {
   "node": "medulla-document",
   "class": "Document",
   "via": "the grow log and the seed packet provenance are documents with spans",
   "join_state": "EXISTS",
   "join_ref": "J071",
   "join_evidence": "capability classes and connector superclasses both name core:Document on main"
  }
 ],
 "hop_count": 16,
 "checks": [
  {
   "layer": "SHACL",
   "what": "every tray keeps species, substrate, sowing date and light schedule"
  },
  {
   "layer": "Lean",
   "what": "no tray transplants into a frost window or under the dark limit (prover claim through the lean-mcp transport)"
  },
  {
   "layer": "statistical decision",
   "what": "transplant windows ranked under light, heat and deadline constraints"
  }
 ],
 "actions": [
  {
   "action": "print and assemble the rig frame and manifold",
   "approval": "the maker approves the build; the controller firmware is flashed under the toolchain gate"
  },
  {
   "action": "run the grow cycle and watch the trays",
   "approval": "the grower accepts each light and misting schedule change"
  },
  {
   "action": "schedule the transplant windows",
   "approval": "the grower approves each transplant; the order deadline is a hard constraint"
  }
 ],
 "agents": [
  "rig agent assembles the design, the controller firmware and the device inventory",
  "sense agent reads the time-lapse, the detections and the tray time series",
  "decide agent ranks the transplant windows under the hard constraints (human approval gate)",
  "watch agent re-ranks when new germination data lands"
 ],
 "missing": [
  "robot-device-link",
  "firmware-toolchain"
 ],
 "domains": [
  "robotics",
  "making-hardware",
  "science-research"
 ],
 "competency_question": {
  "id": "CQ-UC-Q22",
  "question": "Can the seedling-rig chain be walked end to end, in order, over the fixture graph?",
  "query": {
   "fixture": "hop-chain",
   "path": [
    "craft-suite-api",
    "blender-connector",
    "home-assistant-agent",
    "frigate-mcp",
    "world-reference-mcp",
    "scholarx",
    "medulla-image",
    "medulla-tsdb",
    "medulla-video",
    "medulla-mining",
    "medulla-shacl",
    "medulla-decision-policy",
    "medulla-decision-rank",
    "medulla-decision-outcomes",
    "medulla-prover",
    "medulla-document"
   ],
   "where": [],
   "collect": "class"
  },
  "expected": [
   "CadDrawing",
   "Render",
   "Device",
   "FrigateDetection",
   "Taxon",
   "Paper",
   "Image",
   "TimeSeries",
   "Video",
   "AssociationRule",
   "NodeShape",
   "HardConstraint",
   "RankedOption",
   "Outcome",
   "Claim",
   "Document"
  ]
 }
}
```

## UC-Q23 — The home robot fleet: a run failed overnight

**Role:** home operator · **Domains:** robotics, home-and-family · **Hops:** 16

> The house runs a robot fleet — vacuum, mower, pool robot and the hub that schedules them. A run failed overnight: which robots, docks and rooms are involved, what did the sensors and cameras see, who is told, and what do we change?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `home-assistant-agent` | Device | the fleet's robots and docks are Devices in their Areas | MISSING · gap:robot-device-link |
| 2 | `frigate-mcp` | FrigateEvent | the failed run is a FrigateEvent on the dock camera | EXISTS · J108 · waits on the engine property declaration |
| 3 | `systems-manager` | SystemService | the hub runs the scheduler as a SystemService | EXISTS · J108 · waits on the engine property declaration |
| 4 | `tunnel-manager` | Tunnel | the fleet is reached from outside through the Tunnel | EXISTS · J109 · waits on the engine property declaration |
| 5 | `uptime-kuma-agent` | UptimeMonitor | the hub's uptime is watched; the failed run missed its heartbeat | EXISTS · J115 · waits on the engine property declaration |
| 6 | `grafana-mcp` | Panel | the fleet dashboard shows the runs and the missed heartbeat | EXISTS · J115 · waits on the engine property declaration |
| 7 | `mattermost-mcp` | Channel | the failure notice posts to the family Channel | EXISTS · J111 · waits on the engine property declaration |
| 8 | `medulla-tsdb` | TimeBucket | the run telemetry (battery, dirt load, map coverage) is time buckets per robot | EXISTS · engine grounding |
| 9 | `medulla-video` | Video | the dock recordings are videos with keyframes | EXISTS · engine grounding |
| 10 | `medulla-image` | Image | the camera snapshots are images with regions | EXISTS · engine grounding |
| 11 | `medulla-shacl` | NodeShape | every robot keeps an owner, a dock, a quiet-hours window and a mission ceiling | EXISTS · engine grounding |
| 12 | `medulla-decision-policy` | HardConstraint | quiet hours, the no-mow zones and the pet safety window are hard constraints | EXISTS · engine grounding |
| 13 | `medulla-decision-rank` | RankedOption | the schedule repair options are ranked under battery and weather | EXISTS · engine grounding |
| 14 | `medulla-decision-outcomes` | Outcome | the fleet verdicts and what re-ranks them are sealed per review | EXISTS · engine grounding |
| 15 | `medulla-owl-reasoner` | ClassAssertion | the robot, dock, room and event classes classify onto one vocabulary | EXISTS · engine grounding |
| 16 | `medulla-mining` | AssociationRule | the failure patterns (dock × room × battery) are mined as association rules | EXISTS · engine grounding |

### Checks

- **OWL** — the robot, dock, room and event classes classify onto one vocabulary so the cause query spans all of them
- **SHACL** — every robot keeps an owner, a dock, a quiet-hours window and a mission ceiling
- **statistical decision** — schedule repair options ranked under battery and weather with the hard constraints enforced

### Actions (each with its approval step)

1. diagnose the failed run and the missed heartbeat — *approval:* the home operator accepts the diagnosis
2. repair the schedule and re-run the missed missions — *approval:* the home operator approves each re-run; quiet hours are a hard constraint
3. post the timeline and seal the verdict — *approval:* the family Channel notice is automatic; any schedule change over the constraint budget needs operator approval

### Agent graph

1. fleet agent assembles the device inventory, the hub services and the run telemetry
2. watch agent correlates the camera events, the missed heartbeat and the dashboard
3. decide agent ranks the schedule repair under the hard constraints (human approval gate)
4. notify agent posts the timeline and seals the verdict

### Missing joins this question exposes

- `robot-device-link` → SCION-ROBOT-DEVICE-R001 filed in scion-sdk (3a7edf06); the join waits on firmwright-connector: the device side emits on main, the board side never landed

### Competency question (executable form)

> Which nodes does the robot-fleet walk mark MISSING, and what do they gate?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'MISSING'; collect `node`. Expected: 1 result(s). The machine-readable form is the `competency_question` block of the metadata below.

```json
{
 "id": "UC-Q23",
 "title": "The home robot fleet: a run failed overnight",
 "role": "home operator",
 "showcase": null,
 "question": "The house runs a robot fleet \u2014 vacuum, mower, pool robot and the hub that schedules them. A run failed overnight: which robots, docks and rooms are involved, what did the sensors and cameras see, who is told, and what do we change?",
 "hops": [
  {
   "node": "home-assistant-agent",
   "class": "Device",
   "via": "the fleet's robots and docks are Devices in their Areas",
   "join_state": "MISSING",
   "join_ref": "gap:robot-device-link",
   "join_evidence": "No contract key links a physical robot or actuator device to its controller, telemetry and missions on main; UC-Q22, UC-Q23 and UC-Q24 need the device-to-controller walk. Per the consolidation rule the data-side rows extend the queued firmwright-connector (controller firmware) and the existing home-automation fleet surface; the link contract itself is shared, so the prefix follows SCION-."
  },
  {
   "node": "frigate-mcp",
   "class": "FrigateEvent",
   "via": "the failed run is a FrigateEvent on the dock camera",
   "join_state": "EXISTS",
   "join_ref": "J108",
   "join_evidence": "workload-inventory-link contract SCION-SOURCE-INGEST-R926.7 on scion-sdk main @ 95d0ec4; emitters on main: ansible-tower-mcp @ b90f5c2 (Host; CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_host_mints_the_shared_host_key_through_the_contract), home-assistant-agent @ 3aadadf (Device; CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008; tests/test_device_link_emission.py::test_a_device_with_a_hardware_address_carries_both_key_edges), portainer-agent @ 9d92a58, spark-mcp @ a16b94e, objectstore-mcp @ 3b1aa10, fan-manager @ 26782dd; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHost (the derived-property row is planned in the gap-ledger, M-3)"
  },
  {
   "node": "systems-manager",
   "class": "SystemService",
   "via": "the hub runs the scheduler as a SystemService",
   "join_state": "EXISTS",
   "join_ref": "J108",
   "join_evidence": "workload-inventory-link contract SCION-SOURCE-INGEST-R926.7 on scion-sdk main @ 95d0ec4; emitters on main: ansible-tower-mcp @ b90f5c2 (Host; CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_host_mints_the_shared_host_key_through_the_contract), home-assistant-agent @ 3aadadf (Device; CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008; tests/test_device_link_emission.py::test_a_device_with_a_hardware_address_carries_both_key_edges), portainer-agent @ 9d92a58, spark-mcp @ a16b94e, objectstore-mcp @ 3b1aa10, fan-manager @ 26782dd; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHost (the derived-property row is planned in the gap-ledger, M-3)"
  },
  {
   "node": "tunnel-manager",
   "class": "Tunnel",
   "via": "the fleet is reached from outside through the Tunnel",
   "join_state": "EXISTS",
   "join_ref": "J109",
   "join_evidence": "network-edge-link contract SCION-SOURCE-INGEST-R926.10 on scion-sdk main @ 95d0ec4; emitters on main: caddy-mcp @ a58cdd7 (Upstream; CONN-CADDY-MCP-R003; tests/test_link_emission.py::test_an_upstream_source_record_mints_the_key_of_its_dial_host), cloudflare-mcp @ 5c7a149 (CloudflareOperation; CONN-CLOUDFLARE-MCP-R026; tests/test_link_emission.py::test_a_record_mints_the_shared_hostname_key_through_the_contract), adguard-home-agent @ a25584b, technitium-dns-mcp @ 8885b7a; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHostname (the derived-property row is planned in the gap-ledger, M-6)"
  },
  {
   "node": "uptime-kuma-agent",
   "class": "UptimeMonitor",
   "via": "the hub's uptime is watched; the failed run missed its heartbeat",
   "join_state": "EXISTS",
   "join_ref": "J115",
   "join_evidence": "service-slo-link contract SCION-SOURCE-INGEST-R926.6 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), grafana-mcp @ 532ba24 (Dashboard; CONN-GRAFANA-MCP-R013; tests/test_service_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), langfuse-agent @ 64129c4, uptime-kuma-agent @ 0795a72, clarity-api @ cc565df, leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no observesService (the derived-property row is planned in the gap-ledger, M-2)"
  },
  {
   "node": "grafana-mcp",
   "class": "Panel",
   "via": "the fleet dashboard shows the runs and the missed heartbeat",
   "join_state": "EXISTS",
   "join_ref": "J115",
   "join_evidence": "service-slo-link contract SCION-SOURCE-INGEST-R926.6 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), grafana-mcp @ 532ba24 (Dashboard; CONN-GRAFANA-MCP-R013; tests/test_service_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), langfuse-agent @ 64129c4, uptime-kuma-agent @ 0795a72, clarity-api @ cc565df, leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no observesService (the derived-property row is planned in the gap-ledger, M-2)"
  },
  {
   "node": "mattermost-mcp",
   "class": "Channel",
   "via": "the failure notice posts to the family Channel",
   "join_state": "EXISTS",
   "join_ref": "J111",
   "join_evidence": "incident-timeline-link contract SCION-SOURCE-INGEST-R926.5 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (Incident, ChangeRequest; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_incidents_and_changes_share_the_number_key_nodes), mattermost-mcp @ e600521 (Channel; CONN-MATTERMOST-MCP-CONNECTOR-CONTENT-R004; tests/test_link_emission.py::test_a_channel_references_the_shared_incident_and_change_key_nodes), listmonk-api @ c7155fa; waits on the engine property declaration: medulla core @ c08fdc7 declares no timelineChannel (the derived-property row is planned in the gap-ledger, M-1)"
  },
  {
   "node": "medulla-tsdb",
   "class": "TimeBucket",
   "via": "the run telemetry (battery, dirt load, map coverage) is time buckets per robot",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tsdb: time_bucket and ASOF joins",
   "join_evidence": "crates/medulla-tsdb: time_bucket and ASOF joins"
  },
  {
   "node": "medulla-video",
   "class": "Video",
   "via": "the dock recordings are videos with keyframes",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-video (docs/capabilities.md)",
   "join_evidence": "crates/medulla-video (docs/capabilities.md)"
  },
  {
   "node": "medulla-image",
   "class": "Image",
   "via": "the camera snapshots are images with regions",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-image (docs/capabilities.md)",
   "join_evidence": "crates/medulla-image (docs/capabilities.md)"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every robot keeps an owner, a dock, a quiet-hours window and a mission ceiling",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl: shapes and the commit-path guard",
   "join_evidence": "crates/medulla-shacl: shapes and the commit-path guard"
  },
  {
   "node": "medulla-decision-policy",
   "class": "HardConstraint",
   "via": "quiet hours, the no-mow zones and the pet safety window are hard constraints",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-policy: bounded exact solve (specs/decision-engine)",
   "join_evidence": "crates/medulla-decision-policy: bounded exact solve (specs/decision-engine)"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "the schedule repair options are ranked under battery and weather",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank: Method::Decide",
   "join_evidence": "crates/medulla-decision-rank: Method::Decide"
  },
  {
   "node": "medulla-decision-outcomes",
   "class": "Outcome",
   "via": "the fleet verdicts and what re-ranks them are sealed per review",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-outcome-types",
   "join_evidence": "crates/medulla-decision-outcome-types"
  },
  {
   "node": "medulla-owl-reasoner",
   "class": "ClassAssertion",
   "via": "the robot, dock, room and event classes classify onto one vocabulary",
   "join_state": "EXISTS",
   "join_ref": "the core mappings on main",
   "join_evidence": "the core mappings on main"
  },
  {
   "node": "medulla-mining",
   "class": "AssociationRule",
   "via": "the failure patterns (dock \u00d7 room \u00d7 battery) are mined as association rules",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-mining: itemsets, rules and deviations",
   "join_evidence": "crates/medulla-mining: itemsets, rules and deviations"
  }
 ],
 "hop_count": 16,
 "checks": [
  {
   "layer": "OWL",
   "what": "the robot, dock, room and event classes classify onto one vocabulary so the cause query spans all of them"
  },
  {
   "layer": "SHACL",
   "what": "every robot keeps an owner, a dock, a quiet-hours window and a mission ceiling"
  },
  {
   "layer": "statistical decision",
   "what": "schedule repair options ranked under battery and weather with the hard constraints enforced"
  }
 ],
 "actions": [
  {
   "action": "diagnose the failed run and the missed heartbeat",
   "approval": "the home operator accepts the diagnosis"
  },
  {
   "action": "repair the schedule and re-run the missed missions",
   "approval": "the home operator approves each re-run; quiet hours are a hard constraint"
  },
  {
   "action": "post the timeline and seal the verdict",
   "approval": "the family Channel notice is automatic; any schedule change over the constraint budget needs operator approval"
  }
 ],
 "agents": [
  "fleet agent assembles the device inventory, the hub services and the run telemetry",
  "watch agent correlates the camera events, the missed heartbeat and the dashboard",
  "decide agent ranks the schedule repair under the hard constraints (human approval gate)",
  "notify agent posts the timeline and seals the verdict"
 ],
 "missing": [
  "robot-device-link"
 ],
 "domains": [
  "robotics",
  "home-and-family"
 ],
 "competency_question": {
  "id": "CQ-UC-Q23",
  "question": "Which nodes does the robot-fleet walk mark MISSING, and what do they gate?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "MISSING"
    }
   ],
   "collect": "node"
  },
  "expected": [
   "home-assistant-agent"
  ]
 }
}
```

## UC-Q24 — The lab automation cell: a sample failed QC

**Role:** lab operations lead · **Domains:** robotics, science-research, engineering · **Hops:** 17

> The sample-prep cell — pipetting robot, incubator shaker and plate reader — runs an assay batch overnight. A sample fails QC: which batches and samples are affected, what did the cell log, and do we re-run or scrap?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `craft-suite-api` | CadDrawing | the cell layout and the fixture plates are CAD drawings | EXISTS · J068 |
| 2 | `frigate-mcp` | FrigateDetection | the cell camera's detections confirm plate loads and lid seating | EXISTS · J037 |
| 3 | `home-assistant-agent` | SensorReading | the incubator and shaker are devices whose telemetry and missions need a robot contract key; the room temperature and CO2 are SensorReadings around the cell | MISSING · gap:robot-device-link |
| 4 | `paperless-ngx-mcp` | PaperlessDocumentReference | the batch records and the QC certificates are archived references | EXISTS · J021 |
| 5 | `stirlingpdf-agent` | PdfOperation | the assay protocols and the QC reports are normalized through the PDF pipeline | EXISTS · J005 |
| 6 | `scholarx` | Paper | the assay protocol and the validation studies are papers | EXISTS · J021 |
| 7 | `world-reference-mcp` | OrganismObservation | the reference strains and the reagent lots are reference observations | EXISTS · engine grounding |
| 8 | `medulla-document` | Document | the protocol documents, the spans and the evidence are documents | EXISTS · J071 |
| 9 | `medulla-tsdb` | TimeSeries | the incubator, shaker and reader traces are time series per batch | EXISTS · engine grounding |
| 10 | `medulla-shacl` | NodeShape | every batch keeps sample IDs, protocol version, QC limits and an operator or the shape rejects it | EXISTS · engine grounding |
| 11 | `medulla-shex` | ShapeExpression | the batch record conforms to the submission shape at the graph boundary | EXISTS · engine grounding |
| 12 | `medulla-decision-policy` | HardConstraint | the QC limits, the incubation windows and the cross-contamination rules are hard constraints | EXISTS · engine grounding |
| 13 | `medulla-decision-rank` | RankedOption | re-run, scrap and escalate are ranked under sample scarcity and deadline | EXISTS · engine grounding |
| 14 | `medulla-decision-outcomes` | Outcome | the batch verdicts are sealed with the evidence | EXISTS · engine grounding |
| 15 | `medulla-prover` | Claim | the claim: a re-run under the same protocol version reproduces the QC envelope | EXISTS · engine grounding |
| 16 | `medulla-mining` | ProcessDeviation | the cell's deviations (lot × operator × instrument) are mined as process deviations | EXISTS · engine grounding |
| 17 | `medulla-federation` | FederationPlan | the instrument feeds and the LIMS views are federated plans | EXISTS · engine grounding |

### Checks

- **SHACL** — every batch keeps sample IDs, protocol version, QC limits and an operator
- **ShEx** — the batch record conforms to the submission shape at the graph boundary
- **Lean** — a re-run under the same protocol version reproduces the QC envelope (prover claim)
- **statistical decision** — re-run, scrap and escalate ranked under sample scarcity and deadline

### Actions (each with its approval step)

1. assemble the affected batches and samples from the cell logs — *approval:* the lab operations lead accepts the affected set
2. re-run or scrap per the ranked options — *approval:* the quality officer approves each re-run or scrap; the QC limits are hard constraints
3. seal the batch verdict with the evidence — *approval:* the quality officer signs the sealed verdict

### Agent graph

1. cell agent assembles the cell layout, the device inventory and the batch records
2. sense agent reads the instrument traces, the camera detections and the room sensors
3. decide agent ranks re-run, scrap and escalate under the hard constraints (human approval gate)
4. quality agent seals the verdict with the evidence (human approval gate)

### Missing joins this question exposes

- `robot-device-link` → SCION-ROBOT-DEVICE-R001 filed in scion-sdk (3a7edf06); the join waits on firmwright-connector: the device side emits on main, the board side never landed
- `firmware-toolchain` → served on main by firmwright-connector (CONN-FIRMWRIGHT-CONNECTOR-R004); the join waits on repository-manager naming the carrier in the workspace manifest

### Competency question (executable form)

> Which joins are missing along the lab-cell chain from the cell layout to the sealed verdict?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'MISSING'; collect `join_ref`. Expected: 1 result(s). The machine-readable form is the `competency_question` block of the metadata below.

```json
{
 "id": "UC-Q24",
 "title": "The lab automation cell: a sample failed QC",
 "role": "lab operations lead",
 "showcase": null,
 "question": "The sample-prep cell \u2014 pipetting robot, incubator shaker and plate reader \u2014 runs an assay batch overnight. A sample fails QC: which batches and samples are affected, what did the cell log, and do we re-run or scrap?",
 "hops": [
  {
   "node": "craft-suite-api",
   "class": "CadDrawing",
   "via": "the cell layout and the fixture plates are CAD drawings",
   "join_state": "EXISTS",
   "join_ref": "J068",
   "join_evidence": "connector ontology packs subClassOf core:WorkflowStep (sdlc_lifecycle-v1); mapping exists on main"
  },
  {
   "node": "frigate-mcp",
   "class": "FrigateDetection",
   "via": "the cell camera's detections confirm plate loads and lid seating",
   "join_state": "EXISTS",
   "join_ref": "J037",
   "join_evidence": "connector ontology packs subClassOf core:Observation (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "home-assistant-agent",
   "class": "SensorReading",
   "via": "the incubator and shaker are devices whose telemetry and missions need a robot contract key; the room temperature and CO2 are SensorReadings around the cell",
   "join_state": "MISSING",
   "join_ref": "gap:robot-device-link",
   "join_evidence": "No contract key links a physical robot or actuator device to its controller, telemetry and missions on main; UC-Q22, UC-Q23 and UC-Q24 need the device-to-controller walk. Per the consolidation rule the data-side rows extend the queued firmwright-connector (controller firmware) and the existing home-automation fleet surface; the link contract itself is shared, so the prefix follows SCION-."
  },
  {
   "node": "paperless-ngx-mcp",
   "class": "PaperlessDocumentReference",
   "via": "the batch records and the QC certificates are archived references",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "stirlingpdf-agent",
   "class": "PdfOperation",
   "via": "the assay protocols and the QC reports are normalized through the PDF pipeline",
   "join_state": "EXISTS",
   "join_ref": "J005",
   "join_evidence": "connector ontology packs subClassOf core:Action (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "scholarx",
   "class": "Paper",
   "via": "the assay protocol and the validation studies are papers",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "world-reference-mcp",
   "class": "OrganismObservation",
   "via": "the reference strains and the reagent lots are reference observations",
   "join_state": "EXISTS",
   "join_ref": "the reference streams declare their mappings on main (world-reference-mcp)",
   "join_evidence": "the reference streams declare their mappings on main (world-reference-mcp)"
  },
  {
   "node": "medulla-document",
   "class": "Document",
   "via": "the protocol documents, the spans and the evidence are documents",
   "join_state": "EXISTS",
   "join_ref": "J071",
   "join_evidence": "capability classes and connector superclasses both name core:Document on main"
  },
  {
   "node": "medulla-tsdb",
   "class": "TimeSeries",
   "via": "the incubator, shaker and reader traces are time series per batch",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tsdb: time_bucket aggregates and ASOF joins",
   "join_evidence": "crates/medulla-tsdb: time_bucket aggregates and ASOF joins"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every batch keeps sample IDs, protocol version, QC limits and an operator or the shape rejects it",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl: shapes and the commit-path guard",
   "join_evidence": "crates/medulla-shacl: shapes and the commit-path guard"
  },
  {
   "node": "medulla-shex",
   "class": "ShapeExpression",
   "via": "the batch record conforms to the submission shape at the graph boundary",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shex: Method::ShexValidate (docs/capabilities.md)",
   "join_evidence": "crates/medulla-shex: Method::ShexValidate (docs/capabilities.md)"
  },
  {
   "node": "medulla-decision-policy",
   "class": "HardConstraint",
   "via": "the QC limits, the incubation windows and the cross-contamination rules are hard constraints",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-policy: bounded exact solve (specs/decision-engine)",
   "join_evidence": "crates/medulla-decision-policy: bounded exact solve (specs/decision-engine)"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "re-run, scrap and escalate are ranked under sample scarcity and deadline",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank: Method::Decide",
   "join_evidence": "crates/medulla-decision-rank: Method::Decide"
  },
  {
   "node": "medulla-decision-outcomes",
   "class": "Outcome",
   "via": "the batch verdicts are sealed with the evidence",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-outcome-types",
   "join_evidence": "crates/medulla-decision-outcome-types"
  },
  {
   "node": "medulla-prover",
   "class": "Claim",
   "via": "the claim: a re-run under the same protocol version reproduces the QC envelope",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-prover: Method::JustifyClaim",
   "join_evidence": "crates/medulla-prover: Method::JustifyClaim"
  },
  {
   "node": "medulla-mining",
   "class": "ProcessDeviation",
   "via": "the cell's deviations (lot \u00d7 operator \u00d7 instrument) are mined as process deviations",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-mining: process deviations (ontology process_intelligence-v1)",
   "join_evidence": "crates/medulla-mining: process deviations (ontology process_intelligence-v1)"
  },
  {
   "node": "medulla-federation",
   "class": "FederationPlan",
   "via": "the instrument feeds and the LIMS views are federated plans",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-federation: federated plans across sources",
   "join_evidence": "crates/medulla-federation: federated plans across sources"
  }
 ],
 "hop_count": 17,
 "checks": [
  {
   "layer": "SHACL",
   "what": "every batch keeps sample IDs, protocol version, QC limits and an operator"
  },
  {
   "layer": "ShEx",
   "what": "the batch record conforms to the submission shape at the graph boundary"
  },
  {
   "layer": "Lean",
   "what": "a re-run under the same protocol version reproduces the QC envelope (prover claim)"
  },
  {
   "layer": "statistical decision",
   "what": "re-run, scrap and escalate ranked under sample scarcity and deadline"
  }
 ],
 "actions": [
  {
   "action": "assemble the affected batches and samples from the cell logs",
   "approval": "the lab operations lead accepts the affected set"
  },
  {
   "action": "re-run or scrap per the ranked options",
   "approval": "the quality officer approves each re-run or scrap; the QC limits are hard constraints"
  },
  {
   "action": "seal the batch verdict with the evidence",
   "approval": "the quality officer signs the sealed verdict"
  }
 ],
 "agents": [
  "cell agent assembles the cell layout, the device inventory and the batch records",
  "sense agent reads the instrument traces, the camera detections and the room sensors",
  "decide agent ranks re-run, scrap and escalate under the hard constraints (human approval gate)",
  "quality agent seals the verdict with the evidence (human approval gate)"
 ],
 "missing": [
  "robot-device-link",
  "firmware-toolchain"
 ],
 "domains": [
  "robotics",
  "science-research",
  "engineering"
 ],
 "competency_question": {
  "id": "CQ-UC-Q24",
  "question": "Which joins are missing along the lab-cell chain from the cell layout to the sealed verdict?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "MISSING"
    }
   ],
   "collect": "join_ref"
  },
  "expected": [
   "gap:robot-device-link"
  ]
 }
}
```

## UC-Q25 — Quantum hedging under a moving rate path

**Role:** treasury lead · **Domains:** quantum, finance · **Hops:** 19

> Rates are moving and the book carries a duration exposure. The quantum optimiser proposes hedge overlays; the classical solver and the prover confirm. Which positions, contracts and risk limits are touched, and what do we seal?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `emerald-exchange` | Instrument | the instruments the book holds carry the duration exposure | EXISTS · J073 |
| 2 | `bellwether-mcp` | MacroSeries | the rate path scenarios come from the macro series | EXISTS · engine grounding |
| 3 | `firefly-iii-mcp` | Budget | the hedge budget and the paydown plan are the budget spine | EXISTS · J070 |
| 4 | `salesforce-agent` | Contract | the client contracts the hedge protects | EXISTS · J112 |
| 5 | `erpnext-agent` | Invoice | the exposure's invoices and payables | EXISTS · J021 |
| 6 | `medulla-finance` | FinancialInstrument | the book's instruments are the finance capability's first-class class | EXISTS · J073 |
| 7 | `medulla-finance-market` | Bar | the rate and spread bars price the overlay | EXISTS · J073 |
| 8 | `medulla-finance-quant` | PricingModel | the pricing and factor kernels price the overlay | EXISTS · engine grounding |
| 9 | `medulla-quantum` | QuantumProgram | the quantum optimiser proposes the hedge mix (proposal only) | EXISTS · engine grounding |
| 10 | `medulla-tsdb` | TimeBucket | the rate and spread history is time buckets as-of the decision | EXISTS · engine grounding |
| 11 | `medulla-mining` | Cluster | the regime clusters are mined from the rate history | EXISTS · engine grounding |
| 12 | `medulla-federation` | FederationPlan | the market feeds and the ledger views are federated plans | EXISTS · engine grounding |
| 13 | `medulla-virtual-graph` | VirtualMapping | the book presents one virtual graph over the ledgers | EXISTS · engine grounding |
| 14 | `medulla-owl-reasoner` | ClassAssertion | the finance vocabulary classifies positions, instruments and limits | EXISTS · engine grounding |
| 15 | `medulla-shacl` | NodeShape | every overlay keeps mandate, risk budget and approval chain | EXISTS · engine grounding |
| 16 | `medulla-decision-policy` | HardConstraint | the risk limits and the mandate are hard constraints | EXISTS · engine grounding |
| 17 | `medulla-decision-rank` | RankedOption | the hedge options are ranked under rate and spread uncertainty | EXISTS · engine grounding |
| 18 | `medulla-prover` | Claim | the claim: no overlay breaches the risk limit in any scenario | EXISTS · engine grounding |
| 19 | `medulla-decision-outcomes` | Outcome | the hedge decision and its seal | EXISTS · engine grounding |

### Checks

- **SHACL** — every overlay keeps mandate, risk budget and approval chain
- **OWL** — the finance vocabulary classifies positions, instruments and limits into one queried graph
- **Lean** — no overlay breaches the risk limit in any scenario (prover claim through the lean-mcp transport)
- **statistical decision** — hedge options ranked under rate and spread uncertainty; the quantum proposal is confirmed by the exact solver

### Actions (each with its approval step)

1. price the overlay and rank the hedge options — *approval:* the treasury lead approves the option set
2. place the overlay — *approval:* the risk officer co-signs; the risk limits are hard constraints
3. seal the decision and what re-ranks it — *approval:* the treasury lead signs the sealed verdict

### Agent graph

1. market agent assembles the rate scenarios, the bars and the book
2. quant agent runs the quantum proposal and the classical confirmation (proposal only)
3. risk agent checks the limits and proves the claim (human approval gate)
4. treasury agent seals the decision (human approval gate)

### Missing joins this question exposes
None remain: every join this question exposes is on main.

### Competency question (executable form)

> Which classes on the hedging chain have a join on main?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'EXISTS'; collect `class`. Expected: 19 result(s). The machine-readable form is the `competency_question` block of the metadata below.

```json
{
 "id": "UC-Q25",
 "title": "Quantum hedging under a moving rate path",
 "role": "treasury lead",
 "showcase": null,
 "question": "Rates are moving and the book carries a duration exposure. The quantum optimiser proposes hedge overlays; the classical solver and the prover confirm. Which positions, contracts and risk limits are touched, and what do we seal?",
 "hops": [
  {
   "node": "emerald-exchange",
   "class": "Instrument",
   "via": "the instruments the book holds carry the duration exposure",
   "join_state": "EXISTS",
   "join_ref": "J073",
   "join_evidence": "capability classes and connector superclasses both name core:FinancialInstrument on main"
  },
  {
   "node": "bellwether-mcp",
   "class": "MacroSeries",
   "via": "the rate path scenarios come from the macro series",
   "join_state": "EXISTS",
   "join_ref": "the macro streams declare their record types on main (bellwether-mcp)",
   "join_evidence": "the macro streams declare their record types on main (bellwether-mcp)"
  },
  {
   "node": "firefly-iii-mcp",
   "class": "Budget",
   "via": "the hedge budget and the paydown plan are the budget spine",
   "join_state": "EXISTS",
   "join_ref": "J070",
   "join_evidence": "capability classes and connector superclasses both name core:Budget on main"
  },
  {
   "node": "salesforce-agent",
   "class": "Contract",
   "via": "the client contracts the hedge protects",
   "join_state": "EXISTS",
   "join_ref": "J112",
   "join_evidence": "customer-commitment-link contract SCION-SOURCE-INGEST-R926.8 on scion-sdk main @ 95d0ec4; emitters on main: twenty-mcp @ a248ba6 (Company; CONN-TWENTY-MCP-R003; tests/test_commitment_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), leanix-agent @ 0d74cf2; coversService is declared in medulla core (commercial-v1), so the join carries no engine wait"
  },
  {
   "node": "erpnext-agent",
   "class": "Invoice",
   "via": "the exposure's invoices and payables",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "medulla-finance",
   "class": "FinancialInstrument",
   "via": "the book's instruments are the finance capability's first-class class",
   "join_state": "EXISTS",
   "join_ref": "J073",
   "join_evidence": "capability classes and connector superclasses both name core:FinancialInstrument on main"
  },
  {
   "node": "medulla-finance-market",
   "class": "Bar",
   "via": "the rate and spread bars price the overlay",
   "join_state": "EXISTS",
   "join_ref": "J073",
   "join_evidence": "capability classes and connector superclasses both name core:FinancialInstrument on main"
  },
  {
   "node": "medulla-finance-quant",
   "class": "PricingModel",
   "via": "the pricing and factor kernels price the overlay",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-finance-quant: pricing, factor and optimizer kernels (specs/finance-primitives)",
   "join_evidence": "crates/medulla-finance-quant: pricing, factor and optimizer kernels (specs/finance-primitives)"
  },
  {
   "node": "medulla-quantum",
   "class": "QuantumProgram",
   "via": "the quantum optimiser proposes the hedge mix (proposal only)",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-quantum-*: the deterministic planner runs the workload; the exact solver confirms",
   "join_evidence": "crates/medulla-quantum-*: the deterministic planner runs the workload; the exact solver confirms"
  },
  {
   "node": "medulla-tsdb",
   "class": "TimeBucket",
   "via": "the rate and spread history is time buckets as-of the decision",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tsdb: time_bucket and ASOF joins",
   "join_evidence": "crates/medulla-tsdb: time_bucket and ASOF joins"
  },
  {
   "node": "medulla-mining",
   "class": "Cluster",
   "via": "the regime clusters are mined from the rate history",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-mining: itemsets, rules and clusters",
   "join_evidence": "crates/medulla-mining: itemsets, rules and clusters"
  },
  {
   "node": "medulla-federation",
   "class": "FederationPlan",
   "via": "the market feeds and the ledger views are federated plans",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-federation: federated plans across sources",
   "join_evidence": "crates/medulla-federation: federated plans across sources"
  },
  {
   "node": "medulla-virtual-graph",
   "class": "VirtualMapping",
   "via": "the book presents one virtual graph over the ledgers",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-virtual-graph: OBDA mappings and source authority",
   "join_evidence": "crates/medulla-virtual-graph: OBDA mappings and source authority"
  },
  {
   "node": "medulla-owl-reasoner",
   "class": "ClassAssertion",
   "via": "the finance vocabulary classifies positions, instruments and limits",
   "join_state": "EXISTS",
   "join_ref": "the core mappings on main (finance-v1)",
   "join_evidence": "the core mappings on main (finance-v1)"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every overlay keeps mandate, risk budget and approval chain",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl: shapes and the commit-path guard",
   "join_evidence": "crates/medulla-shacl: shapes and the commit-path guard"
  },
  {
   "node": "medulla-decision-policy",
   "class": "HardConstraint",
   "via": "the risk limits and the mandate are hard constraints",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-policy: bounded exact solve (specs/decision-engine)",
   "join_evidence": "crates/medulla-decision-policy: bounded exact solve (specs/decision-engine)"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "the hedge options are ranked under rate and spread uncertainty",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank: Method::Decide",
   "join_evidence": "crates/medulla-decision-rank: Method::Decide"
  },
  {
   "node": "medulla-prover",
   "class": "Claim",
   "via": "the claim: no overlay breaches the risk limit in any scenario",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-prover: Method::JustifyClaim",
   "join_evidence": "crates/medulla-prover: Method::JustifyClaim"
  },
  {
   "node": "medulla-decision-outcomes",
   "class": "Outcome",
   "via": "the hedge decision and its seal",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-outcome-types",
   "join_evidence": "crates/medulla-decision-outcome-types"
  }
 ],
 "hop_count": 19,
 "checks": [
  {
   "layer": "SHACL",
   "what": "every overlay keeps mandate, risk budget and approval chain"
  },
  {
   "layer": "OWL",
   "what": "the finance vocabulary classifies positions, instruments and limits into one queried graph"
  },
  {
   "layer": "Lean",
   "what": "no overlay breaches the risk limit in any scenario (prover claim through the lean-mcp transport)"
  },
  {
   "layer": "statistical decision",
   "what": "hedge options ranked under rate and spread uncertainty; the quantum proposal is confirmed by the exact solver"
  }
 ],
 "actions": [
  {
   "action": "price the overlay and rank the hedge options",
   "approval": "the treasury lead approves the option set"
  },
  {
   "action": "place the overlay",
   "approval": "the risk officer co-signs; the risk limits are hard constraints"
  },
  {
   "action": "seal the decision and what re-ranks it",
   "approval": "the treasury lead signs the sealed verdict"
  }
 ],
 "agents": [
  "market agent assembles the rate scenarios, the bars and the book",
  "quant agent runs the quantum proposal and the classical confirmation (proposal only)",
  "risk agent checks the limits and proves the claim (human approval gate)",
  "treasury agent seals the decision (human approval gate)"
 ],
 "missing": [],
 "domains": [
  "quantum",
  "finance"
 ],
 "competency_question": {
  "id": "CQ-UC-Q25",
  "question": "Which classes on the hedging chain have a join on main?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "EXISTS"
    }
   ],
   "collect": "class"
  },
  "expected": [
   "Instrument",
   "MacroSeries",
   "Budget",
   "Contract",
   "Invoice",
   "FinancialInstrument",
   "Bar",
   "PricingModel",
   "QuantumProgram",
   "TimeBucket",
   "Cluster",
   "FederationPlan",
   "VirtualMapping",
   "ClassAssertion",
   "NodeShape",
   "HardConstraint",
   "RankedOption",
   "Claim",
   "Outcome"
  ]
 }
}
```

## UC-Q26 — Quantum logistics across a storm-bound metro

**Role:** logistics optimiser · **Domains:** quantum, land-and-cities, earth-and-safety · **Hops:** 18

> A metro winter storm is coming. The quantum router proposes last-mile routes across the depots; the classical solver confirms. Which vehicles, windows, roads and depots are affected, what closes, and what do we seal?

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `transit-mobility-mcp` | BikeshareStation | the depot and station reach frames the last mile | EXISTS · engine grounding |
| 2 | `maritime-ais-mcp` | Fix | the harbour fixes anchor the waterfront depots | EXISTS · J002 |
| 3 | `medulla-geo` | Geometry | the road network, the depots and the flood overlays are the geometry base | EXISTS · engine grounding |
| 4 | `flight-sources-mcp` | Fix | the airfield fixes guard the air-cargo leg | EXISTS · J002 |
| 5 | `weather-observations-mcp` | Prediction | the storm forecast drives the routing risk | EXISTS · engine grounding |
| 6 | `geo-news-mcp` | CodedEvent | road closures and permit suspensions are coded events with places | EXISTS · engine grounding |
| 7 | `public-cameras-mcp` | Camera | the depot yards are confirmed from the public cameras | EXISTS · engine grounding |
| 8 | `medulla-tsdb` | TimeBucket | the traffic and weather history is time buckets as-of the storm | EXISTS · engine grounding |
| 9 | `medulla-quantum` | QuantumProgram | the quantum router proposes the route assignment (proposal only) | EXISTS · engine grounding |
| 10 | `medulla-decision-rank` | RankedOption | the routes are ranked under storm, closure and window uncertainty | EXISTS · engine grounding |
| 11 | `medulla-decision-policy` | HardConstraint | the driver hours, the flood closures and the delivery windows are hard constraints | EXISTS · engine grounding |
| 12 | `medulla-decision-outcomes` | Outcome | the routing decision and its re-rank triggers are sealed | EXISTS · engine grounding |
| 13 | `medulla-mining` | AssociationRule | the closure and delay patterns are mined from the history | EXISTS · engine grounding |
| 14 | `medulla-federation` | FederationPlan | the depot, carrier and city feeds are federated plans | EXISTS · engine grounding |
| 15 | `medulla-virtual-graph` | SourceAuthority | the city and carrier sources keep their authority under one view | EXISTS · engine grounding |
| 16 | `medulla-owl-reasoner` | ClassAssertion | the geospatial vocabulary classifies fixes, depots and closures into one query | EXISTS · engine grounding |
| 17 | `medulla-shacl` | NodeShape | every route keeps a window, a driver, a vehicle class and a closure check | EXISTS · engine grounding |
| 18 | `medulla-document` | Document | the routing packet and the carrier notices are documents with spans | EXISTS · J071 |

### Checks

- **OWL** — the geospatial vocabulary classifies fixes, depots and closures into one queried vocabulary
- **SHACL** — every route keeps a window, a driver, a vehicle class and a closure check
- **statistical decision** — routes ranked under storm, closure and window uncertainty; the quantum proposal is confirmed by the exact solver

### Actions (each with its approval step)

1. assemble the affected vehicles, windows and depots — *approval:* the logistics lead accepts the affected set
2. assign the quantum-proposed routes — *approval:* the dispatch lead approves each assignment; the hard constraints are enforced
3. seal the routing decision and its re-rank triggers — *approval:* the logistics lead signs the sealed verdict

### Agent graph

1. network agent assembles the depots, the fixes and the geometry base
2. risk agent computes the storm, closure and window exposure
3. route agent proposes the assignment and the solver confirms (human approval gate)
4. watch agent re-ranks when new closures or weather land

### Missing joins this question exposes
None remain: traffic-planning is served inside the catalogued entry transit-mobility-mcp on main (join J099).

### Competency question (executable form)

> Can the quantum-logistics chain be walked end to end, in order, over the fixture graph?

Run against the fixture graph built from this question's own hop chain: walk contiguous subsequence transit-mobility-mcp → maritime-ais-mcp → medulla-geo → flight-sources-mcp → weather-observations-mcp → geo-news-mcp → public-cameras-mcp → medulla-tsdb → medulla-quantum → medulla-decision-rank → medulla-decision-policy → medulla-decision-outcomes → medulla-mining → medulla-federation → medulla-virtual-graph → medulla-owl-reasoner → medulla-shacl → medulla-document; filter none; collect `node`. Expected: 18 result(s). The machine-readable form is the `competency_question` block of the metadata below.

```json
{
 "id": "UC-Q26",
 "title": "Quantum logistics across a storm-bound metro",
 "role": "logistics optimiser",
 "showcase": null,
 "question": "A metro winter storm is coming. The quantum router proposes last-mile routes across the depots; the classical solver confirms. Which vehicles, windows, roads and depots are affected, what closes, and what do we seal?",
 "hops": [
  {
   "node": "transit-mobility-mcp",
   "class": "BikeshareStation",
   "via": "the depot and station reach frames the last mile",
   "join_state": "EXISTS",
   "join_ref": "the transit streams resolve their ontology hints against the packaged core vocabulary on main",
   "join_evidence": "the transit streams resolve their ontology hints against the packaged core vocabulary on main"
  },
  {
   "node": "maritime-ais-mcp",
   "class": "Fix",
   "via": "the harbour fixes anchor the waterfront depots",
   "join_state": "EXISTS",
   "join_ref": "J002",
   "join_evidence": "source_meta ontology_class hints on main resolve to Fix (core module geospatial-v1); scion_sdk/geospatial/mappings.py GEOSPATIAL_CLASS_IRIS"
  },
  {
   "node": "medulla-geo",
   "class": "Geometry",
   "via": "the road network, the depots and the flood overlays are the geometry base",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-geo: within, intersects, nearest over ingested geometries",
   "join_evidence": "crates/medulla-geo: within, intersects, nearest over ingested geometries"
  },
  {
   "node": "flight-sources-mcp",
   "class": "Fix",
   "via": "the airfield fixes guard the air-cargo leg",
   "join_state": "EXISTS",
   "join_ref": "J002",
   "join_evidence": "source_meta ontology_class hints on main resolve to Fix (core module geospatial-v1); scion_sdk/geospatial/mappings.py GEOSPATIAL_CLASS_IRIS"
  },
  {
   "node": "weather-observations-mcp",
   "class": "Prediction",
   "via": "the storm forecast drives the routing risk",
   "join_state": "EXISTS",
   "join_ref": "the Prediction streams map on main",
   "join_evidence": "the Prediction streams map on main"
  },
  {
   "node": "geo-news-mcp",
   "class": "CodedEvent",
   "via": "road closures and permit suspensions are coded events with places",
   "join_state": "EXISTS",
   "join_ref": "the geo-news streams declare their record types on main (geo-news-mcp connector_sources.py)",
   "join_evidence": "the geo-news streams declare their record types on main (geo-news-mcp connector_sources.py)"
  },
  {
   "node": "public-cameras-mcp",
   "class": "Camera",
   "via": "the depot yards are confirmed from the public cameras",
   "join_state": "EXISTS",
   "join_ref": "the public-cameras streams map to Camera on main (geospatial-v1)",
   "join_evidence": "the public-cameras streams map to Camera on main (geospatial-v1)"
  },
  {
   "node": "medulla-tsdb",
   "class": "TimeBucket",
   "via": "the traffic and weather history is time buckets as-of the storm",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tsdb: time_bucket and ASOF joins",
   "join_evidence": "crates/medulla-tsdb: time_bucket and ASOF joins"
  },
  {
   "node": "medulla-quantum",
   "class": "QuantumProgram",
   "via": "the quantum router proposes the route assignment (proposal only)",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-quantum-*: the deterministic planner runs the workload; the exact solver confirms",
   "join_evidence": "crates/medulla-quantum-*: the deterministic planner runs the workload; the exact solver confirms"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "the routes are ranked under storm, closure and window uncertainty",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank: Method::Decide",
   "join_evidence": "crates/medulla-decision-rank: Method::Decide"
  },
  {
   "node": "medulla-decision-policy",
   "class": "HardConstraint",
   "via": "the driver hours, the flood closures and the delivery windows are hard constraints",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-policy: bounded exact solve (specs/decision-engine)",
   "join_evidence": "crates/medulla-decision-policy: bounded exact solve (specs/decision-engine)"
  },
  {
   "node": "medulla-decision-outcomes",
   "class": "Outcome",
   "via": "the routing decision and its re-rank triggers are sealed",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-outcome-types",
   "join_evidence": "crates/medulla-decision-outcome-types"
  },
  {
   "node": "medulla-mining",
   "class": "AssociationRule",
   "via": "the closure and delay patterns are mined from the history",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-mining: itemsets, rules and deviations",
   "join_evidence": "crates/medulla-mining: itemsets, rules and deviations"
  },
  {
   "node": "medulla-federation",
   "class": "FederationPlan",
   "via": "the depot, carrier and city feeds are federated plans",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-federation: federated plans across sources",
   "join_evidence": "crates/medulla-federation: federated plans across sources"
  },
  {
   "node": "medulla-virtual-graph",
   "class": "SourceAuthority",
   "via": "the city and carrier sources keep their authority under one view",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-virtual-graph (specs/source-authority)",
   "join_evidence": "crates/medulla-virtual-graph (specs/source-authority)"
  },
  {
   "node": "medulla-owl-reasoner",
   "class": "ClassAssertion",
   "via": "the geospatial vocabulary classifies fixes, depots and closures into one query",
   "join_state": "EXISTS",
   "join_ref": "the core mappings on main (geospatial-v1 twenty classes)",
   "join_evidence": "the core mappings on main (geospatial-v1 twenty classes)"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every route keeps a window, a driver, a vehicle class and a closure check",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl: shapes and the commit-path guard",
   "join_evidence": "crates/medulla-shacl: shapes and the commit-path guard"
  },
  {
   "node": "medulla-document",
   "class": "Document",
   "via": "the routing packet and the carrier notices are documents with spans",
   "join_state": "EXISTS",
   "join_ref": "J071",
   "join_evidence": "capability classes and connector superclasses both name core:Document on main"
  }
 ],
 "hop_count": 18,
 "checks": [
  {
   "layer": "OWL",
   "what": "the geospatial vocabulary classifies fixes, depots and closures into one queried vocabulary"
  },
  {
   "layer": "SHACL",
   "what": "every route keeps a window, a driver, a vehicle class and a closure check"
  },
  {
   "layer": "statistical decision",
   "what": "routes ranked under storm, closure and window uncertainty; the quantum proposal is confirmed by the exact solver"
  }
 ],
 "actions": [
  {
   "action": "assemble the affected vehicles, windows and depots",
   "approval": "the logistics lead accepts the affected set"
  },
  {
   "action": "assign the quantum-proposed routes",
   "approval": "the dispatch lead approves each assignment; the hard constraints are enforced"
  },
  {
   "action": "seal the routing decision and its re-rank triggers",
   "approval": "the logistics lead signs the sealed verdict"
  }
 ],
 "agents": [
  "network agent assembles the depots, the fixes and the geometry base",
  "risk agent computes the storm, closure and window exposure",
  "route agent proposes the assignment and the solver confirms (human approval gate)",
  "watch agent re-ranks when new closures or weather land"
 ],
 "missing": [],
 "domains": [
  "quantum",
  "land-and-cities",
  "earth-and-safety"
 ],
 "competency_question": {
  "id": "CQ-UC-Q26",
  "question": "Can the quantum-logistics chain be walked end to end, in order, over the fixture graph?",
  "query": {
   "fixture": "hop-chain",
   "path": [
    "transit-mobility-mcp",
    "maritime-ais-mcp",
    "medulla-geo",
    "flight-sources-mcp",
    "weather-observations-mcp",
    "geo-news-mcp",
    "public-cameras-mcp",
    "medulla-tsdb",
    "medulla-quantum",
    "medulla-decision-rank",
    "medulla-decision-policy",
    "medulla-decision-outcomes",
    "medulla-mining",
    "medulla-federation",
    "medulla-virtual-graph",
    "medulla-owl-reasoner",
    "medulla-shacl",
    "medulla-document"
   ],
   "where": [],
   "collect": "node"
  },
  "expected": [
   "transit-mobility-mcp",
   "maritime-ais-mcp",
   "medulla-geo",
   "flight-sources-mcp",
   "weather-observations-mcp",
   "geo-news-mcp",
   "public-cameras-mcp",
   "medulla-tsdb",
   "medulla-quantum",
   "medulla-decision-rank",
   "medulla-decision-policy",
   "medulla-decision-outcomes",
   "medulla-mining",
   "medulla-federation",
   "medulla-virtual-graph",
   "medulla-owl-reasoner",
   "medulla-shacl",
   "medulla-document"
  ]
 }
}
```

## UC-Q27 — The home video archive: digitize, index, preserve

**Role:** family archivist · **Domains:** media, home-and-family · **Hops:** 17

> The family's video archive is a mess: tape captures, phone clips, a live stream and the recordings the tuner missed. Digitize, transcribe, index, make it searchable, and preserve it with provenance.

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `hdhomerun-mcp` | Recording | the tuner's missed recordings are captured from the lineup | EXISTS · J118 · waits on the engine property declaration |
| 2 | `media-downloader` | MediaArtifact | the phone clips and the web videos are downloaded artifacts | EXISTS · J118 · waits on the engine property declaration |
| 3 | `audio-transcriber` | WhisperTranscript | the audio tracks are transcribed | EXISTS · J076 |
| 4 | `medulla-audio-asr` | Transcript | the transcripts align with the engine's ASR vocabulary | EXISTS · J076 |
| 5 | `medulla-video` | Video | the digitized tapes are videos with tracks and keyframes | EXISTS · engine grounding |
| 6 | `medulla-image` | Image | the thumbnails and the frame grabs are images | EXISTS · engine grounding |
| 7 | `immich-api` | ImmichAsset | the family photos and the frame grabs are Immich assets | EXISTS · J118 · waits on the engine property declaration |
| 8 | `jellyfin-mcp` | MediaLibrary | the archive is served from the media library | EXISTS · J118 · waits on the engine property declaration |
| 9 | `gramps-mcp` | MediaAsset | the family videos are media assets in the tree, each needing a citation to its capture | EXISTS · J119 · waits on the engine property declaration |
| 10 | `archivebox-api` | WebSnapshot | the archived web pages around the family events are snapshots | EXISTS · J119 · waits on the engine property declaration |
| 11 | `webarchiver` | WebPageScreenshot | the governed captures screenshot the family sites | EXISTS · J119 · waits on the engine property declaration |
| 12 | `paperless-ngx-mcp` | PaperlessDocumentReference | the tape logs and the digitization receipts are archived references | EXISTS · J021 |
| 13 | `medulla-document` | Document | the digitization protocol and the provenance records are documents with spans | EXISTS · J071 |
| 14 | `medulla-shacl` | NodeShape | every item keeps a title, a source, a playability verdict and a provenance citation | EXISTS · engine grounding |
| 15 | `medulla-federation` | FederationPlan | the library, the archive and the tree are federated views | EXISTS · engine grounding |
| 16 | `medulla-tsdb` | TimeBucket | the capture and viewing history is time buckets | EXISTS · engine grounding |
| 17 | `medulla-decision-rank` | RankedOption | the preservation priorities are ranked under storage and decay | EXISTS · engine grounding |

### Checks

- **SHACL** — every item keeps a title, a source, a playability verdict and a provenance citation
- **statistical decision** — preservation priorities ranked under storage and decay

### Actions (each with its approval step)

1. digitize the tapes and capture the tuner misses — *approval:* the archivist accepts each digitization run
2. transcribe, index and link the provenance — *approval:* the archivist approves the index; the tree keeps its citations
3. serve the archive and set the preservation priorities — *approval:* the family approves what is served; storage limits are a hard constraint

### Agent graph

1. capture agent runs the tuner captures and the downloads
2. index agent transcribes, indexes and links the provenance to the tree and the archive
3. preserve agent ranks the preservation priorities (human approval gate)

### Missing joins this question exposes
None remain: every join this question exposes is on main; the steps that wait on the engine property declaration carry that tag in the hop chain above.

### Competency question (executable form)

> Which nodes of the video-archive walk are linked on main, and what do they gate?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'EXISTS'; collect `node`. Expected: 17 result(s). The machine-readable form is the `competency_question` block of the metadata below.

```json
{
 "id": "UC-Q27",
 "title": "The home video archive: digitize, index, preserve",
 "role": "family archivist",
 "showcase": null,
 "question": "The family's video archive is a mess: tape captures, phone clips, a live stream and the recordings the tuner missed. Digitize, transcribe, index, make it searchable, and preserve it with provenance.",
 "hops": [
  {
   "node": "hdhomerun-mcp",
   "class": "Recording",
   "via": "the tuner's missed recordings are captured from the lineup",
   "join_state": "EXISTS",
   "join_ref": "J118",
   "join_evidence": "media-library-link contract SCION-SOURCE-INGEST-R926.15 on scion-sdk main @ 95d0ec4; emitters on main: hdhomerun-mcp @ 0ffb937 (Recording; CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R008; tests/test_media_link_emission.py::test_a_recorded_movie_carries_the_key_the_contract_mints), media-downloader @ 0429798 (MediaArtifact; CONN-MEDIA-DOWNLOADER-R003; tests/test_media_link_emission.py::test_a_download_carries_the_key_the_contract_mints), audiobookshelf-mcp @ efb257c, owncast-agent @ 4b66b15, rom-manager @ 327541e, jellyfin-mcp @ 800dcef; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameMediaItem (the derived-property row is planned in the gap-ledger, M-11)"
  },
  {
   "node": "media-downloader",
   "class": "MediaArtifact",
   "via": "the phone clips and the web videos are downloaded artifacts",
   "join_state": "EXISTS",
   "join_ref": "J118",
   "join_evidence": "media-library-link contract SCION-SOURCE-INGEST-R926.15 on scion-sdk main @ 95d0ec4; emitters on main: hdhomerun-mcp @ 0ffb937 (Recording; CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R008; tests/test_media_link_emission.py::test_a_recorded_movie_carries_the_key_the_contract_mints), media-downloader @ 0429798 (MediaArtifact; CONN-MEDIA-DOWNLOADER-R003; tests/test_media_link_emission.py::test_a_download_carries_the_key_the_contract_mints), audiobookshelf-mcp @ efb257c, owncast-agent @ 4b66b15, rom-manager @ 327541e, jellyfin-mcp @ 800dcef; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameMediaItem (the derived-property row is planned in the gap-ledger, M-11)"
  },
  {
   "node": "audio-transcriber",
   "class": "WhisperTranscript",
   "via": "the audio tracks are transcribed",
   "join_state": "EXISTS",
   "join_ref": "J076",
   "join_evidence": "capability classes and connector superclasses both name core:Transcript on main"
  },
  {
   "node": "medulla-audio-asr",
   "class": "Transcript",
   "via": "the transcripts align with the engine's ASR vocabulary",
   "join_state": "EXISTS",
   "join_ref": "J076",
   "join_evidence": "capability classes and connector superclasses both name core:Transcript on main"
  },
  {
   "node": "medulla-video",
   "class": "Video",
   "via": "the digitized tapes are videos with tracks and keyframes",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-video (docs/capabilities.md)",
   "join_evidence": "crates/medulla-video (docs/capabilities.md)"
  },
  {
   "node": "medulla-image",
   "class": "Image",
   "via": "the thumbnails and the frame grabs are images",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-image (docs/capabilities.md)",
   "join_evidence": "crates/medulla-image (docs/capabilities.md)"
  },
  {
   "node": "immich-api",
   "class": "ImmichAsset",
   "via": "the family photos and the frame grabs are Immich assets",
   "join_state": "EXISTS",
   "join_ref": "J118",
   "join_evidence": "media-library-link contract SCION-SOURCE-INGEST-R926.15 on scion-sdk main @ 95d0ec4; emitters on main: hdhomerun-mcp @ 0ffb937 (Recording; CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R008; tests/test_media_link_emission.py::test_a_recorded_movie_carries_the_key_the_contract_mints), media-downloader @ 0429798 (MediaArtifact; CONN-MEDIA-DOWNLOADER-R003; tests/test_media_link_emission.py::test_a_download_carries_the_key_the_contract_mints), audiobookshelf-mcp @ efb257c, owncast-agent @ 4b66b15, rom-manager @ 327541e, jellyfin-mcp @ 800dcef; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameMediaItem (the derived-property row is planned in the gap-ledger, M-11)"
  },
  {
   "node": "jellyfin-mcp",
   "class": "MediaLibrary",
   "via": "the archive is served from the media library",
   "join_state": "EXISTS",
   "join_ref": "J118",
   "join_evidence": "media-library-link contract SCION-SOURCE-INGEST-R926.15 on scion-sdk main @ 95d0ec4; emitters on main: hdhomerun-mcp @ 0ffb937 (Recording; CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R008; tests/test_media_link_emission.py::test_a_recorded_movie_carries_the_key_the_contract_mints), media-downloader @ 0429798 (MediaArtifact; CONN-MEDIA-DOWNLOADER-R003; tests/test_media_link_emission.py::test_a_download_carries_the_key_the_contract_mints), audiobookshelf-mcp @ efb257c, owncast-agent @ 4b66b15, rom-manager @ 327541e, jellyfin-mcp @ 800dcef; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameMediaItem (the derived-property row is planned in the gap-ledger, M-11)"
  },
  {
   "node": "gramps-mcp",
   "class": "MediaAsset",
   "via": "the family videos are media assets in the tree, each needing a citation to its capture",
   "join_state": "EXISTS",
   "join_ref": "J119",
   "join_evidence": "source-citation-link contract SCION-SOURCE-INGEST-R926.17 on scion-sdk main @ 95d0ec4; emitters on main: archivebox-api @ a70474b (WebSnapshot; CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R012; tests/test_link_emission.py::test_a_snapshot_carries_the_normalized_citation_key), lucerna-mcp @ 648c25f (SearchResult; CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R007; tests/test_link_emission.py::test_a_record_carries_the_normalized_key), webarchiver @ bd181ae, gramps-mcp @ cfa2180, pulselink-mcp @ a7fa510; waits on the engine property declaration: medulla core @ c08fdc7 declares no citesCapture (the derived-property row is planned in the gap-ledger, M-13)"
  },
  {
   "node": "archivebox-api",
   "class": "WebSnapshot",
   "via": "the archived web pages around the family events are snapshots",
   "join_state": "EXISTS",
   "join_ref": "J119",
   "join_evidence": "source-citation-link contract SCION-SOURCE-INGEST-R926.17 on scion-sdk main @ 95d0ec4; emitters on main: archivebox-api @ a70474b (WebSnapshot; CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R012; tests/test_link_emission.py::test_a_snapshot_carries_the_normalized_citation_key), lucerna-mcp @ 648c25f (SearchResult; CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R007; tests/test_link_emission.py::test_a_record_carries_the_normalized_key), webarchiver @ bd181ae, gramps-mcp @ cfa2180, pulselink-mcp @ a7fa510; waits on the engine property declaration: medulla core @ c08fdc7 declares no citesCapture (the derived-property row is planned in the gap-ledger, M-13)"
  },
  {
   "node": "webarchiver",
   "class": "WebPageScreenshot",
   "via": "the governed captures screenshot the family sites",
   "join_state": "EXISTS",
   "join_ref": "J119",
   "join_evidence": "source-citation-link contract SCION-SOURCE-INGEST-R926.17 on scion-sdk main @ 95d0ec4; emitters on main: archivebox-api @ a70474b (WebSnapshot; CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R012; tests/test_link_emission.py::test_a_snapshot_carries_the_normalized_citation_key), lucerna-mcp @ 648c25f (SearchResult; CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R007; tests/test_link_emission.py::test_a_record_carries_the_normalized_key), webarchiver @ bd181ae, gramps-mcp @ cfa2180, pulselink-mcp @ a7fa510; waits on the engine property declaration: medulla core @ c08fdc7 declares no citesCapture (the derived-property row is planned in the gap-ledger, M-13)"
  },
  {
   "node": "paperless-ngx-mcp",
   "class": "PaperlessDocumentReference",
   "via": "the tape logs and the digitization receipts are archived references",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "medulla-document",
   "class": "Document",
   "via": "the digitization protocol and the provenance records are documents with spans",
   "join_state": "EXISTS",
   "join_ref": "J071",
   "join_evidence": "capability classes and connector superclasses both name core:Document on main"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every item keeps a title, a source, a playability verdict and a provenance citation",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl: shapes and the commit-path guard",
   "join_evidence": "crates/medulla-shacl: shapes and the commit-path guard"
  },
  {
   "node": "medulla-federation",
   "class": "FederationPlan",
   "via": "the library, the archive and the tree are federated views",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-federation: federated plans across sources",
   "join_evidence": "crates/medulla-federation: federated plans across sources"
  },
  {
   "node": "medulla-tsdb",
   "class": "TimeBucket",
   "via": "the capture and viewing history is time buckets",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tsdb: time_bucket and ASOF joins",
   "join_evidence": "crates/medulla-tsdb: time_bucket and ASOF joins"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "the preservation priorities are ranked under storage and decay",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank: Method::Decide",
   "join_evidence": "crates/medulla-decision-rank: Method::Decide"
  }
 ],
 "hop_count": 17,
 "checks": [
  {
   "layer": "SHACL",
   "what": "every item keeps a title, a source, a playability verdict and a provenance citation"
  },
  {
   "layer": "statistical decision",
   "what": "preservation priorities ranked under storage and decay"
  }
 ],
 "actions": [
  {
   "action": "digitize the tapes and capture the tuner misses",
   "approval": "the archivist accepts each digitization run"
  },
  {
   "action": "transcribe, index and link the provenance",
   "approval": "the archivist approves the index; the tree keeps its citations"
  },
  {
   "action": "serve the archive and set the preservation priorities",
   "approval": "the family approves what is served; storage limits are a hard constraint"
  }
 ],
 "agents": [
  "capture agent runs the tuner captures and the downloads",
  "index agent transcribes, indexes and links the provenance to the tree and the archive",
  "preserve agent ranks the preservation priorities (human approval gate)"
 ],
 "missing": [],
 "domains": [
  "media",
  "home-and-family"
 ],
 "competency_question": {
  "id": "CQ-UC-Q27",
  "question": "Which nodes of the video-archive walk are linked on main, and what do they gate?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "EXISTS"
    }
   ],
   "collect": "node"
  },
  "expected": [
   "hdhomerun-mcp",
   "media-downloader",
   "audio-transcriber",
   "medulla-audio-asr",
   "medulla-video",
   "medulla-image",
   "immich-api",
   "jellyfin-mcp",
   "gramps-mcp",
   "archivebox-api",
   "webarchiver",
   "paperless-ngx-mcp",
   "medulla-document",
   "medulla-shacl",
   "medulla-federation",
   "medulla-tsdb",
   "medulla-decision-rank"
  ]
 }
}
```

## UC-Q28 — Print and ship: forty enclosures with the board inside

**Role:** shop owner · **Domains:** making-hardware, engineering · **Hops:** 17

> A customer orders forty printed enclosures with the sensor board inside. Design checks, material, print farm, finishing, the label and the shipment: quote it, make it, ship it, and seal the order record.

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `craft-suite-api` | CadDrawing | the enclosure and the board mount are CAD drawings | EXISTS · J068 |
| 2 | `blender-connector` | Render | the product renders are made from the scene | EXISTS · J021 |
| 3 | `erpnext-agent` | Quotation | the quote for the run carries its lifecycle | EXISTS · J021 |
| 4 | `salesforce-agent` | Opportunity | the customer and the order are the CRM opportunity | EXISTS · J112 |
| 5 | `paperless-ngx-mcp` | PaperlessDocumentReference | the purchase orders and the shipping papers are archived references | EXISTS · J021 |
| 6 | `stirlingpdf-agent` | PdfPipeline | the labels and the packing lists are normalized through the PDF pipeline | EXISTS · J005 |
| 7 | `nextcloud-agent` | File | the build files and the customer packet are shared from the file hub | EXISTS · J112 |
| 8 | `emerald-exchange` | Account | the material prices are quoted from the market side | EXISTS · J004 |
| 9 | `medulla-shacl` | NodeShape | the fit and buildability shapes: clearance, wall thickness, connector keep-outs | EXISTS · engine grounding |
| 10 | `medulla-document` | Document | the order packet, the QC record and the shipping notice are documents with spans | EXISTS · J071 |
| 11 | `medulla-decision-rank` | RankedOption | make, buy or subcontract is ranked under price and lead time | EXISTS · engine grounding |
| 12 | `medulla-decision-policy` | HardConstraint | the promise date, the material lot and the QC gate are hard constraints | EXISTS · engine grounding |
| 13 | `medulla-decision-outcomes` | Outcome | the order verdict and the shipment seal | EXISTS · engine grounding |
| 14 | `medulla-prover` | Claim | the claim: every shipped unit passes the fit and QC gate | EXISTS · engine grounding |
| 15 | `medulla-mining` | AssociationRule | the defect and delay patterns are mined from the shop history | EXISTS · engine grounding |
| 16 | `medulla-owl-reasoner` | ClassAssertion | the order, part and shipment classes classify onto one vocabulary | EXISTS · engine grounding |
| 17 | `medulla-federation` | FederationPlan | the shop, the marketplace and the carrier feeds are federated plans | EXISTS · engine grounding |

### Checks

- **SHACL** — fit and buildability shapes: clearance, wall thickness, connector keep-outs
- **Lean** — every shipped unit passes the fit and QC gate (prover claim through the lean-mcp transport)
- **statistical decision** — make, buy or subcontract ranked under price and lead-time uncertainty

### Actions (each with its approval step)

1. quote the run and check the design — *approval:* the shop owner approves the quote; the fit shapes gate the design
2. print, finish and pack the units — *approval:* the shop floor lead accepts each batch; the QC gate is a hard constraint
3. ship and seal the order record — *approval:* the customer sign-off closes the order; the promise date is a hard constraint

### Agent graph

1. design agent checks the fit and the buildability shapes
2. shop agent quotes, prints and finishes the run (human approval gates)
3. ship agent packs, labels and ships (human approval gate)
4. seal agent files the order record and the QC evidence

### Missing joins this question exposes

- `pcb-fabrication` → served on main by tracewright-connector (CONN-TRACEWRIGHT-CONNECTOR-R004); the join waits on repository-manager naming the carrier in the workspace manifest
- `firmware-toolchain` → served on main by firmwright-connector (CONN-FIRMWRIGHT-CONNECTOR-R004); the join waits on repository-manager naming the carrier in the workspace manifest

### Competency question (executable form)

> Which classes on the print-and-ship chain have a join on main?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'EXISTS'; collect `class`. Expected: 17 result(s). The machine-readable form is the `competency_question` block of the metadata below.

```json
{
 "id": "UC-Q28",
 "title": "Print and ship: forty enclosures with the board inside",
 "role": "shop owner",
 "showcase": null,
 "question": "A customer orders forty printed enclosures with the sensor board inside. Design checks, material, print farm, finishing, the label and the shipment: quote it, make it, ship it, and seal the order record.",
 "hops": [
  {
   "node": "craft-suite-api",
   "class": "CadDrawing",
   "via": "the enclosure and the board mount are CAD drawings",
   "join_state": "EXISTS",
   "join_ref": "J068",
   "join_evidence": "connector ontology packs subClassOf core:WorkflowStep (sdlc_lifecycle-v1); mapping exists on main"
  },
  {
   "node": "blender-connector",
   "class": "Render",
   "via": "the product renders are made from the scene",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "erpnext-agent",
   "class": "Quotation",
   "via": "the quote for the run carries its lifecycle",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "salesforce-agent",
   "class": "Opportunity",
   "via": "the customer and the order are the CRM opportunity",
   "join_state": "EXISTS",
   "join_ref": "J112",
   "join_evidence": "customer-commitment-link contract SCION-SOURCE-INGEST-R926.8 on scion-sdk main @ 95d0ec4; emitters on main: twenty-mcp @ a248ba6 (Company; CONN-TWENTY-MCP-R003; tests/test_commitment_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), leanix-agent @ 0d74cf2; coversService is declared in medulla core (commercial-v1), so the join carries no engine wait"
  },
  {
   "node": "paperless-ngx-mcp",
   "class": "PaperlessDocumentReference",
   "via": "the purchase orders and the shipping papers are archived references",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "stirlingpdf-agent",
   "class": "PdfPipeline",
   "via": "the labels and the packing lists are normalized through the PDF pipeline",
   "join_state": "EXISTS",
   "join_ref": "J005",
   "join_evidence": "connector ontology packs subClassOf core:Action (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "nextcloud-agent",
   "class": "File",
   "via": "the build files and the customer packet are shared from the file hub",
   "join_state": "EXISTS",
   "join_ref": "J112",
   "join_evidence": "customer-commitment-link contract SCION-SOURCE-INGEST-R926.8 on scion-sdk main @ 95d0ec4; emitters on main: twenty-mcp @ a248ba6 (Company; CONN-TWENTY-MCP-R003; tests/test_commitment_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), leanix-agent @ 0d74cf2; coversService is declared in medulla core (commercial-v1), so the join carries no engine wait"
  },
  {
   "node": "emerald-exchange",
   "class": "Account",
   "via": "the material prices are quoted from the market side",
   "join_state": "EXISTS",
   "join_ref": "J004",
   "join_evidence": "connector ontology packs subClassOf core:Account (finance-v1); mapping exists on main"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "the fit and buildability shapes: clearance, wall thickness, connector keep-outs",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl: shapes and the commit-path guard",
   "join_evidence": "crates/medulla-shacl: shapes and the commit-path guard"
  },
  {
   "node": "medulla-document",
   "class": "Document",
   "via": "the order packet, the QC record and the shipping notice are documents with spans",
   "join_state": "EXISTS",
   "join_ref": "J071",
   "join_evidence": "capability classes and connector superclasses both name core:Document on main"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "make, buy or subcontract is ranked under price and lead time",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank: Method::Decide",
   "join_evidence": "crates/medulla-decision-rank: Method::Decide"
  },
  {
   "node": "medulla-decision-policy",
   "class": "HardConstraint",
   "via": "the promise date, the material lot and the QC gate are hard constraints",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-policy: bounded exact solve (specs/decision-engine)",
   "join_evidence": "crates/medulla-decision-policy: bounded exact solve (specs/decision-engine)"
  },
  {
   "node": "medulla-decision-outcomes",
   "class": "Outcome",
   "via": "the order verdict and the shipment seal",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-outcome-types",
   "join_evidence": "crates/medulla-decision-outcome-types"
  },
  {
   "node": "medulla-prover",
   "class": "Claim",
   "via": "the claim: every shipped unit passes the fit and QC gate",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-prover: Method::JustifyClaim",
   "join_evidence": "crates/medulla-prover: Method::JustifyClaim"
  },
  {
   "node": "medulla-mining",
   "class": "AssociationRule",
   "via": "the defect and delay patterns are mined from the shop history",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-mining: itemsets, rules and deviations",
   "join_evidence": "crates/medulla-mining: itemsets, rules and deviations"
  },
  {
   "node": "medulla-owl-reasoner",
   "class": "ClassAssertion",
   "via": "the order, part and shipment classes classify onto one vocabulary",
   "join_state": "EXISTS",
   "join_ref": "the core mappings on main",
   "join_evidence": "the core mappings on main"
  },
  {
   "node": "medulla-federation",
   "class": "FederationPlan",
   "via": "the shop, the marketplace and the carrier feeds are federated plans",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-federation: federated plans across sources",
   "join_evidence": "crates/medulla-federation: federated plans across sources"
  }
 ],
 "hop_count": 17,
 "checks": [
  {
   "layer": "SHACL",
   "what": "fit and buildability shapes: clearance, wall thickness, connector keep-outs"
  },
  {
   "layer": "Lean",
   "what": "every shipped unit passes the fit and QC gate (prover claim through the lean-mcp transport)"
  },
  {
   "layer": "statistical decision",
   "what": "make, buy or subcontract ranked under price and lead-time uncertainty"
  }
 ],
 "actions": [
  {
   "action": "quote the run and check the design",
   "approval": "the shop owner approves the quote; the fit shapes gate the design"
  },
  {
   "action": "print, finish and pack the units",
   "approval": "the shop floor lead accepts each batch; the QC gate is a hard constraint"
  },
  {
   "action": "ship and seal the order record",
   "approval": "the customer sign-off closes the order; the promise date is a hard constraint"
  }
 ],
 "agents": [
  "design agent checks the fit and the buildability shapes",
  "shop agent quotes, prints and finishes the run (human approval gates)",
  "ship agent packs, labels and ships (human approval gate)",
  "seal agent files the order record and the QC evidence"
 ],
 "missing": [
  "pcb-fabrication",
  "firmware-toolchain"
 ],
 "domains": [
  "making-hardware",
  "engineering"
 ],
 "competency_question": {
  "id": "CQ-UC-Q28",
  "question": "Which classes on the print-and-ship chain have a join on main?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "EXISTS"
    }
   ],
   "collect": "class"
  },
  "expected": [
   "CadDrawing",
   "Render",
   "Quotation",
   "Opportunity",
   "PaperlessDocumentReference",
   "PdfPipeline",
   "File",
   "Account",
   "NodeShape",
   "Document",
   "RankedOption",
   "HardConstraint",
   "Outcome",
   "Claim",
   "AssociationRule",
   "ClassAssertion",
   "FederationPlan"
  ]
 }
}
```

## UC-Q29 — The lakehouse replatform: cut it over without losing a row

**Role:** data platform lead · **Domains:** data-platforms, engineering · **Hops:** 34

> We replatform the lakehouse: a new Iceberg catalog, new compute, the CDC topics cut over, the dashboards re-pointed. Prove no data loss, rank the waves, and seal the migration.

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `lakekeeper-mcp` | IcebergCatalog | the new catalog replaces the old Iceberg catalog | EXISTS · J018 |
| 2 | `trino-mcp` | TrinoCatalog | the query engine re-points at the new catalog | EXISTS · J018 |
| 3 | `spark-mcp` | SparkApplication | the transform applications are re-pointed at the new tables | EXISTS · J009 |
| 4 | `kafka-mcp` | CdcConnector | the CDC connectors are cut over topic by topic | MISSING · gap:cdc-table-link |
| 5 | `sql-mcp` | DatabaseTable | the source tables whose changes flow through CDC | EXISTS · J113 · waits on the engine property declaration |
| 6 | `objectstore-mcp` | Bucket | the table data lands in the new buckets | EXISTS · J108 · waits on the engine property declaration |
| 7 | `documentdb-mcp` | DatabaseServer | the document store migrates with the platform | EXISTS · J052 |
| 8 | `data-science-mcp` | Dataset | the feature datasets are re-pointed at the new tables | EXISTS · J113 · waits on the engine property declaration |
| 9 | `grafana-mcp` | Dashboard | the dashboards are re-pointed at the new sources | EXISTS · J115 · waits on the engine property declaration |
| 10 | `uptime-kuma-agent` | StatusPage | the status page is re-pointed at the new platform | EXISTS · J115 · waits on the engine property declaration |
| 11 | `ansible-tower-mcp` | Job | the migration runbook runs as automation jobs | EXISTS · J108 · waits on the engine property declaration |
| 12 | `container-manager-mcp` | K8sCluster | the new cluster hosts the migration | EXISTS · J014 |
| 13 | `portainer-agent` | Stack | the platform stacks are re-deployed on the new endpoints | EXISTS · J108 · waits on the engine property declaration |
| 14 | `tunnel-manager` | Tunnel | the edge tunnels are cut over | EXISTS · J109 · waits on the engine property declaration |
| 15 | `medulla-federation` | FederationPlan | the old and new platforms are federated during the cutover | EXISTS · engine grounding |
| 16 | `medulla-virtual-graph` | VirtualMapping | the virtual graph maps old and new tables one-to-one with source authority | EXISTS · engine grounding |
| 17 | `medulla-tsdb` | TimeBucket | the freshness and lag metrics are time buckets during the cutover | EXISTS · engine grounding |
| 18 | `medulla-shacl` | NodeShape | every table keeps its freshness contract and owner through the move | EXISTS · engine grounding |
| 19 | `medulla-shex` | ShapeExpression | the catalog shapes validate at the graph boundary before each wave | EXISTS · engine grounding |
| 20 | `medulla-mining` | FrequentItemset | the load patterns are mined to schedule the cutover waves | EXISTS · engine grounding |
| 21 | `medulla-prover` | Claim | the claim: no table loses a row and no dashboard loses a source | EXISTS · engine grounding |
| 22 | `medulla-decision-rank` | RankedOption | the cutover waves are ranked by blast radius and effort | EXISTS · engine grounding |
| 23 | `medulla-decision-policy` | HardConstraint | the freeze windows and the rollback budget are hard constraints | EXISTS · engine grounding |
| 24 | `medulla-decision-outcomes` | Outcome | the migration verdicts are sealed per wave | EXISTS · engine grounding |
| 25 | `medulla-document` | Document | the runbook and the rollback plans are documents with spans | EXISTS · J071 |
| 26 | `medulla-repository-index` | CodeEntity | the transform code is indexed as code entities | INFERRABLE · J083 |
| 27 | `medulla-repository-ingest` | IngestEnvelope | the repository ingest feeds the index with one envelope, no second writer | EXISTS · engine grounding |
| 28 | `github-agent` | PullRequest | the migration changes land as pull requests | EXISTS · J003 |
| 29 | `plane-agent` | Issue | the migration tasks are plane Issues | EXISTS · J003 |
| 30 | `servicenow-api` | Change | the cutover windows are service changes | EXISTS · J021 |
| 31 | `mattermost-mcp` | Channel | the cutover timeline posts to the response Channel | EXISTS · J111 · waits on the engine property declaration |
| 32 | `langfuse-agent` | Generation | the agent runs during the migration are traced | EXISTS · J115 · waits on the engine property declaration |
| 33 | `medulla-owl-reasoner` | ClassAssertion | the catalog, table and pipeline classes classify onto one vocabulary | EXISTS · engine grounding |
| 34 | `medulla-sdlc` | ControlGate | the cutover gate approves each wave | EXISTS · engine grounding |

### Checks

- **SHACL** — every table keeps its freshness contract and owner through the move
- **Lean** — no table loses a row and no dashboard loses a source (prover claim through the lean-mcp transport)
- **OWL** — the catalog, table and pipeline classes classify onto one queried vocabulary
- **statistical decision** — cutover waves ranked by blast radius and effort under the freeze windows

### Actions (each with its approval step)

1. build the new catalog and re-point the engines — *approval:* the platform lead approves each re-pointing
2. cut over the CDC topics and the edge tunnels — *approval:* the on-call engineer approves each cutover window
3. re-point the dashboards and the status page — *approval:* the service owners accept their re-pointing
4. seal the migration per wave — *approval:* the platform lead signs each sealed verdict; rollback is automatic on a freshness breach

### Agent graph

1. platform agent builds the new catalog, the cluster and the stacks
2. data agent maps old and new tables in the virtual graph and watches freshness
3. cutover agent runs the waves in ranked order (human approval gates)
4. seal agent proves the claim and seals each wave's verdict

### Missing joins this question exposes

- `cdc-table-link` → SCION-CDC-TABLE-R001 filed in scion-sdk (3a7edf06); the join waits on kafka-mcp: the table side emits on main, the stream side never landed

### Competency question (executable form)

> Which nodes does the replatform walk mark MISSING, and what do they gate?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'MISSING'; collect `node`. Expected: 1 result(s). The machine-readable form is the `competency_question` block of the metadata below.

```json
{
 "id": "UC-Q29",
 "title": "The lakehouse replatform: cut it over without losing a row",
 "role": "data platform lead",
 "showcase": null,
 "question": "We replatform the lakehouse: a new Iceberg catalog, new compute, the CDC topics cut over, the dashboards re-pointed. Prove no data loss, rank the waves, and seal the migration.",
 "hops": [
  {
   "node": "lakekeeper-mcp",
   "class": "IcebergCatalog",
   "via": "the new catalog replaces the old Iceberg catalog",
   "join_state": "EXISTS",
   "join_ref": "J018",
   "join_evidence": "connector ontology packs subClassOf core:DataCatalog (dataplatform-v1); mapping exists on main"
  },
  {
   "node": "trino-mcp",
   "class": "TrinoCatalog",
   "via": "the query engine re-points at the new catalog",
   "join_state": "EXISTS",
   "join_ref": "J018",
   "join_evidence": "connector ontology packs subClassOf core:DataCatalog (dataplatform-v1); mapping exists on main"
  },
  {
   "node": "spark-mcp",
   "class": "SparkApplication",
   "via": "the transform applications are re-pointed at the new tables",
   "join_state": "EXISTS",
   "join_ref": "J009",
   "join_evidence": "connector ontology packs subClassOf core:Application (service_operations-v1); mapping exists on main"
  },
  {
   "node": "kafka-mcp",
   "class": "CdcConnector",
   "via": "the CDC connectors are cut over topic by topic",
   "join_state": "MISSING",
   "join_ref": "gap:cdc-table-link",
   "join_evidence": "No contract key links a database table to the change-data-capture topics carrying its changes; UC-Q2 needs the table-to-stream walk."
  },
  {
   "node": "sql-mcp",
   "class": "DatabaseTable",
   "via": "the source tables whose changes flow through CDC",
   "join_state": "EXISTS",
   "join_ref": "J113",
   "join_evidence": "code-data-link contract SCION-SOURCE-INGEST-R926.9 on scion-sdk main @ 95d0ec4; emitters on main: sql-mcp @ c42ec95 (DatabaseTable; CONN-SQL-MCP-CONNECTOR-CONTENT-R009; tests/test_link_emission.py::test_a_table_carries_the_normalized_key_of_each_contract), vector-mcp @ 0eee79d (VectorCollection; CONN-VECTOR-MCP-CONNECTOR-CONTENT-R003; tests/test_link_emission.py::test_a_collection_carries_the_normalized_key_of_its_store_and_name); waits on the engine property declaration: medulla core @ c08fdc7 declares no readsData (only readsDataset for transformation runs; the derived-property row is planned in the gap-ledger, M-5)"
  },
  {
   "node": "objectstore-mcp",
   "class": "Bucket",
   "via": "the table data lands in the new buckets",
   "join_state": "EXISTS",
   "join_ref": "J108",
   "join_evidence": "workload-inventory-link contract SCION-SOURCE-INGEST-R926.7 on scion-sdk main @ 95d0ec4; emitters on main: ansible-tower-mcp @ b90f5c2 (Host; CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_host_mints_the_shared_host_key_through_the_contract), home-assistant-agent @ 3aadadf (Device; CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008; tests/test_device_link_emission.py::test_a_device_with_a_hardware_address_carries_both_key_edges), portainer-agent @ 9d92a58, spark-mcp @ a16b94e, objectstore-mcp @ 3b1aa10, fan-manager @ 26782dd; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHost (the derived-property row is planned in the gap-ledger, M-3)"
  },
  {
   "node": "documentdb-mcp",
   "class": "DatabaseServer",
   "via": "the document store migrates with the platform",
   "join_state": "EXISTS",
   "join_ref": "J052",
   "join_evidence": "connector ontology packs subClassOf core:Server (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "data-science-mcp",
   "class": "Dataset",
   "via": "the feature datasets are re-pointed at the new tables",
   "join_state": "EXISTS",
   "join_ref": "J113",
   "join_evidence": "code-data-link contract SCION-SOURCE-INGEST-R926.9 on scion-sdk main @ 95d0ec4; emitters on main: sql-mcp @ c42ec95 (DatabaseTable; CONN-SQL-MCP-CONNECTOR-CONTENT-R009; tests/test_link_emission.py::test_a_table_carries_the_normalized_key_of_each_contract), vector-mcp @ 0eee79d (VectorCollection; CONN-VECTOR-MCP-CONNECTOR-CONTENT-R003; tests/test_link_emission.py::test_a_collection_carries_the_normalized_key_of_its_store_and_name); waits on the engine property declaration: medulla core @ c08fdc7 declares no readsData (only readsDataset for transformation runs; the derived-property row is planned in the gap-ledger, M-5)"
  },
  {
   "node": "grafana-mcp",
   "class": "Dashboard",
   "via": "the dashboards are re-pointed at the new sources",
   "join_state": "EXISTS",
   "join_ref": "J115",
   "join_evidence": "service-slo-link contract SCION-SOURCE-INGEST-R926.6 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), grafana-mcp @ 532ba24 (Dashboard; CONN-GRAFANA-MCP-R013; tests/test_service_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), langfuse-agent @ 64129c4, uptime-kuma-agent @ 0795a72, clarity-api @ cc565df, leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no observesService (the derived-property row is planned in the gap-ledger, M-2)"
  },
  {
   "node": "uptime-kuma-agent",
   "class": "StatusPage",
   "via": "the status page is re-pointed at the new platform",
   "join_state": "EXISTS",
   "join_ref": "J115",
   "join_evidence": "service-slo-link contract SCION-SOURCE-INGEST-R926.6 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), grafana-mcp @ 532ba24 (Dashboard; CONN-GRAFANA-MCP-R013; tests/test_service_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), langfuse-agent @ 64129c4, uptime-kuma-agent @ 0795a72, clarity-api @ cc565df, leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no observesService (the derived-property row is planned in the gap-ledger, M-2)"
  },
  {
   "node": "ansible-tower-mcp",
   "class": "Job",
   "via": "the migration runbook runs as automation jobs",
   "join_state": "EXISTS",
   "join_ref": "J108",
   "join_evidence": "workload-inventory-link contract SCION-SOURCE-INGEST-R926.7 on scion-sdk main @ 95d0ec4; emitters on main: ansible-tower-mcp @ b90f5c2 (Host; CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_host_mints_the_shared_host_key_through_the_contract), home-assistant-agent @ 3aadadf (Device; CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008; tests/test_device_link_emission.py::test_a_device_with_a_hardware_address_carries_both_key_edges), portainer-agent @ 9d92a58, spark-mcp @ a16b94e, objectstore-mcp @ 3b1aa10, fan-manager @ 26782dd; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHost (the derived-property row is planned in the gap-ledger, M-3)"
  },
  {
   "node": "container-manager-mcp",
   "class": "K8sCluster",
   "via": "the new cluster hosts the migration",
   "join_state": "EXISTS",
   "join_ref": "J014",
   "join_evidence": "connector ontology packs subClassOf core:ConfigurationItem (service_operations-v1); mapping exists on main"
  },
  {
   "node": "portainer-agent",
   "class": "Stack",
   "via": "the platform stacks are re-deployed on the new endpoints",
   "join_state": "EXISTS",
   "join_ref": "J108",
   "join_evidence": "workload-inventory-link contract SCION-SOURCE-INGEST-R926.7 on scion-sdk main @ 95d0ec4; emitters on main: ansible-tower-mcp @ b90f5c2 (Host; CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_a_host_mints_the_shared_host_key_through_the_contract), home-assistant-agent @ 3aadadf (Device; CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008; tests/test_device_link_emission.py::test_a_device_with_a_hardware_address_carries_both_key_edges), portainer-agent @ 9d92a58, spark-mcp @ a16b94e, objectstore-mcp @ 3b1aa10, fan-manager @ 26782dd; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHost (the derived-property row is planned in the gap-ledger, M-3)"
  },
  {
   "node": "tunnel-manager",
   "class": "Tunnel",
   "via": "the edge tunnels are cut over",
   "join_state": "EXISTS",
   "join_ref": "J109",
   "join_evidence": "network-edge-link contract SCION-SOURCE-INGEST-R926.10 on scion-sdk main @ 95d0ec4; emitters on main: caddy-mcp @ a58cdd7 (Upstream; CONN-CADDY-MCP-R003; tests/test_link_emission.py::test_an_upstream_source_record_mints_the_key_of_its_dial_host), cloudflare-mcp @ 5c7a149 (CloudflareOperation; CONN-CLOUDFLARE-MCP-R026; tests/test_link_emission.py::test_a_record_mints_the_shared_hostname_key_through_the_contract), adguard-home-agent @ a25584b, technitium-dns-mcp @ 8885b7a; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHostname (the derived-property row is planned in the gap-ledger, M-6)"
  },
  {
   "node": "medulla-federation",
   "class": "FederationPlan",
   "via": "the old and new platforms are federated during the cutover",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-federation: federated plans across sources",
   "join_evidence": "crates/medulla-federation: federated plans across sources"
  },
  {
   "node": "medulla-virtual-graph",
   "class": "VirtualMapping",
   "via": "the virtual graph maps old and new tables one-to-one with source authority",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-virtual-graph: OBDA mappings and source authority",
   "join_evidence": "crates/medulla-virtual-graph: OBDA mappings and source authority"
  },
  {
   "node": "medulla-tsdb",
   "class": "TimeBucket",
   "via": "the freshness and lag metrics are time buckets during the cutover",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tsdb: time_bucket and ASOF joins",
   "join_evidence": "crates/medulla-tsdb: time_bucket and ASOF joins"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every table keeps its freshness contract and owner through the move",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl: shapes and the commit-path guard",
   "join_evidence": "crates/medulla-shacl: shapes and the commit-path guard"
  },
  {
   "node": "medulla-shex",
   "class": "ShapeExpression",
   "via": "the catalog shapes validate at the graph boundary before each wave",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shex: Method::ShexValidate (docs/capabilities.md)",
   "join_evidence": "crates/medulla-shex: Method::ShexValidate (docs/capabilities.md)"
  },
  {
   "node": "medulla-mining",
   "class": "FrequentItemset",
   "via": "the load patterns are mined to schedule the cutover waves",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-mining: itemsets and rules over the committed history",
   "join_evidence": "crates/medulla-mining: itemsets and rules over the committed history"
  },
  {
   "node": "medulla-prover",
   "class": "Claim",
   "via": "the claim: no table loses a row and no dashboard loses a source",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-prover: Method::JustifyClaim",
   "join_evidence": "crates/medulla-prover: Method::JustifyClaim"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "the cutover waves are ranked by blast radius and effort",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank: Method::Decide",
   "join_evidence": "crates/medulla-decision-rank: Method::Decide"
  },
  {
   "node": "medulla-decision-policy",
   "class": "HardConstraint",
   "via": "the freeze windows and the rollback budget are hard constraints",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-policy: bounded exact solve (specs/decision-engine)",
   "join_evidence": "crates/medulla-decision-policy: bounded exact solve (specs/decision-engine)"
  },
  {
   "node": "medulla-decision-outcomes",
   "class": "Outcome",
   "via": "the migration verdicts are sealed per wave",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-outcome-types",
   "join_evidence": "crates/medulla-decision-outcome-types"
  },
  {
   "node": "medulla-document",
   "class": "Document",
   "via": "the runbook and the rollback plans are documents with spans",
   "join_state": "EXISTS",
   "join_ref": "J071",
   "join_evidence": "capability classes and connector superclasses both name core:Document on main"
  },
  {
   "node": "medulla-repository-index",
   "class": "CodeEntity",
   "via": "the transform code is indexed as code entities",
   "join_state": "INFERRABLE",
   "join_ref": "J083",
   "join_evidence": "repository hydration links indexed entities into the specification bridge: nine typed relations (governsSpecification, specifiedBy, testedBy, releasedIn, ownedByService ...) committed in one envelope (medulla specs/repository-index-and-ingestion MEDULLA-REPO-INGEST-R009/R009.2); enrichment links routes and IaC resources to their owning service (MEDULLA-REPO-INGEST-R602.3)"
  },
  {
   "node": "medulla-repository-ingest",
   "class": "IngestEnvelope",
   "via": "the repository ingest feeds the index with one envelope, no second writer",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-h-ingest-repository: Method::IndexRepository (specs/repository-index-and-ingestion)",
   "join_evidence": "crates/medulla-h-ingest-repository: Method::IndexRepository (specs/repository-index-and-ingestion)"
  },
  {
   "node": "github-agent",
   "class": "PullRequest",
   "via": "the migration changes land as pull requests",
   "join_state": "EXISTS",
   "join_ref": "J003",
   "join_evidence": "source_meta ontology_class hints on main declare Issue"
  },
  {
   "node": "plane-agent",
   "class": "Issue",
   "via": "the migration tasks are plane Issues",
   "join_state": "EXISTS",
   "join_ref": "J003",
   "join_evidence": "source_meta ontology_class hints on main declare Issue"
  },
  {
   "node": "servicenow-api",
   "class": "Change",
   "via": "the cutover windows are service changes",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "mattermost-mcp",
   "class": "Channel",
   "via": "the cutover timeline posts to the response Channel",
   "join_state": "EXISTS",
   "join_ref": "J111",
   "join_evidence": "incident-timeline-link contract SCION-SOURCE-INGEST-R926.5 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (Incident, ChangeRequest; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_incidents_and_changes_share_the_number_key_nodes), mattermost-mcp @ e600521 (Channel; CONN-MATTERMOST-MCP-CONNECTOR-CONTENT-R004; tests/test_link_emission.py::test_a_channel_references_the_shared_incident_and_change_key_nodes), listmonk-api @ c7155fa; waits on the engine property declaration: medulla core @ c08fdc7 declares no timelineChannel (the derived-property row is planned in the gap-ledger, M-1)"
  },
  {
   "node": "langfuse-agent",
   "class": "Generation",
   "via": "the agent runs during the migration are traced",
   "join_state": "EXISTS",
   "join_ref": "J115",
   "join_evidence": "service-slo-link contract SCION-SOURCE-INGEST-R926.6 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (CmdbBusinessService; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links), grafana-mcp @ 532ba24 (Dashboard; CONN-GRAFANA-MCP-R013; tests/test_service_link_edge.py::test_the_emitted_key_is_the_contracts_own_key), langfuse-agent @ 64129c4, uptime-kuma-agent @ 0795a72, clarity-api @ cc565df, leanix-agent @ 0d74cf2; waits on the engine property declaration: medulla core @ c08fdc7 declares no observesService (the derived-property row is planned in the gap-ledger, M-2)"
  },
  {
   "node": "medulla-owl-reasoner",
   "class": "ClassAssertion",
   "via": "the catalog, table and pipeline classes classify onto one vocabulary",
   "join_state": "EXISTS",
   "join_ref": "the core mappings on main (dataplatform-v1)",
   "join_evidence": "the core mappings on main (dataplatform-v1)"
  },
  {
   "node": "medulla-sdlc",
   "class": "ControlGate",
   "via": "the cutover gate approves each wave",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-sdlc; ontology sdlc_lifecycle-v1",
   "join_evidence": "crates/medulla-sdlc; ontology sdlc_lifecycle-v1"
  }
 ],
 "hop_count": 34,
 "checks": [
  {
   "layer": "SHACL",
   "what": "every table keeps its freshness contract and owner through the move"
  },
  {
   "layer": "Lean",
   "what": "no table loses a row and no dashboard loses a source (prover claim through the lean-mcp transport)"
  },
  {
   "layer": "OWL",
   "what": "the catalog, table and pipeline classes classify onto one queried vocabulary"
  },
  {
   "layer": "statistical decision",
   "what": "cutover waves ranked by blast radius and effort under the freeze windows"
  }
 ],
 "actions": [
  {
   "action": "build the new catalog and re-point the engines",
   "approval": "the platform lead approves each re-pointing"
  },
  {
   "action": "cut over the CDC topics and the edge tunnels",
   "approval": "the on-call engineer approves each cutover window"
  },
  {
   "action": "re-point the dashboards and the status page",
   "approval": "the service owners accept their re-pointing"
  },
  {
   "action": "seal the migration per wave",
   "approval": "the platform lead signs each sealed verdict; rollback is automatic on a freshness breach"
  }
 ],
 "agents": [
  "platform agent builds the new catalog, the cluster and the stacks",
  "data agent maps old and new tables in the virtual graph and watches freshness",
  "cutover agent runs the waves in ranked order (human approval gates)",
  "seal agent proves the claim and seals each wave's verdict"
 ],
 "missing": [
  "cdc-table-link"
 ],
 "domains": [
  "data-platforms",
  "engineering"
 ],
 "competency_question": {
  "id": "CQ-UC-Q29",
  "question": "Which nodes does the replatform walk mark MISSING, and what do they gate?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "MISSING"
    }
   ],
   "collect": "node"
  },
  "expected": [
   "kafka-mcp"
  ]
 }
}
```

## UC-Q30 — The third-party breach: contain, notify, seal

**Role:** CISO · **Domains:** security, identity, enterprise-architecture-privacy, data-platforms · **Hops:** 34

> A vendor that holds our customers' data is breached. What did they hold, who is affected, which obligations fire by when — contain it, notify, and seal the verdict.

### Hop chain

| # | Node | Class | What this hop contributes | Join |
|---|---|---|---|---|
| 1 | `salesforce-agent` | Contact | the customer contacts the vendor's CRM held | EXISTS · J040 |
| 2 | `twenty-mcp` | CrmNote | the notes the vendor kept on the same customers | EXISTS · J021 |
| 3 | `emerald-exchange` | KYCRecord | the KYC records the vendor held | EXISTS · J021 |
| 4 | `onetrust-api` | DataSubject | the data subjects whose personal data the vendor processed | EXISTS · J110 · waits on the engine property declaration |
| 5 | `onetrust-api` | PrivacyIncident | the breach is a PrivacyIncident in the privacy register | EXISTS · J028 |
| 6 | `ciso-assistant-api` | Incident | the security incident opens in the compliance platform | EXISTS · J110 · waits on the engine property declaration |
| 7 | `legal-peripherals-mcp` | RegulatoryFiling | the breach notifications are regulatory filings | EXISTS · J021 |
| 8 | `legal-peripherals-mcp` | Obligation | the notification obligations by statute and by contract | EXISTS · J021 |
| 9 | `openbao-mcp` | Credential | the vendor's secret store held our integration credentials | EXISTS · J052 |
| 10 | `vaultwarden-mcp` | VaultwardenLoginItem | the vault items the vendor's staff held | EXISTS · J017 |
| 11 | `github-agent` | PullRequest | the vendor's public repository leaked the token | EXISTS · J106 · waits on the engine property declaration |
| 12 | `dockerhub-api` | AccessToken | the registry tokens the leak exposes | EXISTS · J017 |
| 13 | `lgtm-mcp` | AlertGroup | the scanner's alert group fired on the leak | EXISTS · J059 |
| 14 | `keycloak-agent` | User | the vendor's IdP accounts for our federated users | EXISTS · J040 |
| 15 | `okta-agent` | GroupRule | the group rules that should have contained the anomalous access | EXISTS · J044 |
| 16 | `microsoft-agent` | SecurityIncident | the M365 security incident correlates the sign-in anomalies | EXISTS · J111 · waits on the engine property declaration |
| 17 | `servicenow-api` | Incident | the incident record opens the change | EXISTS · J111 · waits on the engine property declaration |
| 18 | `mattermost-mcp` | Channel | the response timeline posts to the Channel | EXISTS · J111 · waits on the engine property declaration |
| 19 | `listmonk-api` | TransactionalMessage | the customer notices run as transactional messages | EXISTS · J111 · waits on the engine property declaration |
| 20 | `postiz-agent` | SocialNotification | the public statement posts as a social notification | EXISTS · J034 |
| 21 | `caddy-mcp` | Route | the exposed hostnames are Caddy Routes to their Upstreams | EXISTS · J109 · waits on the engine property declaration |
| 22 | `cloudflare-mcp` | CloudflareOperation | the edge DNS and proxy operations for the same hostnames | EXISTS · J109 · waits on the engine property declaration |
| 23 | `technitium-dns-mcp` | DnsAdminAccount | the DNS admin account the attacker may hold | EXISTS · J004 |
| 24 | `tunnel-manager` | SecurityAudit | the audit trail of the tunnels | EXISTS · J010 |
| 25 | `frigate-mcp` | FrigateDetection | the office camera detections corroborate the physical access | EXISTS · J037 |
| 26 | `medulla-tsdb` | TimeBucket | the sign-in and access history is time buckets as-of the breach | EXISTS · engine grounding |
| 27 | `medulla-owl-reasoner` | ClassAssertion | the breach closure (vendor to secret to identity to data to obligation) is a transitive chain | EXISTS · engine grounding |
| 28 | `medulla-shacl` | NodeShape | every exposed secret and account has an owner, a rotation and a revocation | EXISTS · engine grounding |
| 29 | `medulla-shex` | ShapeExpression | the notification payloads conform to the regulator's shapes | EXISTS · engine grounding |
| 30 | `medulla-prover` | Claim | the containment claim: no running service is left without a valid credential | EXISTS · engine grounding |
| 31 | `medulla-document` | Document | the notification packets and the evidence are documents with spans | EXISTS · J071 |
| 32 | `medulla-decision-policy` | HardConstraint | the notification deadlines and the containment budget are hard constraints | EXISTS · engine grounding |
| 33 | `medulla-decision-rank` | RankedOption | the notification and containment options are ranked by deadline and exposure | EXISTS · engine grounding |
| 34 | `medulla-decision-outcomes` | Outcome | the breach verdict and its seal | EXISTS · engine grounding |

### Checks

- **OWL** — the breach closure is materialized through the identity and access vocabulary
- **SHACL** — every exposed secret and account has an owner, a rotation and a revocation
- **ShEx** — the notification payloads conform to the regulator's shapes at the graph boundary
- **Lean** — no running service is left without a valid credential (prover claim through the lean-mcp transport)
- **statistical decision** — notification and containment options ranked by deadline and exposure

### Actions (each with its approval step)

1. rotate the exposed credentials and revoke the sessions — *approval:* the security lead approves each rotation; the identity owner co-signs
2. assemble the affected data subjects and the obligations — *approval:* the privacy officer accepts the affected set; the deadlines are hard constraints
3. file the notifications and post the timeline — *approval:* the compliance officer and counsel approve each filing
4. seal the breach verdict — *approval:* the CISO signs the sealed verdict; the board is notified

### Agent graph

1. identity agent walks the vendor's accounts through both IdPs and assembles the reachability query
2. secret agent proposes the rotation order and stages the writes (human approval gate)
3. privacy agent assembles the data subjects, the obligations and the filings (human approval gate)
4. compliance agent files the notifications, the timeline and the sealed verdict

### Missing joins this question exposes
None remain: every join this question exposes is on main; the steps that wait on the engine property declaration carry that tag in the hop chain above.

### Competency question (executable form)

> Which nodes of the breach walk are linked on main, and what do they gate?

Run against the fixture graph built from this question's own hop chain: walk the full hop chain; filter join_state == 'EXISTS'; collect `node`. Expected: 34 result(s). The machine-readable form is the `competency_question` block of the metadata below.

```json
{
 "id": "UC-Q30",
 "title": "The third-party breach: contain, notify, seal",
 "role": "CISO",
 "showcase": null,
 "question": "A vendor that holds our customers' data is breached. What did they hold, who is affected, which obligations fire by when \u2014 contain it, notify, and seal the verdict.",
 "hops": [
  {
   "node": "salesforce-agent",
   "class": "Contact",
   "via": "the customer contacts the vendor's CRM held",
   "join_state": "EXISTS",
   "join_ref": "J040",
   "join_evidence": "connector ontology packs subClassOf core:Person (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "twenty-mcp",
   "class": "CrmNote",
   "via": "the notes the vendor kept on the same customers",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "emerald-exchange",
   "class": "KYCRecord",
   "via": "the KYC records the vendor held",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "onetrust-api",
   "class": "DataSubject",
   "via": "the data subjects whose personal data the vendor processed",
   "join_state": "EXISTS",
   "join_ref": "J110",
   "join_evidence": "control-evidence-link contract SCION-SOURCE-INGEST-R926.12 on scion-sdk main @ 95d0ec4; emitters on main: ciso-assistant-api @ e19cb57 (compliance_assessment; CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_an_assessment_carries_its_framework_slug_and_reference), servicenow-api @ 611fc77 (Incident; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_an_incident_references_the_control_it_evidences); waits on the engine property declaration: medulla core @ c08fdc7 declares no evidencesControl (the derived-property row is planned in the gap-ledger, M-8)"
  },
  {
   "node": "onetrust-api",
   "class": "PrivacyIncident",
   "via": "the breach is a PrivacyIncident in the privacy register",
   "join_state": "EXISTS",
   "join_ref": "J028",
   "join_evidence": "connector ontology packs subClassOf core:Incident (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "ciso-assistant-api",
   "class": "Incident",
   "via": "the security incident opens in the compliance platform",
   "join_state": "EXISTS",
   "join_ref": "J110",
   "join_evidence": "control-evidence-link contract SCION-SOURCE-INGEST-R926.12 on scion-sdk main @ 95d0ec4; emitters on main: ciso-assistant-api @ e19cb57 (compliance_assessment; CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R005; tests/test_link_emission.py::test_an_assessment_carries_its_framework_slug_and_reference), servicenow-api @ 611fc77 (Incident; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_an_incident_references_the_control_it_evidences); waits on the engine property declaration: medulla core @ c08fdc7 declares no evidencesControl (the derived-property row is planned in the gap-ledger, M-8)"
  },
  {
   "node": "legal-peripherals-mcp",
   "class": "RegulatoryFiling",
   "via": "the breach notifications are regulatory filings",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "legal-peripherals-mcp",
   "class": "Obligation",
   "via": "the notification obligations by statute and by contract",
   "join_state": "EXISTS",
   "join_ref": "J021",
   "join_evidence": "connector ontology packs subClassOf core:Document (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "openbao-mcp",
   "class": "Credential",
   "via": "the vendor's secret store held our integration credentials",
   "join_state": "EXISTS",
   "join_ref": "J052",
   "join_evidence": "connector ontology packs subClassOf core:Server (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "vaultwarden-mcp",
   "class": "VaultwardenLoginItem",
   "via": "the vault items the vendor's staff held",
   "join_state": "EXISTS",
   "join_ref": "J017",
   "join_evidence": "connector ontology packs subClassOf core:Credential (hr-v1); mapping exists on main"
  },
  {
   "node": "github-agent",
   "class": "PullRequest",
   "via": "the vendor's public repository leaked the token",
   "join_state": "EXISTS",
   "join_ref": "J106",
   "join_evidence": "secret-repo-reference contract SCION-SOURCE-INGEST-R926.14 on scion-sdk main @ 95d0ec4; emitters on main: github-agent @ 077199c (Repository; CONN-GITHUB-AGENT-CONNECTOR-CONTENT-R011; tests/test_secret_repo_link.py::test_repository_edge_mints_the_shared_key_through_the_contract), openbao-mcp @ d2d4eaa (SecretMount; CONN-OPENBAO-MCP-CONNECTOR-CONTENT-R007; tests/test_secret_repo_link.py::test_mount_edge_mints_the_shared_key_through_the_contract), lgtm-mcp @ cbd4cb1 (Alert; CONN-LGTM-MCP-CONNECTOR-CONTENT-R004); waits on the engine property declaration: medulla core @ c08fdc7 declares no securesRepository (the derived-property row is planned in the gap-ledger, M-10)"
  },
  {
   "node": "dockerhub-api",
   "class": "AccessToken",
   "via": "the registry tokens the leak exposes",
   "join_state": "EXISTS",
   "join_ref": "J017",
   "join_evidence": "connector ontology packs subClassOf core:Credential (hr-v1); mapping exists on main"
  },
  {
   "node": "lgtm-mcp",
   "class": "AlertGroup",
   "via": "the scanner's alert group fired on the leak",
   "join_state": "EXISTS",
   "join_ref": "J059",
   "join_evidence": "connector ontology packs subClassOf core:System (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "keycloak-agent",
   "class": "User",
   "via": "the vendor's IdP accounts for our federated users",
   "join_state": "EXISTS",
   "join_ref": "J040",
   "join_evidence": "connector ontology packs subClassOf core:Person (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "okta-agent",
   "class": "GroupRule",
   "via": "the group rules that should have contained the anomalous access",
   "join_state": "EXISTS",
   "join_ref": "J044",
   "join_evidence": "connector ontology packs subClassOf core:Policy (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "microsoft-agent",
   "class": "SecurityIncident",
   "via": "the M365 security incident correlates the sign-in anomalies",
   "join_state": "EXISTS",
   "join_ref": "J111",
   "join_evidence": "incident-timeline-link contract SCION-SOURCE-INGEST-R926.5 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (Incident, ChangeRequest; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_incidents_and_changes_share_the_number_key_nodes), mattermost-mcp @ e600521 (Channel; CONN-MATTERMOST-MCP-CONNECTOR-CONTENT-R004; tests/test_link_emission.py::test_a_channel_references_the_shared_incident_and_change_key_nodes), listmonk-api @ c7155fa; waits on the engine property declaration: medulla core @ c08fdc7 declares no timelineChannel (the derived-property row is planned in the gap-ledger, M-1)"
  },
  {
   "node": "servicenow-api",
   "class": "Incident",
   "via": "the incident record opens the change",
   "join_state": "EXISTS",
   "join_ref": "J111",
   "join_evidence": "incident-timeline-link contract SCION-SOURCE-INGEST-R926.5 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (Incident, ChangeRequest; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_incidents_and_changes_share_the_number_key_nodes), mattermost-mcp @ e600521 (Channel; CONN-MATTERMOST-MCP-CONNECTOR-CONTENT-R004; tests/test_link_emission.py::test_a_channel_references_the_shared_incident_and_change_key_nodes), listmonk-api @ c7155fa; waits on the engine property declaration: medulla core @ c08fdc7 declares no timelineChannel (the derived-property row is planned in the gap-ledger, M-1)"
  },
  {
   "node": "mattermost-mcp",
   "class": "Channel",
   "via": "the response timeline posts to the Channel",
   "join_state": "EXISTS",
   "join_ref": "J111",
   "join_evidence": "incident-timeline-link contract SCION-SOURCE-INGEST-R926.5 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (Incident, ChangeRequest; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_incidents_and_changes_share_the_number_key_nodes), mattermost-mcp @ e600521 (Channel; CONN-MATTERMOST-MCP-CONNECTOR-CONTENT-R004; tests/test_link_emission.py::test_a_channel_references_the_shared_incident_and_change_key_nodes), listmonk-api @ c7155fa; waits on the engine property declaration: medulla core @ c08fdc7 declares no timelineChannel (the derived-property row is planned in the gap-ledger, M-1)"
  },
  {
   "node": "listmonk-api",
   "class": "TransactionalMessage",
   "via": "the customer notices run as transactional messages",
   "join_state": "EXISTS",
   "join_ref": "J111",
   "join_evidence": "incident-timeline-link contract SCION-SOURCE-INGEST-R926.5 on scion-sdk main @ 95d0ec4; emitters on main: servicenow-api @ 611fc77 (Incident, ChangeRequest; CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014; tests/test_link_emission.py::test_incidents_and_changes_share_the_number_key_nodes), mattermost-mcp @ e600521 (Channel; CONN-MATTERMOST-MCP-CONNECTOR-CONTENT-R004; tests/test_link_emission.py::test_a_channel_references_the_shared_incident_and_change_key_nodes), listmonk-api @ c7155fa; waits on the engine property declaration: medulla core @ c08fdc7 declares no timelineChannel (the derived-property row is planned in the gap-ledger, M-1)"
  },
  {
   "node": "postiz-agent",
   "class": "SocialNotification",
   "via": "the public statement posts as a social notification",
   "join_state": "EXISTS",
   "join_ref": "J034",
   "join_evidence": "connector ontology packs subClassOf core:Message (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "caddy-mcp",
   "class": "Route",
   "via": "the exposed hostnames are Caddy Routes to their Upstreams",
   "join_state": "EXISTS",
   "join_ref": "J109",
   "join_evidence": "network-edge-link contract SCION-SOURCE-INGEST-R926.10 on scion-sdk main @ 95d0ec4; emitters on main: caddy-mcp @ a58cdd7 (Upstream; CONN-CADDY-MCP-R003; tests/test_link_emission.py::test_an_upstream_source_record_mints_the_key_of_its_dial_host), cloudflare-mcp @ 5c7a149 (CloudflareOperation; CONN-CLOUDFLARE-MCP-R026; tests/test_link_emission.py::test_a_record_mints_the_shared_hostname_key_through_the_contract), adguard-home-agent @ a25584b, technitium-dns-mcp @ 8885b7a; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHostname (the derived-property row is planned in the gap-ledger, M-6)"
  },
  {
   "node": "cloudflare-mcp",
   "class": "CloudflareOperation",
   "via": "the edge DNS and proxy operations for the same hostnames",
   "join_state": "EXISTS",
   "join_ref": "J109",
   "join_evidence": "network-edge-link contract SCION-SOURCE-INGEST-R926.10 on scion-sdk main @ 95d0ec4; emitters on main: caddy-mcp @ a58cdd7 (Upstream; CONN-CADDY-MCP-R003; tests/test_link_emission.py::test_an_upstream_source_record_mints_the_key_of_its_dial_host), cloudflare-mcp @ 5c7a149 (CloudflareOperation; CONN-CLOUDFLARE-MCP-R026; tests/test_link_emission.py::test_a_record_mints_the_shared_hostname_key_through_the_contract), adguard-home-agent @ a25584b, technitium-dns-mcp @ 8885b7a; waits on the engine property declaration: medulla core @ c08fdc7 declares no sameHostname (the derived-property row is planned in the gap-ledger, M-6)"
  },
  {
   "node": "technitium-dns-mcp",
   "class": "DnsAdminAccount",
   "via": "the DNS admin account the attacker may hold",
   "join_state": "EXISTS",
   "join_ref": "J004",
   "join_evidence": "connector ontology packs subClassOf core:Account (finance-v1); mapping exists on main"
  },
  {
   "node": "tunnel-manager",
   "class": "SecurityAudit",
   "via": "the audit trail of the tunnels",
   "join_state": "EXISTS",
   "join_ref": "J010",
   "join_evidence": "connector ontology packs subClassOf core:Assessment (trm-v1); mapping exists on main"
  },
  {
   "node": "frigate-mcp",
   "class": "FrigateDetection",
   "via": "the office camera detections corroborate the physical access",
   "join_state": "EXISTS",
   "join_ref": "J037",
   "join_evidence": "connector ontology packs subClassOf core:Observation (core-foundation-v1); mapping exists on main"
  },
  {
   "node": "medulla-tsdb",
   "class": "TimeBucket",
   "via": "the sign-in and access history is time buckets as-of the breach",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-tsdb: time_bucket and ASOF joins",
   "join_evidence": "crates/medulla-tsdb: time_bucket and ASOF joins"
  },
  {
   "node": "medulla-owl-reasoner",
   "class": "ClassAssertion",
   "via": "the breach closure (vendor to secret to identity to data to obligation) is a transitive chain",
   "join_state": "EXISTS",
   "join_ref": "the core mappings on main: identity-v1 and the access vocabulary",
   "join_evidence": "the core mappings on main: identity-v1 and the access vocabulary"
  },
  {
   "node": "medulla-shacl",
   "class": "NodeShape",
   "via": "every exposed secret and account has an owner, a rotation and a revocation",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shacl: Method::ShaclValidate and the commit-write guard",
   "join_evidence": "crates/medulla-shacl: Method::ShaclValidate and the commit-write guard"
  },
  {
   "node": "medulla-shex",
   "class": "ShapeExpression",
   "via": "the notification payloads conform to the regulator's shapes",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-shex: Method::ShexValidate (docs/capabilities.md)",
   "join_evidence": "crates/medulla-shex: Method::ShexValidate (docs/capabilities.md)"
  },
  {
   "node": "medulla-prover",
   "class": "Claim",
   "via": "the containment claim: no running service is left without a valid credential",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-prover: Method::JustifyClaim with the lean-mcp client adapter",
   "join_evidence": "crates/medulla-prover: Method::JustifyClaim with the lean-mcp client adapter"
  },
  {
   "node": "medulla-document",
   "class": "Document",
   "via": "the notification packets and the evidence are documents with spans",
   "join_state": "EXISTS",
   "join_ref": "J071",
   "join_evidence": "capability classes and connector superclasses both name core:Document on main"
  },
  {
   "node": "medulla-decision-policy",
   "class": "HardConstraint",
   "via": "the notification deadlines and the containment budget are hard constraints",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-policy: bounded exact solve (specs/decision-engine)",
   "join_evidence": "crates/medulla-decision-policy: bounded exact solve (specs/decision-engine)"
  },
  {
   "node": "medulla-decision-rank",
   "class": "RankedOption",
   "via": "the notification and containment options are ranked by deadline and exposure",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-rank: Method::Decide",
   "join_evidence": "crates/medulla-decision-rank: Method::Decide"
  },
  {
   "node": "medulla-decision-outcomes",
   "class": "Outcome",
   "via": "the breach verdict and its seal",
   "join_state": "EXISTS",
   "join_ref": "crates/medulla-decision-outcome-types",
   "join_evidence": "crates/medulla-decision-outcome-types"
  }
 ],
 "hop_count": 34,
 "checks": [
  {
   "layer": "OWL",
   "what": "the breach closure is materialized through the identity and access vocabulary"
  },
  {
   "layer": "SHACL",
   "what": "every exposed secret and account has an owner, a rotation and a revocation"
  },
  {
   "layer": "ShEx",
   "what": "the notification payloads conform to the regulator's shapes at the graph boundary"
  },
  {
   "layer": "Lean",
   "what": "no running service is left without a valid credential (prover claim through the lean-mcp transport)"
  },
  {
   "layer": "statistical decision",
   "what": "notification and containment options ranked by deadline and exposure"
  }
 ],
 "actions": [
  {
   "action": "rotate the exposed credentials and revoke the sessions",
   "approval": "the security lead approves each rotation; the identity owner co-signs"
  },
  {
   "action": "assemble the affected data subjects and the obligations",
   "approval": "the privacy officer accepts the affected set; the deadlines are hard constraints"
  },
  {
   "action": "file the notifications and post the timeline",
   "approval": "the compliance officer and counsel approve each filing"
  },
  {
   "action": "seal the breach verdict",
   "approval": "the CISO signs the sealed verdict; the board is notified"
  }
 ],
 "agents": [
  "identity agent walks the vendor's accounts through both IdPs and assembles the reachability query",
  "secret agent proposes the rotation order and stages the writes (human approval gate)",
  "privacy agent assembles the data subjects, the obligations and the filings (human approval gate)",
  "compliance agent files the notifications, the timeline and the sealed verdict"
 ],
 "missing": [],
 "domains": [
  "security",
  "identity",
  "enterprise-architecture-privacy",
  "data-platforms"
 ],
 "competency_question": {
  "id": "CQ-UC-Q30",
  "question": "Which nodes of the breach walk are linked on main, and what do they gate?",
  "query": {
   "fixture": "hop-chain",
   "where": [
    {
     "field": "join_state",
     "op": "==",
     "value": "EXISTS"
    }
   ],
   "collect": "node"
  },
  "expected": [
   "salesforce-agent",
   "twenty-mcp",
   "emerald-exchange",
   "onetrust-api",
   "onetrust-api",
   "ciso-assistant-api",
   "legal-peripherals-mcp",
   "legal-peripherals-mcp",
   "openbao-mcp",
   "vaultwarden-mcp",
   "github-agent",
   "dockerhub-api",
   "lgtm-mcp",
   "keycloak-agent",
   "okta-agent",
   "microsoft-agent",
   "servicenow-api",
   "mattermost-mcp",
   "listmonk-api",
   "postiz-agent",
   "caddy-mcp",
   "cloudflare-mcp",
   "technitium-dns-mcp",
   "tunnel-manager",
   "frigate-mcp",
   "medulla-tsdb",
   "medulla-owl-reasoner",
   "medulla-shacl",
   "medulla-shex",
   "medulla-prover",
   "medulla-document",
   "medulla-decision-policy",
   "medulla-decision-rank",
   "medulla-decision-outcomes"
  ]
 }
}
```
