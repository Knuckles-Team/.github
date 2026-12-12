"""The use-case catalogue validates against its own universe (ORG-CATALOGUE).

Re-derives the coverage matrix, the join references and the gap-row proposals
from the committed files only: catalogue/universe.json, the machine-readable
metadata blocks of catalogue/questions.md, catalogue/coverage.md and
catalogue/gap-rows.md. Standard library and pytest only.
"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = ROOT / "catalogue"
UNIVERSE = CATALOGUE / "universe.json"
QUESTIONS_MD = CATALOGUE / "questions.md"
COVERAGE_MD = CATALOGUE / "coverage.md"
GAP_ROWS_MD = CATALOGUE / "gap-rows.md"

JOIN_STATES = {"EXISTS", "INFERRABLE", "MISSING"}
CHECK_LAYERS = {"OWL", "SHACL", "ShEx", "Lean", "statistical decision"}
ROW_ID = re.compile(r"^[A-Z][A-Z0-9]*(-[A-Z0-9]+)*-R[0-9]{3}(\.[0-9]+)*$")

# The workspace manifest's connector set, pinned at catalogue time (2026-12-11).
# Drift fails closed: when the fleet's manifest changes, this pinned set must be
# refreshed together with catalogue/universe.json.
MANIFEST_CONNECTORS = (
    "adguard-home-agent",
    "agfields-mcp",
    "air-quality-mcp",
    "ansible-tower-mcp",
    "archimate-mcp",
    "archivebox-api",
    "aris-mcp",
    "arr-mcp",
    "atlassian-agent",
    "audio-transcriber",
    "audiobookshelf-mcp",
    "bellwether-mcp",
    "blender-connector",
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
    "trino-mcp",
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

# The one connector the manifest does not name, approved by the owner as a
# showcase addition. Exactly one such entry is allowed.
SHOWCASE_CONNECTORS = ("firefly-iii-mcp",)

# The medulla native capabilities that are first-class hops.
CAPABILITIES = (
    "medulla-audio-asr",
    "medulla-audio-tts",
    "medulla-decision-outcomes",
    "medulla-decision-policy",
    "medulla-decision-rank",
    "medulla-document",
    "medulla-federation",
    "medulla-finance",
    "medulla-finance-market",
    "medulla-finance-quant",
    "medulla-geo",
    "medulla-image",
    "medulla-mining",
    "medulla-owl-reasoner",
    "medulla-prover",
    "medulla-quantum",
    "medulla-repository-index",
    "medulla-repository-ingest",
    "medulla-sdlc",
    "medulla-shacl",
    "medulla-shex",
    "medulla-tsdb",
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
    assert len(showcase_set) == 1, "exactly one showcase-approved addition is allowed"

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

    # No source or kind outside the three known kinds.
    sources = {e["source"] for e in universe["entries"]}
    assert sources == {"workspace-manifest", "showcase", "medulla-native"}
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
    """Every question chains 5 to 40 hops with valid join states, the band counts
    hold, every action carries its approval step, and every check layer is known."""
    universe = _universe()
    names = {e["name"] for e in universe["entries"]}
    join_by_id = {j["id"]: j for j in universe["joins"]}
    metas = _question_metas()
    assert len(metas) >= 20, "the catalogue must carry at least twenty questions"

    over20 = over30 = 0
    for meta in metas:
        qid = meta["id"]
        hops = meta["hops"]
        assert 5 <= len(hops) <= 40, f"{qid}: {len(hops)} hops is outside 5-40"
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
    assert over30 >= 3, f"only {over30} questions exceed 30 hops (need >= 3)"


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
