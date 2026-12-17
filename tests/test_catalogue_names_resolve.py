"""Catalogue names resolve to real components (ORG-CATALOGUE-R009, R010).

Every agent a question names is a served prompt — a connector's
``prompts/<name>`` blueprint or one of arbora's out-of-the-box agents — or one
of the proposed prompt rows in gap-rows.md, shown as planned; every hop node
is a universe entry, a manifest connector or a real medulla crate, and the
fabricated names of the earlier catalogue (blender-connector, firefly-iii-mcp
and the engine names that are not crates) are gone. Planned work reads as not
connected yet: the banned phrases appear nowhere in the committed catalogue
data, every question lists what works today before what is not connected yet,
and a join waiting on an unreleased engine release names the release line and
the medulla row it files on. Standard library and pytest only, offline from
the committed files.
"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = ROOT / "catalogue"
UNIVERSE = CATALOGUE / "universe.json"
QUESTIONS_MD = CATALOGUE / "questions.md"
GAP_ROWS_MD = CATALOGUE / "gap-rows.md"

# The phrases ORG-CATALOGUE-R010 bans from the catalogue data.
BANNED_PHRASES = ("still to build", "waits on the engine property declaration")

# The fabricated names the catalogue v2 surgery removed or renamed: a service
# posing as a connector, and engine names that are not crates.
OFFENDERS = (
    "blender-connector",
    "firefly-iii-mcp",
    "medulla-owl-reasoner",
    "medulla-decision-outcomes",
    "medulla-quantum",
    "medulla-audio-asr",
    "medulla-audio-tts",
    "medulla-repository-ingest",
    "medulla-repository-index",
)

CATALOGUE_FILES = (
    "questions.md",
    "universe.json",
    "coverage.md",
    "gap-rows.md",
    "gap-ledger.md",
    "overlap.md",
)


def _universe():
    return json.loads(UNIVERSE.read_text(encoding="utf-8"))


def _question_metas():
    text = QUESTIONS_MD.read_text(encoding="utf-8")
    metas = []
    for block in re.findall(r"```json\n(.*?)```", text, flags=re.DOTALL):
        meta = json.loads(block)
        if isinstance(meta, dict) and str(meta.get("id", "")).startswith("UC-Q"):
            metas.append(meta)
    return metas


def _proposed_prompts():
    """The first column of the proposed prompt rows table of gap-rows.md."""
    text = GAP_ROWS_MD.read_text(encoding="utf-8")
    assert "## Proposed prompt rows" in text, (
        "gap-rows.md carries no proposed prompt rows section"
    )
    section = text.split("## Proposed prompt rows")[1].split("\n## ")[0]
    refs = set()
    for line in section.splitlines():
        match = re.match(
            r"^\| `([a-z0-9.-]+/prompts/[a-z0-9._-]+)` "
            r"\| `([A-Z][A-Z0-9-]*-R\d{3})` \|",
            line,
        )
        if match:
            refs.add(match.group(1))
    return refs


def _agent_graph_lines(text):
    """(question id, agent ref, marked planned) for every rendered agent line."""
    found = []
    qid = None
    in_graph = False
    for line in text.splitlines():
        header = re.match(r"^## (UC-Q\d+) — ", line)
        if header:
            qid = header.group(1)
            in_graph = False
            continue
        if line.startswith("### Agent graph"):
            in_graph = True
            continue
        if line.startswith("#"):
            in_graph = False
            continue
        if in_graph:
            match = re.match(
                r"^\d+\. `([a-z0-9.-]+/prompts/[a-z0-9._-]+)`"
                r"( \(planned\))?( — .*)?$",
                line,
            )
            if match:
                found.append((qid, match.group(1), bool(match.group(2))))
            elif re.match(r"^\d+\. ", line):
                found.append((qid, None, False))
    return found


# spec: ORG-CATALOGUE-R009.1
def test_every_agent_is_a_served_prompt_or_proposed_row():
    """Every agent in a question's metadata and in its rendered agent graph is
    a served prompt (the served-prompt inventory of universe.json) or a
    proposed prompt row (gap-rows.md); a served prompt is never shown as
    planned and a proposed prompt never loses its planned mark."""
    universe = _universe()
    served = {a["ref"] for a in universe["agents"]}
    assert served, "universe.json carries no served-prompt inventory"
    for entry in universe["agents"]:
        assert re.match(r"^[a-z0-9.-]+/prompts/[a-z0-9._-]+$", entry["ref"]), (
            f"inventory ref {entry['ref']} is not written <owner>/prompts/<name>"
        )
    proposed = _proposed_prompts()
    assert proposed, "gap-rows.md names no proposed prompt row"
    assert not proposed & served, "a proposed prompt is already served"

    for meta in _question_metas():
        qid = meta["id"]
        assert meta["agents"], f"{qid}: no agent graph"
        for ref in meta["agents"]:
            assert ref in served or ref in proposed, (
                f"{qid}: agent {ref} is neither a served prompt nor a proposed "
                f"row (AGENT_UNRESOLVED)"
            )

    text = QUESTIONS_MD.read_text(encoding="utf-8")
    lines = _agent_graph_lines(text)
    assert lines, "questions.md renders no agent graph lines"
    for qid, ref, planned in lines:
        assert ref is not None, f"{qid}: an agent graph line is not a prompt ref"
        assert ref in served or ref in proposed, (
            f"{qid}: agent graph names {ref} (AGENT_UNRESOLVED)"
        )
        if planned:
            assert ref in proposed, f"{qid}: served prompt {ref} is marked planned"
        else:
            assert ref in served, (
                f"{qid}: {ref} is not marked planned but is not a served prompt"
            )


# spec: ORG-CATALOGUE-R009.2
def test_every_hop_node_resolves():
    """Every hop node is a universe entry — a manifest connector or a medulla
    native capability whose grounding names its real crate; the fabricated
    names of the earlier catalogue appear nowhere."""
    universe = _universe()
    entries = {e["name"]: e for e in universe["entries"]}
    offenders = set(OFFENDERS)
    still_present = offenders & set(entries)
    assert not still_present, (
        f"offenders still in the universe: {sorted(still_present)}"
    )
    for meta in _question_metas():
        qid = meta["id"]
        for hop in meta["hops"]:
            node = hop["node"]
            assert node not in offenders, (
                f"{qid}: offender {node} is still a hop node (HOP_NODE_UNRESOLVED)"
            )
            assert node in entries, (
                f"{qid}: hop node {node} resolves to nothing (HOP_NODE_UNRESOLVED)"
            )
            entry = entries[node]
            if entry["kind"] == "capability":
                assert re.search(
                    r"crates/" + re.escape(node) + r"(?![a-z0-9-])",
                    entry["grounding"],
                ), f"{node}: capability grounding does not name its real crate"


# spec: ORG-CATALOGUE-R010
def test_planned_work_reads_not_connected_yet():
    """The banned phrases appear nowhere in the committed catalogue data; every
    question lists what works today first and what is not connected yet second;
    a join waiting on an unreleased engine release names the release line and
    the medulla row it files on."""
    for name in CATALOGUE_FILES:
        text = (CATALOGUE / name).read_text(encoding="utf-8").lower()
        for phrase in BANNED_PHRASES:
            assert phrase not in text, f"catalogue/{name} still carries {phrase!r}"

    text = QUESTIONS_MD.read_text(encoding="utf-8")
    sections = re.split(r"^## (UC-Q\d+) — ", text, flags=re.MULTILINE)
    for i in range(1, len(sections), 2):
        qid, body = sections[i], sections[i + 1]
        works = body.find("### What works today")
        not_yet = body.find("### What is not connected yet")
        assert works >= 0, f"{qid}: no 'What works today' section"
        assert not_yet >= 0, f"{qid}: no 'What is not connected yet' section"
        assert works < not_yet, (
            f"{qid}: what works today must be listed before what is not connected yet"
        )

    for meta in _question_metas():
        qid = meta["id"]
        assert meta["works_today"], f"{qid}: nothing listed as working today"
        assert meta["not_connected_yet"], f"{qid}: no not-connected-yet list"
        pending = [
            hop
            for hop in meta["hops"]
            if "not declared in medulla core yet" in hop["join_evidence"]
        ]
        if pending:
            joined = " ".join(meta["not_connected_yet"])
            assert "medulla release line" in joined, (
                f"{qid}: a pending engine property does not name the release "
                f"line it ships in"
            )
            assert re.search(r"\bM-\d+\b", joined), (
                f"{qid}: a pending engine property does not name its medulla row"
            )
