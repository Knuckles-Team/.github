"""The use-case catalogue validates against its own universe (ORG-CATALOGUE).

Re-derives the coverage matrix, the join references and the gap-row proposals
from the committed files only: catalogue/universe.json, the machine-readable
metadata blocks of catalogue/questions.md, catalogue/coverage.md,
catalogue/gap-rows.md and catalogue/overlap.md. It also runs every question's
competency question against the fixture graph built from its own hop chain, and
re-checks the domain coverage, the medulla-native hop usage and the
consolidation of the gap rows. Standard library and pytest only.
"""

import json
import re
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = ROOT / "catalogue"
UNIVERSE = CATALOGUE / "universe.json"
QUESTIONS_MD = CATALOGUE / "questions.md"
COVERAGE_MD = CATALOGUE / "coverage.md"
GAP_ROWS_MD = CATALOGUE / "gap-rows.md"
OVERLAP_MD = CATALOGUE / "overlap.md"

JOIN_STATES = {"EXISTS", "INFERRABLE", "MISSING"}
CHECK_LAYERS = {"OWL", "SHACL", "ShEx", "Lean", "statistical decision"}
ROW_ID = re.compile(r"^[A-Z][A-Z0-9]*(-[A-Z0-9]+)*-R[0-9]{3}(\.[0-9]+)*$")

# The fourteen catalogue domains every question is tagged with.
DOMAINS_14 = frozenset(
    {
        "security",
        "engineering",
        "finance",
        "enterprise-architecture-privacy",
        "earth-and-safety",
        "science-research",
        "home-and-family",
        "making-hardware",
        "land-and-cities",
        "media",
        "identity",
        "data-platforms",
        "robotics",
        "quantum",
    }
)

# Class names generic enough that sharing one is a vocabulary collision, not a
# shared source: the overlap review pairs connectors on shared domains or
# shared non-collision classes only.
COLLISION_CLASSES = frozenset(
    {
        "Account",
        "App",
        "Application",
        "Assessment",
        "Camera",
        "Channel",
        "Credential",
        "Dataset",
        "Decision",
        "Document",
        "Event",
        "File",
        "Goal",
        "Group",
        "Incident",
        "Job",
        "Library",
        "MediaItem",
        "Message",
        "Model",
        "Observation",
        "Organization",
        "Person",
        "Phase",
        "Place",
        "Policy",
        "Prompt",
        "Resource",
        "Role",
        "Skill",
        "State",
        "System",
        "Tag",
        "Task",
        "Tool",
        "Transaction",
        "User",
        "WorkItem",
    }
)

# The consolidated connector owners a CONN- row may name: extension targets
# (existing or queued connectors) and the three consolidated new connectors.
CONSOLIDATED_OWNER_TOKENS = (
    "breakwater-connector",
    "stratigraph-connector",
    "fieldguide-connector",
    "transit-mobility-mcp",
    "tracewright-connector",
    "firmwright-connector",
    "land-records-connector",
    "community-data-connector",
    "infra-sites-connector",
)

# The workspace manifest's connector set, re-pinned at catalogue v2 build time
# (2026-12-16). Drift fails closed: when the fleet's manifest changes, this
# pinned set must be refreshed together with catalogue/universe.json.
MANIFEST_CONNECTORS = (
    "adguard-home-agent",
    "agfields-mcp",
    "air-quality-connector",
    "ansible-tower-mcp",
    "archimate-mcp",
    "archivebox-api",
    "aris-mcp",
    "arr-mcp",
    "atlassian-agent",
    "audio-transcriber",
    "audiobookshelf-mcp",
    "bellwether-mcp",
    "caddy-mcp",
    "camunda-mcp",
    "ciso-assistant-api",
    "clarity-api",
    "cloudflare-mcp",
    "container-manager-mcp",
    "craft-suite-api",
    "data-science-mcp",
    "dockerhub-api",
    "documentdb-mcp",
    "earth-observation-mcp",
    "egeria-mcp",
    "emerald-exchange",
    "erpnext-agent",
    "fan-manager",
    "flight-sources-mcp",
    "freshrss-agent",
    "frigate-mcp",
    "geo-news-mcp",
    "github-agent",
    "gitlab-api",
    "global-law-connector",
    "grafana-mcp",
    "gramps-mcp",
    "hdhomerun-mcp",
    "home-assistant-agent",
    "immich-api",
    "jellyfin-mcp",
    "jena-mcp",
    "kafka-mcp",
    "keycloak-agent",
    "lakekeeper-mcp",
    "langfuse-agent",
    "launches-mcp",
    "lean-mcp",
    "leanix-agent",
    "legal-peripherals-mcp",
    "lgtm-mcp",
    "listmonk-api",
    "lucerna-mcp",
    "maritime-ais-mcp",
    "mattermost-mcp",
    "mealie-mcp",
    "media-downloader",
    "microsoft-agent",
    "nextcloud-agent",
    "objectstore-mcp",
    "okta-agent",
    "onetrust-api",
    "openbao-mcp",
    "orbital-catalog-mcp",
    "owncast-agent",
    "paperless-ngx-mcp",
    "plane-agent",
    "portainer-agent",
    "postiz-agent",
    "public-cameras-mcp",
    "pulselink-mcp",
    "qbittorrent-agent",
    "repository-manager",
    "rom-manager",
    "salesforce-agent",
    "scholarx",
    "searxng-mcp",
    "seismic-events-mcp",
    "servicenow-api",
    "spark-mcp",
    "sql-mcp",
    "static-infra-content",
    "stirlingpdf-agent",
    "systems-manager",
    "technitium-dns-mcp",
    "transit-mobility-mcp",
    "trino-connector",
    "tunnel-manager",
    "twenty-mcp",
    "uptime-kuma-agent",
    "vaultwarden-mcp",
    "vector-mcp",
    "weather-observations-mcp",
    "webarchiver",
    "wger-agent",
    "wildfire-firms-mcp",
    "world-reference-mcp",
)

# A connector the manifest does not name, approved by the owner as a showcase
# addition. At most one such entry is allowed; the catalogue currently names
# none (firefly-iii-mcp was re-classified: it is a service, not a connector).
SHOWCASE_CONNECTORS = ()

# The medulla native capabilities that are first-class hops: the real crates of
# the medulla engine (repos/medulla/crates), no invented names.
CAPABILITIES = (
    "medulla-asr-whisper",
    "medulla-decision-eval",
    "medulla-decision-outcome-types",
    "medulla-decision-policy",
    "medulla-decision-rank",
    "medulla-decision-records",
    "medulla-document",
    "medulla-federation",
    "medulla-finance",
    "medulla-finance-market",
    "medulla-finance-quant",
    "medulla-geo",
    "medulla-h-decide-learning",
    "medulla-h-ingest",
    "medulla-h-ingest-repository",
    "medulla-image",
    "medulla-mining",
    "medulla-prover",
    "medulla-quantum-core",
    "medulla-reasoner",
    "medulla-repo-index",
    "medulla-sdlc",
    "medulla-shacl",
    "medulla-shex",
    "medulla-tsdb",
    "medulla-tts-piper",
    "medulla-video",
    "medulla-virtual-graph",
)


def _universe():
    return json.loads(UNIVERSE.read_text(encoding="utf-8"))


def _question_metas():
    """The machine-readable metadata blocks of catalogue/questions.md."""
    text = QUESTIONS_MD.read_text(encoding="utf-8")
    metas = []
    for block in re.findall(r"```json\n(.*?)```", text, flags=re.DOTALL):
        meta = json.loads(block)
        if isinstance(meta, dict) and str(meta.get("id", "")).startswith("UC-Q"):
            metas.append(meta)
    return metas


def _gap_mapping():
    """The gap-name to proposed-row table of catalogue/gap-rows.md."""
    text = GAP_ROWS_MD.read_text(encoding="utf-8")
    mapping = {}
    for line in text.splitlines():
        match = re.match(
            r"\| `([a-z0-9-]+)` \| `([A-Z][A-Z0-9-]*-R\d{3})` \| (.*) \|$", line
        )
        if match:
            mapping[match.group(1)] = (match.group(2), match.group(3))
    return mapping


def _gap_refs():
    """gap name -> question ids that expose it (from the questions' hops and
    missing lists, which must agree)."""
    from_hop, from_missing = {}, {}
    for meta in _question_metas():
        for hop in meta["hops"]:
            ref = hop["join_ref"]
            if ref.startswith("gap:"):
                from_hop.setdefault(ref[len("gap:") :], set()).add(meta["id"])
        for name in meta["missing"]:
            from_missing.setdefault(name, set()).add(meta["id"])
    return from_hop, from_missing


# spec: ORG-CATALOGUE-R001.1
def test_universe_covers_the_whole_fleet():
    """Every manifest connector, the showcase addition and every capability is
    one grounded entry; the universe has no unclassified entries."""
    universe = _universe()
    entries = {e["name"]: e for e in universe["entries"]}

    manifest_set = set(MANIFEST_CONNECTORS)
    showcase_set = set(SHOWCASE_CONNECTORS)
    capability_set = set(CAPABILITIES)

    assert manifest_set, "the pinned manifest set must not be empty"
    assert capability_set, "the capability list must not be empty"
    assert len(showcase_set) <= 1, "at most one showcase-approved addition is allowed"

    # Every pinned manifest connector has exactly one workspace-manifest entry.
    manifest_entries = {
        e["name"] for e in universe["entries"] if e["source"] == "workspace-manifest"
    }
    assert manifest_entries == manifest_set
    for name in manifest_set:
        assert entries[name]["kind"] == "connector"
        assert entries[name]["classes"], f"{name} has no declared classes"
        assert entries[name]["grounding"], f"{name} has no grounding"

    # The showcase addition is the only entry the manifest does not name.
    showcase_entries = {
        e["name"] for e in universe["entries"] if e["source"] == "showcase"
    }
    assert showcase_entries == showcase_set
    for name in showcase_set:
        entry = entries[name]
        assert entry["kind"] == "connector"
        assert entry["classes"], f"{name} has no declared classes"
        assert entry["grounding"], f"{name} has no grounding"

    # Every capability is one first-class entry with grounding.
    for name in capability_set:
        entry = entries[name]
        assert entry["kind"] == "capability"
        assert entry["grounding"], f"{name} has no grounding"

    # No source or kind outside the three known kinds. The showcase source is
    # optional: the catalogue currently carries no showcase addition.
    sources = {e["source"] for e in universe["entries"]}
    assert sources <= {"workspace-manifest", "showcase", "medulla-native"}
    kinds = {e["kind"] for e in universe["entries"]}
    assert kinds == {"connector", "capability"}


# spec: ORG-CATALOGUE-R002
def test_joins_are_marked_and_grounded():
    """Every join carries a valid state with grounding evidence, unique ids, and
    endpoints that exist in the universe; every gap reference in the questions is
    a MISSING join of the join graph."""
    universe = _universe()
    names = {e["name"] for e in universe["entries"]}
    joins = universe["joins"]
    assert joins, "the join graph must not be empty"

    seen = set()
    for join in joins:
        jid = join["id"]
        assert jid not in seen, f"duplicate join id {jid}"
        seen.add(jid)
        assert join["state"] in JOIN_STATES, f"{jid}: unknown state {join['state']!r}"
        assert isinstance(join["evidence"], str) and join["evidence"].strip(), (
            f"{jid}: empty grounding evidence"
        )
        if join["state"] in ("EXISTS", "INFERRABLE"):
            assert join["endpoints"], f"{jid}: {join['state']} join has no endpoints"
        for endpoint in join["endpoints"]:
            assert endpoint["entry"] in names, (
                f"{jid}: unknown endpoint {endpoint['entry']}"
            )
            assert endpoint["class"], f"{jid}: endpoint without class"
        if join["state"] == "MISSING":
            assert join["kind"], (
                f"{jid}: MISSING join must say what kind of row proposes it"
            )

    # Every gap reference in the questions is a MISSING join of the join graph.
    proposed = {
        j["proposed"] for j in joins if j["state"] == "MISSING" and "proposed" in j
    }
    from_hop, _ = _gap_refs()
    assert from_hop, "the questions expose no MISSING joins"
    for name in from_hop:
        assert name in proposed, f"gap {name} is not a MISSING join of the join graph"


# spec: ORG-CATALOGUE-R003
def test_questions_chain_within_the_band_and_end_in_actions():
    """Every question chains 1 to 40 hops (ORG-CATALOGUE-R003: native and
    single-connector questions are short) with valid join states, the band
    counts hold, every action carries its approval step, and every check layer
    is known."""
    universe = _universe()
    names = {e["name"] for e in universe["entries"]}
    join_by_id = {j["id"]: j for j in universe["joins"]}
    metas = _question_metas()
    assert len(metas) >= 20, "the catalogue must carry at least twenty questions"

    over20 = over30 = 0
    for meta in metas:
        qid = meta["id"]
        hops = meta["hops"]
        assert 1 <= len(hops) <= 40, f"{qid}: {len(hops)} hops is outside 1-40"
        if len(hops) > 20:
            over20 += 1
        if len(hops) > 30:
            over30 += 1

        assert meta["question"].strip(), f"{qid}: no plain-English question"
        assert meta["role"].strip(), f"{qid}: no role"
        assert meta["checks"], f"{qid}: no check layer"
        for check in meta["checks"]:
            assert check["layer"] in CHECK_LAYERS, (
                f"{qid}: unknown check layer {check['layer']!r}"
            )
            assert check["what"].strip(), f"{qid}: empty check"

        # The question ends in a decision or an action: every action carries its
        # approval step.
        assert meta["actions"], f"{qid}: the chain ends in no action"
        for action in meta["actions"]:
            assert action["action"].strip(), f"{qid}: empty action"
            assert action["approval"].strip(), f"{qid}: action without approval step"
        assert meta["agents"], f"{qid}: no agent graph"

        for hop in hops:
            node = hop["node"]
            assert node in names, f"{qid}: hop node {node} is not a universe entry"
            assert hop["class"].strip(), f"{qid}: hop {node} has no class"
            assert hop["via"].strip(), f"{qid}: hop {node} has no grounding text"
            state = hop["join_state"]
            assert state in JOIN_STATES, f"{qid}: hop {node} has unknown join state"
            ref = hop["join_ref"]
            if re.fullmatch(r"J\d+", ref):
                join = join_by_id.get(ref)
                assert join is not None, f"{qid}: hop {node} cites unknown join {ref}"
                assert join["state"] == state, (
                    f"{qid}: hop {node} marks {ref} as {state} but the join graph says {join['state']}"
                )
            elif ref.startswith("gap:"):
                assert state == "MISSING", (
                    f"{qid}: gap reference {ref} must be marked MISSING"
                )
            else:
                # Free-text grounding: an engine-side fact (crate path, spec row)
                # rather than a join id or a gap name.
                assert ref.strip(), f"{qid}: hop {node} has an empty join reference"

    assert over20 >= 10, f"only {over20} questions exceed 20 hops (need >= 10)"
    assert over30 >= 5, f"only {over30} questions exceed 30 hops (need >= 5)"


# spec: ORG-CATALOGUE-R003
def test_showcase_land_development_at_full_depth():
    """The land-development showcase question (UC-Q9) sits between 30 and 40
    hops, is marked as a showcase question, and names every missing public-data
    family as a proposed connector."""
    metas = {m["id"]: m for m in _question_metas()}
    q9 = metas["UC-Q9"]
    assert 30 <= len(q9["hops"]) <= 40, f"UC-Q9 sits at {len(q9['hops'])} hops"
    assert q9["showcase"], "UC-Q9 must be marked as the showcase question"
    # The proposed public-data connectors are the question's missing families.
    assert len(q9["missing"]) >= 18, "UC-Q9 must list every missing public-data family"
    mapping = _gap_mapping()
    for name in q9["missing"]:
        assert name in mapping, f"UC-Q9 missing family {name} has no proposed row"


# spec: ORG-CATALOGUE-R004
def test_every_universe_entry_is_exercised():
    """Zero uncovered entries; the coverage matrix of catalogue/coverage.md is
    re-derived from the committed files."""
    universe = _universe()
    names = {e["name"] for e in universe["entries"]}
    metas = _question_metas()
    used = {hop["node"] for meta in metas for hop in meta["hops"]}
    assert used <= names, f"unknown nodes: {sorted(used - names)}"

    uncovered = sorted(names - used)
    assert not uncovered, f"uncovered universe entries: {uncovered}"

    # The committed coverage.md lists every entry; re-derive its rows.
    text = COVERAGE_MD.read_text(encoding="utf-8")
    rows = re.findall(r"^\| `([a-z0-9.-]+)` \|", text, flags=re.MULTILINE)
    assert set(rows) == names, "coverage.md rows do not match the universe"
    assert "zero uncovered" in text.lower()

    # The band summary agrees with the question metadata.
    over20 = sum(1 for m in metas if len(m["hops"]) > 20)
    over30 = sum(1 for m in metas if len(m["hops"]) > 30)
    q9_hops = len(next(m for m in metas if m["id"] == "UC-Q9")["hops"])
    assert (
        f"Bands: {over20} questions over 20 hops; {over30} over 30 hops; flagship UC-Q9 at {q9_hops} hops"
        in text
    )


# spec: ORG-CATALOGUE-R005
def test_missing_joins_have_proposed_rows():
    """Every MISSING reference in the questions resolves to a proposed, unfiled
    row; no row is orphaned; the ranking is by unblocked questions."""
    from_hop, from_missing = _gap_refs()
    # Every gap the questions reference as a hop is in some missing list; the
    # missing lists may additionally name proposed sources that are not hops
    # (the land-development families and the making toolchains).
    assert set(from_hop) <= set(from_missing), (
        "a gap reference is not in any question's missing list"
    )

    gap_text = GAP_ROWS_MD.read_text(encoding="utf-8")
    # The rows must be proposals, never filed claims.
    assert "proposed and unfiled" in gap_text
    assert "NOT" in gap_text and "filed" in gap_text

    mapping = _gap_mapping()
    assert mapping, "gap-rows.md proposes no rows"
    for row_id in {row for row, _ in mapping.values()}:
        assert ROW_ID.match(row_id), f"row id {row_id} does not match the row pattern"

    # Every gap resolves through the mapping table to a proposed row, and the
    # mapped question ids agree with the questions' missing lists.
    for name, qids in from_missing.items():
        assert name in mapping, f"gap {name} has no proposed row in gap-rows.md"
        row_id, listed = mapping[name]
        listed_qids = {q.strip() for q in listed.split(",") if q.strip()} - {"—"}
        assert listed_qids == qids, (
            f"row {row_id} for gap {name} lists {sorted(listed_qids)}, the questions reference it in {sorted(qids)}"
        )

    # No orphan rows: every mapped row traces back to at least one question.
    assert set(mapping) <= set(from_missing), (
        "gap-rows.md maps gaps no question references"
    )

    # The ranked table: one row per proposed row, ranked by questions unblocked.
    ranked = [
        line
        for line in gap_text.splitlines()
        if re.match(r"\| \d+ \| `[A-Z][A-Z0-9-]*-R\d{3}` \|", line)
    ]
    assert len(ranked) == len(mapping), (
        f"the ranked table has {len(ranked)} rows for {len(mapping)} proposed rows"
    )
    counts = []
    for line in ranked:
        match = re.search(r"\| (\d+) \(", line)
        assert match, f"ranked row has no unblocked count: {line[:80]}"
        counts.append(int(match.group(1)))
    assert counts == sorted(counts, reverse=True), (
        "the gap table is not ranked by questions unblocked"
    )
    row_to_name = {row: name for name, (row, _) in mapping.items()}
    for line, count in zip(ranked, counts):
        row_id = re.search(r"`([A-Z][A-Z0-9-]*-R\d{3})`", line).group(1)
        name = row_to_name.get(row_id)
        assert name is not None, f"ranked row {row_id} is not in the mapping table"
        assert len(from_missing[name]) == count, (
            f"{row_id} claims {count} unblocked questions, the questions expose {len(from_missing[name])}"
        )


# spec: ORG-CATALOGUE-R003
def test_questions_tag_the_fourteen_domains():
    """Every question carries its domain tags; every one of the fourteen
    catalogue domains carries at least three questions."""
    metas = _question_metas()
    per_domain = {d: 0 for d in DOMAINS_14}
    for meta in metas:
        domains = meta.get("domains")
        assert isinstance(domains, list) and domains, f"{meta['id']}: no domain tags"
        for domain in domains:
            assert domain in DOMAINS_14, f"{meta['id']}: unknown domain {domain!r}"
            per_domain[domain] += 1
    thin = {d: n for d, n in per_domain.items() if n < 3}
    assert not thin, f"domains under three questions: {thin}"


# spec: ORG-CATALOGUE-R003
def test_medulla_native_hops_are_used():
    """Medulla native hops are used in at least half of the questions: every
    question chains at least one, and the over-30 band is no exception."""
    metas = _question_metas()
    capabilities = set(CAPABILITIES)

    def has_medulla(meta):
        return any(hop["node"] in capabilities for hop in meta["hops"])

    with_medulla = sum(1 for meta in metas if has_medulla(meta))
    assert with_medulla * 2 >= len(metas), (
        f"only {with_medulla} of {len(metas)} questions carry medulla native hops "
        "(need at least half)"
    )
    for meta in metas:
        assert has_medulla(meta), f"{meta['id']}: no medulla native hop on the chain"
    over30 = [meta for meta in metas if len(meta["hops"]) > 30]
    assert over30, "no question exceeds 30 hops"
    over30_medulla = sum(1 for meta in over30 if has_medulla(meta))
    assert over30_medulla * 2 >= len(over30), (
        f"only {over30_medulla} of {len(over30)} over-30 questions carry medulla hops"
    )


def _cq_walk(meta: dict, cq: dict) -> list:
    """The executable competency question: the fixture graph is the question's
    own hop chain; the walk follows the contiguous path subsequence (or the
    full chain), applies the where filters, and collects the field."""
    hops = meta["hops"]
    query = cq["query"]
    path = query.get("path")
    if path:
        idxs = []
        for node in path:
            hits = [i for i, hop in enumerate(hops) if hop["node"] == node]
            assert hits, f"{meta['id']}: CQ path node {node} is not a hop of the chain"
            idxs.append(hits[0])
        assert idxs == list(range(idxs[0], idxs[-1] + 1)), (
            f"{meta['id']}: the CQ path is not a contiguous subsequence of the chain"
        )
        selected = hops[idxs[0] : idxs[-1] + 1]
    else:
        selected = list(hops)
    for pred in query["where"]:
        assert set(pred) == {"field", "op", "value"}, f"{meta['id']}: bad predicate"
        field, op, value = pred["field"], pred["op"], pred["value"]
        assert op in ("==", "!="), f"{meta['id']}: unknown operator {op!r}"
        if op == "==":
            selected = [h for h in selected if h.get(field) == value]
        else:
            selected = [h for h in selected if h.get(field) != value]
    return [h[query["collect"]] for h in selected]


# spec: ORG-CATALOGUE-R003
def test_competency_questions_are_executable():
    """Every question carries a competency-question form, and running it
    against the fixture graph built from its own hop chain answers exactly the
    expected results — the form a spec row binds to."""
    metas = _question_metas()
    for meta in metas:
        qid = meta["id"]
        cq = meta.get("competency_question")
        assert isinstance(cq, dict), f"{qid}: no competency question"
        assert cq["id"] == f"CQ-{qid}", f"{qid}: competency question id mismatch"
        assert cq["question"].strip(), f"{qid}: the competency question is empty"
        query = cq["query"]
        assert query["fixture"] == "hop-chain", (
            f"{qid}: the fixture must be the question's own hop chain"
        )
        assert query["collect"] in ("node", "class", "join_ref", "join_state"), (
            f"{qid}: unknown collect field {query['collect']!r}"
        )
        result = _cq_walk(meta, cq)
        assert result, f"{qid}: the competency question answers nothing"
        assert result == cq["expected"], (
            f"{qid}: the competency question walks to {result}, the metadata expects "
            f"{cq['expected']}"
        )


# spec: ORG-CATALOGUE-R005
def test_overlap_review_covers_every_connector_pair():
    """Every pair of existing connectors whose sources or classes overlap is
    reviewed in catalogue/overlap.md with a merge recommendation; the merge
    decisions carry hard-cutover steps and the designated boundaries are
    recorded."""
    universe = _universe()
    connectors = sorted(
        (e for e in universe["entries"] if e["kind"] == "connector"),
        key=lambda e: e["name"],
    )
    expected = set()
    for a, b in combinations(connectors, 2):
        shared = (set(a["classes"]) & set(b["classes"])) - COLLISION_CLASSES
        if a["domain"] == b["domain"] or shared:
            expected.add((a["name"], b["name"]))
    assert expected, "the universe derives no overlapping connector pairs"

    text = OVERLAP_MD.read_text(encoding="utf-8")
    listed = set()
    for line in text.splitlines():
        match = re.match(r"^\| `([a-z0-9.-]+)` × `([a-z0-9.-]+)` \|", line)
        if match:
            listed.add((match.group(1), match.group(2)))
    assert listed == expected, (
        f"overlap.md reviews {len(listed)} pairs, the universe derives "
        f"{len(expected)}; missing {sorted(expected - listed)[:5]}, "
        f"extra {sorted(listed - expected)[:5]}"
    )

    # The merge decision and its hard-cutover steps.
    assert "MERGE — hard cutover into astrolabe-connector" in text, (
        "overlap.md records no merge decision"
    )
    steps = [line for line in text.splitlines() if re.match(r"^\d+\. ", line)]
    assert len(steps) >= 5, (
        f"the hard-cutover procedure has {len(steps)} steps (need >= 5)"
    )

    # The designated boundaries are recorded, so neither connector grows the
    # other's source.
    for name in (
        "seismic-events-mcp",
        "stratigraph-connector",
        "weather-observations-mcp",
        "breakwater-connector",
    ):
        assert name in text, f"overlap.md does not record the {name} boundary"


# spec: ORG-CATALOGUE-R005
def test_gap_rows_re_express_every_gap_first():
    """The consolidation rule: every data-family gap is re-expressed as an
    extension of an existing or queued connector, or grouped into one of the
    consolidated new connectors; shared contracts stay with scion-sdk and the
    served venue with arbora (ecosystem-boundaries)."""
    gap_text = GAP_ROWS_MD.read_text(encoding="utf-8")
    assert "## Consolidation" in gap_text, (
        "gap-rows.md does not re-express the gaps as connector extensions"
    )
    ranked = [
        line
        for line in gap_text.splitlines()
        if re.match(r"\| \d+ \| `[A-Z][A-Z0-9-]*-R\d{3}` \|", line)
    ]
    assert ranked, "gap-rows.md ranks no rows"
    for line in ranked:
        match = re.match(
            r"^\| \d+ \| `([A-Z][A-Z0-9-]*-R\d{3})` \| (.+?) \| \d+ \(", line
        )
        assert match, f"ranked row has no owner column: {line[:80]}"
        row_id, owner = match.group(1), match.group(2)
        if row_id.startswith("SCION-"):
            assert "scion-sdk" in owner, (
                f"shared contract {row_id} is not owned by scion-sdk: {owner}"
            )
        elif row_id.startswith("ARBORA-"):
            assert "arbora" in owner, (
                f"served operation {row_id} is not owned by arbora: {owner}"
            )
        elif row_id.startswith("CONN-"):
            assert any(token in owner for token in CONSOLIDATED_OWNER_TOKENS), (
                f"connector row {row_id} names no consolidated owner: {owner}"
            )
        else:
            raise AssertionError(f"unknown row prefix in {row_id}")


# spec: ORG-CATALOGUE-R006
def test_the_explorer_renders_every_question():
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "build_usecase_explorer", ROOT / "scripts" / "build_usecase_explorer.py"
    )
    builder = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(builder)
    markdown = QUESTIONS_MD.read_text(encoding="utf-8")
    records = builder.parse(markdown)
    declared = re.findall(r"^## (UC-Q\d+) — ", markdown, re.MULTILINE)
    assert [record["id"] for record in records] == declared
    for record in records:
        assert len(record["chain"]) == record["hops"], record["id"]
        assert {hop["status"] for hop in record["chain"]} <= JOIN_STATES, record["id"]
        assert record["question"] and record["actions"], record["id"]


LEDGER_MD = CATALOGUE / "gap-ledger.md"
LEDGER_STATES = {"closed", "partly", "open"}


# spec: ORG-CATALOGUE-R007
def test_ledger_resolves_every_missing_reference():
    """Every MISSING step and every name in a missing list resolves to exactly
    one ledger entry; each entry names a filed row, the medulla-pending marker
    or a closed state; every proposed row shows where it was filed."""
    ledger = LEDGER_MD.read_text(encoding="utf-8")
    entries = {}
    for line in ledger.splitlines():
        match = re.match(
            r"^\| `([a-z0-9-]+)` \| `([A-Z][A-Z0-9-]*-R\d{3})` \| (.+?) \| (\S+) \| (.+?) \| (\w+) \|$",
            line,
        )
        if match:
            gap, row, steps, owner, filed, state = match.groups()
            assert gap not in entries, f"ledger lists {gap} twice"
            entries[gap] = (row, steps, owner, filed, state)

    _from_hop, from_missing = _gap_refs()
    mapping = _gap_mapping()
    assert set(entries) == set(mapping) == set(from_missing), (
        "the ledger, gap-rows.md and the questions disagree on the gap names"
    )

    step_gaps = {}
    for meta in _question_metas():
        for number, hop in enumerate(meta["hops"], 1):
            if hop["join_state"] == "MISSING":
                step_gaps.setdefault(f"{meta['id']}#{number}", []).append(
                    hop["join_ref"][len("gap:") :]
                )
    for step, gaps in step_gaps.items():
        assert len(gaps) == 1 and gaps[0] in entries, f"{step} has no ledger entry"
        assert step in re.findall(r"UC-Q\d+#\d+", entries[gaps[0]][1]), (
            f"ledger entry {gaps[0]} does not list {step}"
        )
    listed = [s for e in entries.values() for s in re.findall(r"UC-Q\d+#\d+", e[1])]
    assert sorted(listed) == sorted(step_gaps), (
        "the ledger lists a step twice or a stale step"
    )

    for gap, (row, _steps, _owner, filed, state) in entries.items():
        assert mapping[gap][0] == row, (
            f"{gap}: ledger and gap-rows.md name different rows"
        )
        assert state in LEDGER_STATES, f"{gap}: unknown state {state}"
        if state == "closed":
            assert filed.startswith("none: closed"), f"{gap}: closed without evidence"
        else:
            assert re.search(r"`[A-Z][A-Z0-9-]*-R\d{3}(\.\d+)*`", filed), (
                f"{gap}: no filed row"
            )
        if gap.endswith(("-link", "-links", "-reference")):
            assert "medulla: pending Claude" in filed, f"{gap}: no medulla marker"

    gap_text = GAP_ROWS_MD.read_text(encoding="utf-8")
    section = gap_text.split("## Where each row was filed")[-1]
    for gap, (row, *_rest) in entries.items():
        assert re.search(rf"\| `{re.escape(row)}` \| {re.escape(gap)} \|", section), (
            f"gap-rows.md does not show where {row} was filed"
        )
