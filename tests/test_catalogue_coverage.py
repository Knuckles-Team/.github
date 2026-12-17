"""Questions at every width, mined from the agents and their data
(ORG-CATALOGUE-R012, R012.1, R012.2).

The catalogue holds the four question classes — native, single-connector,
two-connector and multi-connector; every native capability family carries at
least two native questions answered from the engine's own records with no
connector; every connector has a single-connector question mined from its own
served agent prompt, every arbora out-of-the-box agent has a question, and the
two-connector questions cover every pair the join graph marks Connected.
Standard library and pytest only, offline from the committed files.
"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = ROOT / "catalogue"
UNIVERSE = CATALOGUE / "universe.json"
QUESTIONS_MD = CATALOGUE / "questions.md"

# The five native capability families of ORG-CATALOGUE-R012.1.
FAMILIES_5 = (
    "architecture-evolution",
    "run-traces-tool-calls",
    "prompt-optimisation-feedback",
    "evaluations",
    "decision-learning-loop",
)

CLASSES_4 = ("native", "single-connector", "two-connector", "multi-connector")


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


# spec: ORG-CATALOGUE-R012
def test_the_catalogue_holds_four_question_classes():
    """Every question carries one of the four classes; the class agrees with
    the number of connectors the chain carries (native: none, single: one,
    two: two, multi: three or more); a family is named exactly on the native
    questions."""
    metas = _question_metas()
    assert metas, "questions.md carries no question"
    classes = {meta["class"] for meta in metas}
    assert classes == set(CLASSES_4), f"the catalogue holds {sorted(classes)}"
    expected_connectors = {
        "native": 0,
        "single-connector": 1,
        "two-connector": 2,
    }
    for meta in metas:
        qid = meta["id"]
        connectors = meta["connectors"]
        if meta["class"] in expected_connectors:
            assert len(connectors) == expected_connectors[meta["class"]], (
                f"{qid}: class {meta['class']} but the chain carries "
                f"{len(connectors)} connectors"
            )
        else:
            assert len(connectors) >= 3, (
                f"{qid}: multi-connector with {len(connectors)} connectors"
            )
        if meta["class"] == "native":
            assert meta.get("family"), f"{qid}: native question without a family"
        else:
            assert not meta.get("family"), (
                f"{qid}: a family is named on a {meta['class']} question"
            )


# spec: ORG-CATALOGUE-R012.1
def test_native_families_have_two_questions():
    """Every native capability family has at least two native questions, and
    each is answered from the engine's own records: every hop is a medulla
    native capability naming the record classes it reads, no connector joins."""
    entries = {e["name"]: e for e in _universe()["entries"]}
    native = [
        meta
        for meta in _question_metas()
        if meta["class"] == "native" and meta.get("family") != "arbora-agents"
    ]
    assert native, "no native family question in the catalogue"
    for family in FAMILIES_5:
        questions = [meta for meta in native if meta.get("family") == family]
        assert len(questions) >= 2, (
            f"family {family} has {len(questions)} native questions (need >= 2)"
        )
        for meta in questions:
            qid = meta["id"]
            assert meta["hops"], f"{qid}: a native question chains no hop"
            for hop in meta["hops"]:
                node = hop["node"]
                assert node in entries, f"{qid}: hop node {node} is no entry"
                assert entries[node]["kind"] == "capability", (
                    f"{qid}: native question {node} chains a connector"
                )
                assert hop["class"].strip(), (
                    f"{qid}: hop {node} names no engine record class"
                )


# spec: ORG-CATALOGUE-R012.2
def test_every_connector_and_agent_has_a_question():
    """Every connector has at least one single-connector question mined from
    its own served agent prompt; every arbora out-of-the-box agent has at
    least one question; and the two-connector questions cover every pair the
    join graph marks Connected."""
    universe = _universe()
    entries = {e["name"]: e for e in universe["entries"]}
    metas = _question_metas()

    connectors = sorted(
        e["name"] for e in universe["entries"] if e["kind"] == "connector"
    )
    assert connectors, "the universe names no connector"
    singles = {}
    for meta in metas:
        if meta["class"] == "single-connector":
            assert len(meta["connectors"]) == 1
            connector = meta["connectors"][0]
            assert connector in entries, f"{meta['id']}: unknown connector"
            singles.setdefault(connector, []).append(meta)
    for connector in connectors:
        questions = singles.get(connector, [])
        assert questions, f"connector {connector} has no single-connector question"
        for meta in questions:
            assert any(
                ref.startswith(f"{connector}/prompts/") for ref in meta["agents"]
            ), (
                f"{meta['id']}: the single-connector question of {connector} is "
                f"not mined from its own served agent prompt"
            )

    arbora_agents = sorted(
        a["ref"] for a in universe["agents"] if a["kind"] == "arbora-builtin"
    )
    assert arbora_agents, "universe.json names no arbora out-of-the-box agent"
    used = {ref for meta in metas for ref in meta["agents"]}
    for ref in arbora_agents:
        assert ref in used, f"arbora out-of-the-box agent {ref} has no question"

    # Every pair the join graph marks Connected (an EXISTS join carrying two
    # connectors) has a two-connector question.
    pairs = set()
    for join in universe["joins"]:
        if join["state"] != "EXISTS":
            continue
        endpoints = sorted(
            {
                ep["entry"]
                for ep in join["endpoints"]
                if entries[ep["entry"]]["kind"] == "connector"
            }
        )
        for i, a in enumerate(endpoints):
            for b in endpoints[i + 1 :]:
                pairs.add((a, b))
    assert pairs, "the join graph marks no Connected pair"
    covered = {
        tuple(sorted(meta["connectors"]))
        for meta in metas
        if meta["class"] == "two-connector"
    }
    missing = pairs - covered
    assert not missing, (
        f"Connected pairs without a two-connector question: {sorted(missing)[:5]}"
    )
