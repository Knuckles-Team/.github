"""The publication gate refuses an explorer that is not honest (ORG-CATALOGUE-R015).

The gate renders the explorer and checks: every name resolves (ORG-CATALOGUE-
R009), no banned phrasing appears (ORG-CATALOGUE-R010), every link resolves,
and the viewport checks (ORG-CATALOGUE-R014) pass. Publication refuses on any
failure: the run ends with PUBLISH_GATE_FAILED and a non-zero exit, so the
Pages workflow never uploads the artifact.

The refusal proofs run through the Python API with the browser and the link
checker stubbed, so they are deterministic on any host; the clean-surface
proof drives the CLI end to end and skips when no headless browser is
available. Standard library and pytest only.
"""

import importlib.util
import json
import shutil
from pathlib import Path

import pytest

from tests.test_front_door_render import _CHROME

ROOT = Path(__file__).resolve().parents[1]
GATE = ROOT / "scripts" / "usecase_publish_gate.py"
PAGE = ROOT / "site" / "use-cases" / "index.html"


def _gate():
    spec = importlib.util.spec_from_file_location("usecase_publish_gate", GATE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _fixture(tmp_path: Path, agent: str) -> Path:
    """A minimal honest catalogue tree: one question, the real page."""
    catalogue = tmp_path / "catalogue"
    catalogue.mkdir()
    question = {
        "id": "UC-Q1",
        "title": "The fixture question",
        "role": "tester",
        "question": "A fixture question the gate can pass.",
        "hops": [
            {
                "node": "fixture-one",
                "class": "Thing",
                "via": "the walk",
                "join_state": "EXISTS",
            }
        ],
        "hop_count": 1,
        "checks": [],
        "actions": [{"action": "decide", "approval": "the tester approves"}],
        "agents": [agent],
        "missing": [],
        "domains": ["security"],
    }
    (catalogue / "questions.md").write_text(
        "## UC-Q1 — The fixture question\n\n"
        "**Role:** tester · **Domains:** security · **Hops:** 1\n\n"
        "> A fixture question the gate can pass.\n\n"
        "```json\n" + json.dumps(question) + "\n```\n",
        encoding="utf-8",
    )
    (catalogue / "universe.json").write_text(
        json.dumps({"entries": [{"name": "fixture-one", "kind": "connector"}]}),
        encoding="utf-8",
    )
    (catalogue / "gap-rows.md").write_text("", encoding="utf-8")
    site = tmp_path / "site" / "use-cases"
    site.mkdir(parents=True)
    shutil.copyfile(PAGE, site / "index.html")
    (tmp_path / "site" / "index.html").write_text(
        '<!DOCTYPE html><html lang="en"><head><title>front door</title>'
        "</head><body></body></html>\n",
        encoding="utf-8",
    )
    return tmp_path


# spec: ORG-CATALOGUE-R015
def test_gate_refuses_an_unresolved_name(tmp_path):
    """A narrative agent is not a served prompt: publication refuses."""
    gate = _gate()
    root = _fixture(tmp_path, "triage agent reads the alert")
    report = gate.run_gate(root, link_checker=lambda url: True, viewport_sizes=())
    assert report["result"] == "PUBLISH_GATE_FAILED"
    assert report["questions"] == 1
    assert any(
        "the agent" in finding and "ORG-CATALOGUE-R009" in finding
        for finding in report["findings"]
    )


# spec: ORG-CATALOGUE-R015
def test_gate_passes_a_clean_surface(tmp_path):
    """Every name resolves, no banned phrasing, every link resolves: pass."""
    gate = _gate()
    root = _fixture(tmp_path, "arbora/prompts/triage")
    report = gate.run_gate(root, link_checker=lambda url: True, viewport_sizes=())
    assert report["result"] == "passed"
    assert report["findings"] == []
    assert report["questions"] == 1


# spec: ORG-CATALOGUE-R015
def test_gate_refuses_banned_phrasing(tmp_path):
    gate = _gate()
    root = _fixture(tmp_path, "arbora/prompts/triage")
    page = root / "site" / "use-cases" / "index.html"
    page.write_text(
        page.read_text(encoding="utf-8") + "\n<p>These links are still to build.</p>\n",
        encoding="utf-8",
    )
    report = gate.run_gate(root, link_checker=lambda url: True, viewport_sizes=())
    assert report["result"] == "PUBLISH_GATE_FAILED"
    assert any(
        "banned phrasing" in finding and "still to build" in finding
        for finding in report["findings"]
    )


# spec: ORG-CATALOGUE-R015
def test_the_viewport_checks_refuse_without_a_browser(tmp_path, monkeypatch):
    """No browser cannot certify the layout: the gate refuses (fail closed)."""
    gate = _gate()
    monkeypatch.setattr(gate, "find_chrome", lambda: None)
    findings = gate.check_viewports(tmp_path, "index.html")
    assert findings and "no headless browser" in findings[0]


# spec: ORG-CATALOGUE-R015
def test_the_cli_refuses_and_reports(tmp_path, capsys):
    gate = _gate()
    root = _fixture(tmp_path, "triage agent reads the alert")
    output = tmp_path / "report.json"
    code = gate.main(["--root", str(root), "--output", str(output)])
    assert code == 1
    report = json.loads(output.read_text(encoding="utf-8"))
    assert report["result"] == "PUBLISH_GATE_FAILED"
    assert any("the agent" in finding for finding in report["findings"])
    assert "PUBLISH_GATE_FAILED" in capsys.readouterr().err


# spec: ORG-CATALOGUE-R015
@pytest.mark.skipif(_CHROME is None, reason="no headless Chrome available")
def test_the_cli_publishes_a_clean_surface(tmp_path, capsys):
    """The CLI passes end to end — browser viewport checks included."""
    gate = _gate()
    catalogue = tmp_path / "catalogue"
    catalogue.mkdir()
    question = {
        "id": "UC-Q1",
        "title": "The fixture question",
        "role": "tester",
        "question": "A fixture question the gate can pass.",
        "hops": [
            {
                "node": "fixture-one",
                "class": "Thing",
                "via": "the walk",
                "join_state": "EXISTS",
            }
        ],
        "hop_count": 1,
        "checks": [],
        "actions": [{"action": "decide", "approval": "the tester approves"}],
        "agents": ["arbora/prompts/triage"],
        "missing": [],
        "domains": ["security"],
    }
    (catalogue / "questions.md").write_text(
        "## UC-Q1 — The fixture question\n\n"
        "**Role:** tester · **Domains:** security · **Hops:** 1\n\n"
        "> A fixture question the gate can pass.\n\n"
        "```json\n" + json.dumps(question) + "\n```\n",
        encoding="utf-8",
    )
    (catalogue / "universe.json").write_text(
        json.dumps({"entries": [{"name": "fixture-one", "kind": "connector"}]}),
        encoding="utf-8",
    )
    (catalogue / "gap-rows.md").write_text("", encoding="utf-8")
    # A minimal honest page over the token block: no links, one text block.
    page_text = PAGE.read_text(encoding="utf-8")
    begin = page_text.index("/*arbora-design-tokens:begin*/")
    end = page_text.index("/*arbora-design-tokens:end*/") + len(
        "/*arbora-design-tokens:end*/"
    )
    site = tmp_path / "site" / "use-cases"
    site.mkdir(parents=True)
    (site / "index.html").write_text(
        '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        "<title>The fixture surface</title>\n<style>\n"
        + page_text[begin:end]
        + "\nbody{margin:0;background:var(--background);color:var(--foreground);"
        "font-size:var(--text-body);line-height:var(--text-body-leading)}\n"
        "</style>\n</head>\n<body>\n<p>The fixture surface is honest.</p>\n"
        "</body>\n</html>\n",
        encoding="utf-8",
    )
    output = tmp_path / "report.json"
    code = gate.main(["--root", str(tmp_path), "--output", str(output)])
    assert code == 0, output.read_text(encoding="utf-8")
    report = json.loads(output.read_text(encoding="utf-8"))
    assert report["result"] == "passed"
    assert "publish-gate" in capsys.readouterr().out
