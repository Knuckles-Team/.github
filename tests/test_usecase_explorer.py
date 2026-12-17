"""The explorer explains itself to an outsider (ORG-CATALOGUE-R013).

The page opens with what a use case is, what a hop is and what the states
mean, in plain words, and a short glossary; every question carries its plain
summary — who asks it, what they get back, what works today and what is not
connected yet — and no identifier appears without its label. The builder
also refuses the shapes it must never render: a hop cycle, a hop count that
disagrees with its chain, an unknown join state and a node that resolves to
nothing. Standard library and pytest only.
"""

import importlib.util
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = ROOT / "catalogue"
PAGE = ROOT / "site" / "use-cases" / "index.html"

ROW_ID = re.compile(r"^[A-Z][A-Z0-9]*(-[A-Z0-9]+)*-R[0-9]{3}(\.[0-9]+)*$")


def _builder():
    spec = importlib.util.spec_from_file_location(
        "build_usecase_explorer", ROOT / "scripts" / "build_usecase_explorer.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _records():
    builder = _builder()
    return builder.parse(
        (CATALOGUE / "questions.md").read_text(encoding="utf-8"),
        universe=builder.load_universe(CATALOGUE / "universe.json"),
        gap_rows=builder.load_gap_rows(CATALOGUE / "gap-rows.md"),
    )


# spec: ORG-CATALOGUE-R013
def test_intro_glossary_and_plain_summaries_render():
    page = PAGE.read_text(encoding="utf-8")
    # The page opens by explaining itself: a use case, a hop and the states.
    assert 'id="about"' in page
    assert "A <b>use case</b> is one question" in page
    assert "A <b>hop</b> is one step" in page
    for state, meaning in (
        ("Connected", "exists on the platform's main branch today"),
        ("Inferred", "the platform's own rules derive it"),
        ("Not connected yet", "Nothing links them yet"),
    ):
        assert f"<b>{state}</b>" in page, f"the state {state} is not explained"
        assert meaning in page
    # A short glossary: every term carries its plain definition.
    glossary = re.search(r'<dl class="glossary".*?</dl>', page, re.DOTALL)
    assert glossary, "the page holds no glossary"
    terms = re.findall(r"<dt>(.*?)</dt>\s*<dd>(.*?)</dd>", glossary.group(0), re.DOTALL)
    assert len(terms) >= 8, f"the glossary is too short: {len(terms)} terms"
    for term, definition in terms:
        assert term.strip(), "a glossary term is empty"
        assert len(definition.strip()) > 20, f"{term} has no plain definition"
    # Every question carries its plain summary, and the page draws the labels.
    records = _records()
    assert records
    for record in records:
        summary = record["summary"]
        assert summary["asks"], record["id"]
        assert summary["gets"]["do"], record["id"]
        assert (
            summary["works_today"] + summary["inferred"] + summary["not_connected"]
            == (record["hops"])
        ), record["id"]
        assert summary["not_connected"] == sum(
            1 for hop in record["chain"] if hop["status"] == "MISSING"
        ), record["id"]
        for label in (
            "Who asks:",
            "What they get back:",
            "Works today:",
            "Not connected yet:",
        ):
            assert label in page, f"the page draws no {label!r} summary"
    # No unexplained identifiers: every hop's node carries its kind and its
    # record class carries its label; bare join ids appear nowhere.
    for record in records:
        for hop in record["chain"]:
            assert hop["node_kind"] in {"connector", "engine capability", "planned"}
            assert hop["class_label"] == "record class"
            assert hop["cls"], record["id"]
        for entry in record["missing"]:
            assert ROW_ID.match(entry["row"]), record["id"]
            assert entry["owner"], record["id"]
    blob = json.dumps(records)
    assert not re.search(r"\bJ\d{3}\b", blob), "a bare join id appears in the data"
    # R010's page side: the banned phrasing appears in neither surface.
    for banned in ("still to build", "waits on the engine property declaration"):
        assert banned not in page.lower(), f"the page holds {banned!r}"
        assert banned not in blob.lower(), f"the data holds {banned!r}"


def _meta(hops, **overrides):
    meta = {
        "id": "UC-Q1",
        "title": "Refusal test",
        "role": "tester",
        "question": "A question that must never render.",
        "hops": hops,
        "hop_count": len(hops),
        "actions": [{"action": "decide", "approval": "the tester approves"}],
    }
    meta.update(overrides)
    return json.dumps(meta)


def _md(meta: str) -> str:
    return (
        "## UC-Q1 — Refusal test\n\n"
        "**Role:** tester · **Domains:** security · **Hops:** 2\n\n"
        "> A question that must never render.\n\n"
        "```json\n" + meta + "\n```\n"
    )


def _hop(node: str = "fixture-one", state: str = "EXISTS", **extra):
    return {
        "node": node,
        "class": "Thing",
        "via": "contributes",
        "join_state": state,
        **extra,
    }


# spec: ORG-CATALOGUE-R013
def test_the_builder_refuses_a_dependency_cycle():
    builder = _builder()
    meta = _meta([_hop(after=[2]), _hop(node="fixture-two", after=[1])], hop_count=2)
    try:
        builder.parse(
            _md(meta), universe={"fixture-one": "connector", "fixture-two": "connector"}
        )
    except builder.ExplorerError as error:
        assert "HOP_CYCLE" in str(error)
    else:
        raise AssertionError("a dependency cycle was rendered")


# spec: ORG-CATALOGUE-R013
def test_the_builder_refuses_an_unknown_dependency():
    builder = _builder()
    meta = _meta([_hop(after=[7]), _hop(node="fixture-two")], hop_count=2)
    try:
        builder.parse(
            _md(meta),
            universe={"fixture-one": "connector", "fixture-two": "connector"},
        )
    except builder.ExplorerError as error:
        assert "HOP_DEPENDENCY_UNKNOWN" in str(error)
    else:
        raise AssertionError("an unknown dependency was rendered")


# spec: ORG-CATALOGUE-R013
def test_the_builder_refuses_a_hop_count_that_disagrees():
    builder = _builder()
    meta = _meta([_hop(), _hop(node="fixture-two")], hop_count=3)
    try:
        builder.parse(
            _md(meta), universe={"fixture-one": "connector", "fixture-two": "connector"}
        )
    except builder.ExplorerError as error:
        assert "hops" in str(error)
    else:
        raise AssertionError("a mismatched hop count was rendered")


# spec: ORG-CATALOGUE-R013
def test_the_builder_refuses_an_unknown_join_state():
    builder = _builder()
    meta = _meta([_hop(state="MAYBE"), _hop(node="fixture-two")], hop_count=2)
    try:
        builder.parse(
            _md(meta), universe={"fixture-one": "connector", "fixture-two": "connector"}
        )
    except builder.ExplorerError as error:
        assert "unknown join state" in str(error)
    else:
        raise AssertionError("an unknown join state was rendered")


# spec: ORG-CATALOGUE-R013
def test_the_builder_refuses_a_node_that_resolves_to_nothing():
    builder = _builder()
    meta = _meta(
        [_hop(node="made-up-connector"), _hop(node="fixture-two")], hop_count=2
    )
    try:
        builder.parse(
            _md(meta),
            universe={"fixture-one": "connector", "fixture-two": "connector"},
        )
    except builder.ExplorerError as error:
        assert "made-up-connector" in str(error)
    else:
        raise AssertionError("an unresolved node was rendered")
