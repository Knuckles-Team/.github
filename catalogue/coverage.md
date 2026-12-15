# Use-case catalogue — coverage

Every universe entry against the questions that exercise it. The committed test
(`tests/test_usecase_catalogue.py`) re-derives this matrix from `universe.json` and the
metadata blocks in `questions.md` and fails on any uncovered entry.

- Universe: **122** entries (98 connectors, 24 capabilities).
- Questions: **30**; every entry is used at least once: **100%** coverage, zero uncovered entries.
- Bands: 13 questions over 20 hops; 5 over 30 hops; flagship UC-Q9 at 39 hops (required 30-40).
- Domains: all 14 catalogue domains carry at least 3 questions (the `domains` tags of the question metadata): data-platforms (4), earth-and-safety (4), engineering (14), enterprise-architecture-privacy (6), finance (7), home-and-family (7), identity (5), land-and-cities (3), making-hardware (3), media (3), quantum (3), robotics (3), science-research (5), security (4).
- Joins on main: 93 EXISTS, 5 INFERRABLE, 22 MISSING (every MISSING join has a proposed row with its delivery state in [gap-rows.md](gap-rows.md) and the ledger).

## Matrix

Columns: the questions that use the entry. `●` marks a hop on that entry.

| Entry | Kind | Domain | UC-Q1 | UC-Q2 | UC-Q3 | UC-Q4 | UC-Q5 | UC-Q6 | UC-Q7 | UC-Q8 | UC-Q9 | UC-Q10 | UC-Q11 | UC-Q12 | UC-Q13 | UC-Q14 | UC-Q15 | UC-Q16 | UC-Q17 | UC-Q18 | UC-Q19 | UC-Q20 | UC-Q21 | UC-Q22 | UC-Q23 | UC-Q24 | UC-Q25 | UC-Q26 | UC-Q27 | UC-Q28 | UC-Q29 | UC-Q30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `medulla-audio-asr` | capability | audio |  |  |  |  | ● |  |  |  |  |  |  |  | ● |  |  | ● |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |
| `medulla-audio-tts` | capability | audio |  |  |  |  | ● |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `medulla-repository-index` | capability | code-knowledge |  | ● |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |  |
| `medulla-repository-ingest` | capability | code-knowledge |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |  |
| `medulla-decision-outcomes` | capability | decisions | ● |  | ● |  | ● | ● |  |  | ● |  |  |  |  |  | ● |  |  | ● | ● | ● | ● | ● | ● | ● | ● | ● |  | ● | ● | ● |
| `medulla-decision-policy` | capability | decisions |  |  |  | ● | ● |  |  |  | ● |  |  |  |  | ● |  |  |  | ● | ● | ● | ● | ● | ● | ● | ● | ● |  | ● | ● | ● |
| `medulla-decision-rank` | capability | decisions |  | ● | ● |  | ● | ● | ● | ● | ● | ● | ● | ● |  |  | ● | ● | ● | ● | ● | ● |  | ● | ● | ● | ● | ● | ● | ● | ● | ● |
| `medulla-document` | capability | documents |  | ● | ● |  | ● | ● |  | ● | ● |  |  | ● | ● |  | ● | ● |  | ● | ● | ● | ● | ● |  | ● |  | ● | ● | ● | ● | ● |
| `medulla-federation` | capability | federation |  | ● |  |  | ● | ● |  |  | ● | ● | ● | ● | ● |  |  |  |  | ● | ● | ● |  |  |  | ● | ● | ● | ● | ● | ● |  |
| `medulla-virtual-graph` | capability | federation |  |  |  | ● | ● |  |  |  | ● | ● | ● |  |  |  |  |  |  | ● | ● | ● |  |  |  |  | ● | ● |  |  | ● |  |
| `medulla-finance` | capability | finance |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  | ● | ● |  |  |  |  |  |  | ● |  |  |  |  |  |
| `medulla-geo` | capability | geospatial |  |  |  |  | ● |  | ● |  | ● |  | ● | ● |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |
| `medulla-image` | capability | images |  |  |  |  | ● |  | ● |  | ● |  |  |  | ● | ● |  | ● |  |  |  |  |  | ● | ● |  |  |  | ● |  |  |  |
| `medulla-finance-market` | capability | market-data |  |  | ● |  |  |  |  | ● |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  | ● |  |  |  |  |  |
| `medulla-mining` | capability | mining |  |  | ● |  | ● |  |  |  | ● |  |  | ● | ● |  |  |  |  | ● | ● | ● |  | ● | ● | ● | ● | ● |  | ● | ● |  |
| `medulla-prover` | capability | proof | ● | ● |  |  | ● | ● |  |  | ● |  |  |  |  |  |  |  |  |  |  | ● | ● | ● |  | ● | ● |  |  | ● | ● | ● |
| `medulla-finance-quant` | capability | quant |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  | ● |  |  |  |  |  |
| `medulla-quantum` | capability | quantum |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  | ● | ● |  |  |  |  |
| `medulla-owl-reasoner` | capability | reasoning | ● | ● | ● |  | ● | ● |  |  | ● |  | ● | ● | ● | ● | ● | ● |  | ● | ● | ● | ● |  | ● |  | ● | ● |  | ● | ● | ● |
| `medulla-sdlc` | capability | sdlc |  | ● |  | ● | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |  |
| `medulla-tsdb` | capability | time-series |  |  | ● |  | ● | ● |  |  | ● | ● | ● | ● | ● | ● |  |  | ● | ● | ● | ● |  | ● | ● | ● | ● | ● | ● |  | ● | ● |
| `medulla-shacl` | capability | validation | ● |  | ● | ● | ● | ● |  | ● | ● | ● | ● |  | ● | ● | ● |  | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● |
| `medulla-shex` | capability | validation |  |  |  |  | ● |  |  |  | ● |  |  |  |  |  | ● |  |  |  |  | ● |  |  |  | ● |  |  |  |  | ● | ● |
| `medulla-video` | capability | video |  |  |  |  | ● |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● | ● |  |  |  | ● |  |  |  |
| `langfuse-agent` | connector | agent-operations |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● | ● |  |  |  |  |  |  |  |  | ● |  |
| `agfields-mcp` | connector | agriculture |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `air-quality-mcp` | connector | air-quality |  |  |  |  | ● |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `clarity-api` | connector | analytics |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |
| `archivebox-api` | connector | archiving |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |
| `webarchiver` | connector | archiving |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |
| `audiobookshelf-mcp` | connector | audiobooks |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `ansible-tower-mcp` | connector | automation |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |
| `flight-sources-mcp` | connector | aviation |  |  |  |  | ● |  | ● |  | ● |  | ● | ● |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |
| `public-cameras-mcp` | connector | cameras |  |  |  |  | ● |  |  |  | ● |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |
| `dockerhub-api` | connector | code-delivery | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● | ● |  |  |  |  |  |  |  |  | ● |
| `github-agent` | connector | code-delivery | ● | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● | ● |  |  |  |  |  |  |  | ● | ● |
| `gitlab-api` | connector | code-delivery |  | ● |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |
| `lgtm-mcp` | connector | code-delivery | ● | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  | ● |
| `repository-manager` | connector | code-delivery |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |
| `listmonk-api` | connector | communication |  |  |  |  |  |  | ● |  | ● |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  | ● |
| `mattermost-mcp` | connector | communication | ● | ● |  |  | ● |  |  |  |  |  | ● |  |  |  |  |  |  |  | ● | ● | ● |  | ● |  |  |  |  |  | ● | ● |
| `postiz-agent` | connector | communication |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  | ● |
| `ciso-assistant-api` | connector | compliance | ● |  |  | ● |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |
| `salesforce-agent` | connector | crm |  | ● | ● | ● |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |  | ● |  |  |  |  | ● |  |  | ● |  | ● |
| `twenty-mcp` | connector | crm |  | ● | ● |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  | ● |
| `documentdb-mcp` | connector | data-platform |  | ● |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |
| `kafka-mcp` | connector | data-platform |  | ● |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  | ● |  |
| `lakekeeper-mcp` | connector | data-platform |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |
| `objectstore-mcp` | connector | data-platform |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |
| `spark-mcp` | connector | data-platform |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |
| `sql-mcp` | connector | data-platform |  | ● |  | ● |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  | ● |  |
| `data-science-mcp` | connector | data-science |  |  | ● |  |  | ● |  |  |  | ● |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  | ● |  |
| `container-manager-mcp` | connector | deployment | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  | ● |  |
| `portainer-agent` | connector | deployment | ● |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  | ● |  |
| `paperless-ngx-mcp` | connector | documents |  |  | ● |  |  |  |  |  | ● |  |  |  |  |  | ● |  |  | ● |  |  |  |  |  | ● |  |  | ● | ● |  |  |
| `stirlingpdf-agent` | connector | documents |  |  | ● |  |  |  |  |  | ● |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |  |  |  | ● |  |  |
| `earth-observation-mcp` | connector | earth-observation |  |  |  |  | ● |  |  |  | ● |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `archimate-mcp` | connector | enterprise-architecture |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `aris-mcp` | connector | enterprise-architecture |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |
| `leanix-agent` | connector | enterprise-architecture |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |
| `erpnext-agent` | connector | erp |  |  | ● |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● | ● |  |  |  |  |  | ● |  |  | ● |  |  |
| `trino-mcp` | connector | federation |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |
| `nextcloud-agent` | connector | files |  |  | ● |  |  |  | ● |  | ● |  |  |  | ● |  | ● |  | ● |  |  |  | ● |  |  |  |  |  |  | ● |  |  |
| `wger-agent` | connector | fitness |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `gramps-mcp` | connector | genealogy |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |
| `geo-news-mcp` | connector | geopolitics |  |  |  |  | ● |  |  |  | ● |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |
| `fan-manager` | connector | hardware |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `home-assistant-agent` | connector | home |  |  |  |  | ● |  | ● |  |  |  |  |  |  | ● |  |  | ● |  |  |  |  | ● | ● | ● |  |  |  |  |  |  |
| `frigate-mcp` | connector | home-security |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  | ● | ● | ● |  |  |  |  |  | ● |
| `keycloak-agent` | connector | identity | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |
| `okta-agent` | connector | identity | ● |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |
| `static-infra-content` | connector | infrastructure-reference |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `global-law-connector` | connector | legal |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `legal-peripherals-mcp` | connector | legal |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |
| `blender-connector` | connector | making |  |  |  |  |  |  |  | ● | ● |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  | ● |  |  |
| `craft-suite-api` | connector | making |  |  |  |  |  |  |  | ● | ● |  |  |  |  |  |  |  |  |  |  |  |  | ● |  | ● |  |  |  | ● |  |  |
| `maritime-ais-mcp` | connector | maritime |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |
| `bellwether-mcp` | connector | market-data |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  | ● |  |  |  |  |  |
| `emerald-exchange` | connector | markets |  |  | ● |  |  |  |  | ● | ● |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  | ● |  |  | ● |  | ● |
| `arr-mcp` | connector | media |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `jellyfin-mcp` | connector | media |  |  |  |  |  |  | ● |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |
| `media-downloader` | connector | media-acquisition |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |
| `qbittorrent-agent` | connector | media-acquisition |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `egeria-mcp` | connector | metadata |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |
| `transit-mobility-mcp` | connector | mobility |  |  |  |  | ● |  | ● |  | ● |  | ● |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |  |  |  |  |
| `caddy-mcp` | connector | network | ● |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |
| `cloudflare-mcp` | connector | network | ● |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |
| `technitium-dns-mcp` | connector | network | ● |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |
| `adguard-home-agent` | connector | network-security |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `freshrss-agent` | connector | news |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `mealie-mcp` | connector | nutrition |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `grafana-mcp` | connector | observability |  |  |  |  |  |  |  |  |  | ● |  |  |  | ● |  |  |  |  | ● | ● |  |  | ● |  |  |  |  |  | ● |  |
| `uptime-kuma-agent` | connector | observability | ● | ● |  |  |  |  |  |  |  | ● |  |  |  | ● |  |  |  |  | ● | ● |  |  | ● |  |  |  |  |  | ● |  |
| `firefly-iii-mcp` | connector | personal-finance |  |  | ● |  |  |  |  |  | ● |  |  |  |  |  |  |  | ● | ● |  |  |  |  |  |  | ● |  |  |  |  |  |
| `immich-api` | connector | photos |  |  |  |  |  |  | ● |  |  |  |  |  | ● |  |  | ● |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |
| `onetrust-api` | connector | privacy | ● |  |  | ● |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |
| `camunda-mcp` | connector | process |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |
| `microsoft-agent` | connector | productivity |  |  | ● | ● |  |  | ● |  |  |  |  |  |  |  | ● |  | ● |  |  |  | ● |  |  |  |  |  |  |  |  | ● |
| `atlassian-agent` | connector | project-management |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● | ● |  |  |  |  |  |  |  |  |  |  |
| `plane-agent` | connector | project-management |  | ● | ● | ● | ● | ● |  |  | ● |  |  |  |  |  |  |  |  |  | ● | ● |  |  |  |  |  |  |  |  | ● |  |
| `lean-mcp` | connector | proof |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |
| `world-reference-mcp` | connector | reference-data |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  | ● |  | ● |  |  |  |  |  |  |
| `tunnel-manager` | connector | remote-access |  |  |  |  |  |  |  |  |  | ● |  |  |  | ● |  |  |  |  |  |  | ● |  | ● |  |  |  |  |  | ● | ● |
| `pulselink-mcp` | connector | research |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `scholarx` | connector | research |  |  |  |  |  | ● |  |  |  |  |  | ● |  |  |  | ● |  |  |  |  |  | ● |  | ● |  |  |  |  |  |  |
| `jena-mcp` | connector | retrieval |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `vector-mcp` | connector | retrieval |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `rom-manager` | connector | retro-gaming |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `lucerna-mcp` | connector | search |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `searxng-mcp` | connector | search |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `openbao-mcp` | connector | secrets | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |
| `vaultwarden-mcp` | connector | secrets | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |
| `seismic-events-mcp` | connector | seismic |  |  |  |  | ● |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `servicenow-api` | connector | service-management | ● | ● |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● | ● | ● |  |  |  |  |  |  |  | ● | ● |
| `launches-mcp` | connector | space |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `orbital-catalog-mcp` | connector | space |  |  |  |  | ● |  |  |  | ● |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `owncast-agent` | connector | streaming |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `systems-manager` | connector | systems |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |
| `hdhomerun-mcp` | connector | television |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |
| `audio-transcriber` | connector | transcription |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |
| `weather-observations-mcp` | connector | weather |  |  |  |  | ● |  | ● |  | ● |  | ● |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |  |  |  |  |
| `wildfire-firms-mcp` | connector | wildfire |  |  |  |  | ● |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

## Per-entry question list

- `medulla-audio-asr` (capability, audio): UC-Q13, UC-Q16, UC-Q27, UC-Q5
- `medulla-audio-tts` (capability, audio): UC-Q13, UC-Q5
- `medulla-repository-index` (capability, code-knowledge): UC-Q2, UC-Q20, UC-Q29, UC-Q6
- `medulla-repository-ingest` (capability, code-knowledge): UC-Q2, UC-Q20, UC-Q29
- `medulla-decision-outcomes` (capability, decisions): UC-Q1, UC-Q15, UC-Q18, UC-Q19, UC-Q20, UC-Q21, UC-Q22, UC-Q23, UC-Q24, UC-Q25, UC-Q26, UC-Q28, UC-Q29, UC-Q3, UC-Q30, UC-Q5, UC-Q6, UC-Q9
- `medulla-decision-policy` (capability, decisions): UC-Q14, UC-Q18, UC-Q19, UC-Q20, UC-Q21, UC-Q22, UC-Q23, UC-Q24, UC-Q25, UC-Q26, UC-Q28, UC-Q29, UC-Q30, UC-Q4, UC-Q5, UC-Q9
- `medulla-decision-rank` (capability, decisions): UC-Q10, UC-Q11, UC-Q12, UC-Q15, UC-Q16, UC-Q17, UC-Q18, UC-Q19, UC-Q2, UC-Q20, UC-Q22, UC-Q23, UC-Q24, UC-Q25, UC-Q26, UC-Q27, UC-Q28, UC-Q29, UC-Q3, UC-Q30, UC-Q5, UC-Q6, UC-Q7, UC-Q8, UC-Q9
- `medulla-document` (capability, documents): UC-Q12, UC-Q13, UC-Q15, UC-Q16, UC-Q18, UC-Q19, UC-Q2, UC-Q20, UC-Q21, UC-Q22, UC-Q24, UC-Q26, UC-Q27, UC-Q28, UC-Q29, UC-Q3, UC-Q30, UC-Q5, UC-Q6, UC-Q8, UC-Q9
- `medulla-federation` (capability, federation): UC-Q10, UC-Q11, UC-Q12, UC-Q13, UC-Q18, UC-Q19, UC-Q2, UC-Q20, UC-Q24, UC-Q25, UC-Q26, UC-Q27, UC-Q28, UC-Q29, UC-Q5, UC-Q6, UC-Q9
- `medulla-virtual-graph` (capability, federation): UC-Q10, UC-Q11, UC-Q18, UC-Q19, UC-Q20, UC-Q25, UC-Q26, UC-Q29, UC-Q4, UC-Q5, UC-Q9
- `medulla-finance` (capability, finance): UC-Q17, UC-Q18, UC-Q25, UC-Q3
- `medulla-geo` (capability, geospatial): UC-Q11, UC-Q12, UC-Q26, UC-Q5, UC-Q7, UC-Q9
- `medulla-image` (capability, images): UC-Q13, UC-Q14, UC-Q16, UC-Q22, UC-Q23, UC-Q27, UC-Q5, UC-Q7, UC-Q9
- `medulla-finance-market` (capability, market-data): UC-Q18, UC-Q25, UC-Q3, UC-Q8
- `medulla-mining` (capability, mining): UC-Q12, UC-Q13, UC-Q18, UC-Q19, UC-Q20, UC-Q22, UC-Q23, UC-Q24, UC-Q25, UC-Q26, UC-Q28, UC-Q29, UC-Q3, UC-Q5, UC-Q9
- `medulla-prover` (capability, proof): UC-Q1, UC-Q2, UC-Q20, UC-Q21, UC-Q22, UC-Q24, UC-Q25, UC-Q28, UC-Q29, UC-Q30, UC-Q5, UC-Q6, UC-Q9
- `medulla-finance-quant` (capability, quant): UC-Q18, UC-Q25
- `medulla-quantum` (capability, quantum): UC-Q18, UC-Q25, UC-Q26, UC-Q9
- `medulla-owl-reasoner` (capability, reasoning): UC-Q1, UC-Q11, UC-Q12, UC-Q13, UC-Q14, UC-Q15, UC-Q16, UC-Q18, UC-Q19, UC-Q2, UC-Q20, UC-Q21, UC-Q23, UC-Q25, UC-Q26, UC-Q28, UC-Q29, UC-Q3, UC-Q30, UC-Q5, UC-Q6, UC-Q9
- `medulla-sdlc` (capability, sdlc): UC-Q2, UC-Q20, UC-Q29, UC-Q4, UC-Q5
- `medulla-tsdb` (capability, time-series): UC-Q10, UC-Q11, UC-Q12, UC-Q13, UC-Q14, UC-Q17, UC-Q18, UC-Q19, UC-Q20, UC-Q22, UC-Q23, UC-Q24, UC-Q25, UC-Q26, UC-Q27, UC-Q29, UC-Q3, UC-Q30, UC-Q5, UC-Q6, UC-Q9
- `medulla-shacl` (capability, validation): UC-Q1, UC-Q10, UC-Q11, UC-Q13, UC-Q14, UC-Q15, UC-Q17, UC-Q18, UC-Q19, UC-Q20, UC-Q21, UC-Q22, UC-Q23, UC-Q24, UC-Q25, UC-Q26, UC-Q27, UC-Q28, UC-Q29, UC-Q3, UC-Q30, UC-Q4, UC-Q5, UC-Q6, UC-Q8, UC-Q9
- `medulla-shex` (capability, validation): UC-Q15, UC-Q20, UC-Q24, UC-Q29, UC-Q30, UC-Q5, UC-Q9
- `medulla-video` (capability, video): UC-Q13, UC-Q22, UC-Q23, UC-Q27, UC-Q5
- `langfuse-agent` (connector, agent-operations): UC-Q19, UC-Q2, UC-Q20, UC-Q29
- `agfields-mcp` (connector, agriculture): UC-Q9
- `air-quality-mcp` (connector, air-quality): UC-Q5, UC-Q9
- `clarity-api` (connector, analytics): UC-Q18, UC-Q3
- `archivebox-api` (connector, archiving): UC-Q16, UC-Q27, UC-Q6
- `webarchiver` (connector, archiving): UC-Q16, UC-Q27, UC-Q6
- `audiobookshelf-mcp` (connector, audiobooks): UC-Q13
- `ansible-tower-mcp` (connector, automation): UC-Q10, UC-Q29
- `flight-sources-mcp` (connector, aviation): UC-Q11, UC-Q12, UC-Q26, UC-Q5, UC-Q7, UC-Q9
- `public-cameras-mcp` (connector, cameras): UC-Q11, UC-Q26, UC-Q5, UC-Q9
- `dockerhub-api` (connector, code-delivery): UC-Q1, UC-Q20, UC-Q21, UC-Q30
- `github-agent` (connector, code-delivery): UC-Q1, UC-Q2, UC-Q20, UC-Q21, UC-Q29, UC-Q30
- `gitlab-api` (connector, code-delivery): UC-Q2, UC-Q20, UC-Q6
- `lgtm-mcp` (connector, code-delivery): UC-Q1, UC-Q2, UC-Q20, UC-Q30
- `repository-manager` (connector, code-delivery): UC-Q20, UC-Q6
- `listmonk-api` (connector, communication): UC-Q17, UC-Q30, UC-Q7, UC-Q9
- `mattermost-mcp` (connector, communication): UC-Q1, UC-Q11, UC-Q19, UC-Q2, UC-Q20, UC-Q21, UC-Q23, UC-Q29, UC-Q30, UC-Q5
- `postiz-agent` (connector, communication): UC-Q17, UC-Q30, UC-Q9
- `ciso-assistant-api` (connector, compliance): UC-Q1, UC-Q15, UC-Q21, UC-Q30, UC-Q4
- `salesforce-agent` (connector, crm): UC-Q18, UC-Q2, UC-Q20, UC-Q25, UC-Q28, UC-Q3, UC-Q30, UC-Q4, UC-Q9
- `twenty-mcp` (connector, crm): UC-Q18, UC-Q2, UC-Q3, UC-Q30, UC-Q9
- `documentdb-mcp` (connector, data-platform): UC-Q10, UC-Q2, UC-Q29
- `kafka-mcp` (connector, data-platform): UC-Q10, UC-Q19, UC-Q2, UC-Q29
- `lakekeeper-mcp` (connector, data-platform): UC-Q10, UC-Q29
- `objectstore-mcp` (connector, data-platform): UC-Q10, UC-Q29
- `spark-mcp` (connector, data-platform): UC-Q10, UC-Q29
- `sql-mcp` (connector, data-platform): UC-Q10, UC-Q19, UC-Q2, UC-Q29, UC-Q4
- `data-science-mcp` (connector, data-science): UC-Q10, UC-Q19, UC-Q29, UC-Q3, UC-Q6
- `container-manager-mcp` (connector, deployment): UC-Q1, UC-Q21, UC-Q29
- `portainer-agent` (connector, deployment): UC-Q1, UC-Q10, UC-Q21, UC-Q29
- `paperless-ngx-mcp` (connector, documents): UC-Q15, UC-Q18, UC-Q24, UC-Q27, UC-Q28, UC-Q3, UC-Q9
- `stirlingpdf-agent` (connector, documents): UC-Q15, UC-Q24, UC-Q28, UC-Q3, UC-Q9
- `earth-observation-mcp` (connector, earth-observation): UC-Q12, UC-Q5, UC-Q9
- `archimate-mcp` (connector, enterprise-architecture): UC-Q4
- `aris-mcp` (connector, enterprise-architecture): UC-Q20, UC-Q4
- `leanix-agent` (connector, enterprise-architecture): UC-Q20, UC-Q4
- `erpnext-agent` (connector, erp): UC-Q18, UC-Q19, UC-Q25, UC-Q28, UC-Q3, UC-Q9
- `trino-mcp` (connector, federation): UC-Q10, UC-Q29
- `nextcloud-agent` (connector, files): UC-Q13, UC-Q15, UC-Q17, UC-Q21, UC-Q28, UC-Q3, UC-Q7, UC-Q9
- `wger-agent` (connector, fitness): UC-Q17, UC-Q7
- `gramps-mcp` (connector, genealogy): UC-Q16, UC-Q27, UC-Q7
- `geo-news-mcp` (connector, geopolitics): UC-Q11, UC-Q26, UC-Q5, UC-Q9
- `fan-manager` (connector, hardware): UC-Q14
- `home-assistant-agent` (connector, home): UC-Q14, UC-Q17, UC-Q22, UC-Q23, UC-Q24, UC-Q5, UC-Q7
- `frigate-mcp` (connector, home-security): UC-Q14, UC-Q22, UC-Q23, UC-Q24, UC-Q30
- `keycloak-agent` (connector, identity): UC-Q1, UC-Q21, UC-Q30
- `okta-agent` (connector, identity): UC-Q1, UC-Q21, UC-Q30, UC-Q4
- `static-infra-content` (connector, infrastructure-reference): UC-Q11
- `global-law-connector` (connector, legal): UC-Q15
- `legal-peripherals-mcp` (connector, legal): UC-Q15, UC-Q21, UC-Q30
- `blender-connector` (connector, making): UC-Q22, UC-Q28, UC-Q8, UC-Q9
- `craft-suite-api` (connector, making): UC-Q22, UC-Q24, UC-Q28, UC-Q8, UC-Q9
- `maritime-ais-mcp` (connector, maritime): UC-Q11, UC-Q26
- `bellwether-mcp` (connector, market-data): UC-Q18, UC-Q25
- `emerald-exchange` (connector, markets): UC-Q18, UC-Q25, UC-Q28, UC-Q3, UC-Q30, UC-Q8, UC-Q9
- `arr-mcp` (connector, media): UC-Q13
- `jellyfin-mcp` (connector, media): UC-Q13, UC-Q27, UC-Q7
- `media-downloader` (connector, media-acquisition): UC-Q13, UC-Q27
- `qbittorrent-agent` (connector, media-acquisition): UC-Q13
- `egeria-mcp` (connector, metadata): UC-Q20, UC-Q4
- `transit-mobility-mcp` (connector, mobility): UC-Q11, UC-Q17, UC-Q26, UC-Q5, UC-Q7, UC-Q9
- `caddy-mcp` (connector, network): UC-Q1, UC-Q14, UC-Q30
- `cloudflare-mcp` (connector, network): UC-Q1, UC-Q14, UC-Q30
- `technitium-dns-mcp` (connector, network): UC-Q1, UC-Q14, UC-Q30
- `adguard-home-agent` (connector, network-security): UC-Q14
- `freshrss-agent` (connector, news): UC-Q16, UC-Q6
- `mealie-mcp` (connector, nutrition): UC-Q17, UC-Q7
- `grafana-mcp` (connector, observability): UC-Q10, UC-Q14, UC-Q19, UC-Q20, UC-Q23, UC-Q29
- `uptime-kuma-agent` (connector, observability): UC-Q1, UC-Q10, UC-Q14, UC-Q19, UC-Q2, UC-Q20, UC-Q23, UC-Q29
- `firefly-iii-mcp` (connector, personal-finance): UC-Q17, UC-Q18, UC-Q25, UC-Q3, UC-Q9
- `immich-api` (connector, photos): UC-Q13, UC-Q16, UC-Q27, UC-Q7
- `onetrust-api` (connector, privacy): UC-Q1, UC-Q15, UC-Q21, UC-Q30, UC-Q4
- `camunda-mcp` (connector, process): UC-Q19, UC-Q4
- `microsoft-agent` (connector, productivity): UC-Q15, UC-Q17, UC-Q21, UC-Q3, UC-Q30, UC-Q4, UC-Q7
- `atlassian-agent` (connector, project-management): UC-Q19, UC-Q2, UC-Q20
- `plane-agent` (connector, project-management): UC-Q19, UC-Q2, UC-Q20, UC-Q29, UC-Q3, UC-Q4, UC-Q5, UC-Q6, UC-Q9
- `lean-mcp` (connector, proof): UC-Q20, UC-Q6
- `world-reference-mcp` (connector, reference-data): UC-Q16, UC-Q22, UC-Q24, UC-Q6
- `tunnel-manager` (connector, remote-access): UC-Q10, UC-Q14, UC-Q21, UC-Q23, UC-Q29, UC-Q30
- `pulselink-mcp` (connector, research): UC-Q16
- `scholarx` (connector, research): UC-Q12, UC-Q16, UC-Q22, UC-Q24, UC-Q6
- `jena-mcp` (connector, retrieval): UC-Q6
- `vector-mcp` (connector, retrieval): UC-Q6
- `rom-manager` (connector, retro-gaming): UC-Q13
- `lucerna-mcp` (connector, search): UC-Q16
- `searxng-mcp` (connector, search): UC-Q16, UC-Q6
- `openbao-mcp` (connector, secrets): UC-Q1, UC-Q21, UC-Q30
- `vaultwarden-mcp` (connector, secrets): UC-Q1, UC-Q21, UC-Q30
- `seismic-events-mcp` (connector, seismic): UC-Q5, UC-Q9
- `servicenow-api` (connector, service-management): UC-Q1, UC-Q19, UC-Q2, UC-Q20, UC-Q21, UC-Q29, UC-Q30, UC-Q4
- `launches-mcp` (connector, space): UC-Q12
- `orbital-catalog-mcp` (connector, space): UC-Q12, UC-Q5, UC-Q9
- `owncast-agent` (connector, streaming): UC-Q13
- `systems-manager` (connector, systems): UC-Q14, UC-Q23, UC-Q5
- `hdhomerun-mcp` (connector, television): UC-Q13, UC-Q27
- `audio-transcriber` (connector, transcription): UC-Q13, UC-Q27
- `weather-observations-mcp` (connector, weather): UC-Q11, UC-Q17, UC-Q26, UC-Q5, UC-Q7, UC-Q9
- `wildfire-firms-mcp` (connector, wildfire): UC-Q5, UC-Q9
