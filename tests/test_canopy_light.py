"""The light Canopy shell, its export shards, and the agent text.

ORG-FRONT-R010.4 to ORG-FRONT-R010.9: the site workflow rebuilds the Canopy
page as a light shell that reads the export instead of embedding it, the
export is split into per-repository JSON shards with a summary, the
agent-readable markdown stays under its byte budget with chunking, both
llms.txt files point agents at the agent text, the hash-route contract of
the explorer search module survives, and every shard row reserves the proof
fields. The tests drive the builder as a subprocess on fixture exports; no
network call and no pipeline import.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
BUILDER = ROOT / "scripts" / "build_canopy.py"
WORKFLOW = ROOT / ".github" / "workflows" / "spec-status-pages.yml"
SITE_LLMS = ROOT / "site" / "llms.txt"
EXPLORER = "https://knuckles-team.github.io/.github/architecture/"
PUBLISHED_BASE = "https://knuckles-team.github.io/.github/architecture/"
SHELL_BUDGET = 300_000
TEXT_BUDGET = 100_000
BUILT_AT = "2026-12-11T00:00:00Z"
STEM_TAIL = re.compile(r"-R\d+(\.\d+)*$")


def stem_of(row_id: str) -> str:
    """The test-side copy of the builder's family-stem derivation."""
    return STEM_TAIL.sub("", row_id)


def run_builder(arch: Path, *extra: str) -> subprocess.CompletedProcess[str]:
    """Run the builder CLI on one architecture directory."""
    return subprocess.run(
        [sys.executable, str(BUILDER), "--architecture", str(arch), *extra],
        capture_output=True,
        text=True,
        check=False,
        cwd=ROOT,
    )


def make_row(
    index: int,
    repo: str,
    state: str = "VERIFIED",
    title: str | None = None,
    row_id: str | None = None,
    **extra,
):
    """One export row with the full live field shape."""
    row = {
        "id": row_id or f"{repo.upper()}-R{index:03d}",
        "title": title or f"Row {index} of {repo}",
        "repo": repo,
        "family": f"{repo.upper()}-FAMILY",
        "part": "",
        "state": state,
        "phase": "",
        "priority": "",
        "release": "",
        "line": "",
        "files": {
            "requirements": "",
            "spec": "",
            "plan": "",
            "tasks": "",
            "test-spec": "",
            "research": "",
            "checklists": [],
        },
        "next_step": "",
        "open_questions": "",
    }
    row.update(extra)
    return row


def write_export(arch: Path, rows: list[dict], built_at: str = BUILT_AT) -> None:
    """Write a fixture export in the live rows.json shape."""
    export = arch / "export"
    export.mkdir(parents=True, exist_ok=True)
    doc = {
        "schema_version": 1,
        "built_at": built_at,
        "heads": {"medulla": "0000000"},
        "row_count": len(rows),
        "view": "github",
        "digest": "fixture",
        "rows": rows,
    }
    (export / "rows.json").write_text(json.dumps(doc), encoding="utf-8")


def small_rows() -> list[dict]:
    """A three-repository fixture with mixed states."""
    return [
        make_row(1, "medulla"),
        make_row(2, "medulla", state="SPECIFIED"),
        make_row(1, "arbora", state="RETIRED"),
        make_row(2, "arbora"),
        make_row(1, "pipelines"),
    ]


# spec: ORG-FRONT-R010.4
def test_shell_stays_under_the_byte_budget(tmp_path):
    """The published shell is a light page that carries no row data."""
    rows = [
        make_row(i, repo, title=f"ZEBRA-TITLE-{repo}-{i}")
        for repo in ("medulla", "arbora")
        for i in range(1, 4)
    ]
    arch = tmp_path / "site" / "architecture"
    write_export(arch, rows)
    result = run_builder(arch)
    assert result.returncode == 0, result.stderr
    page = arch / "index.html"
    assert page.is_file()
    assert len(page.read_bytes()) < SHELL_BUDGET
    text = page.read_text(encoding="utf-8")
    for row in rows:
        assert row["title"] not in text
        assert row["id"] not in text
    assert "export/summary.json" in text
    assert "parseHash" in text


# spec: ORG-FRONT-R010.4
def test_build_refuses_when_a_budget_is_exceeded(tmp_path):
    """A budget breach fails the build and nothing over budget is written."""
    arch = tmp_path / "shell"
    write_export(arch, small_rows())
    result = run_builder(arch, "--max-shell-bytes", "1000")
    assert result.returncode != 0
    assert "shell budget" in result.stderr
    assert not (arch / "index.html").exists()
    assert not (arch / "summary.md").exists()

    huge = tmp_path / "text"
    write_export(huge, [make_row(1, "medulla", title="X" * 120_000)])
    result = run_builder(huge)
    assert result.returncode != 0
    assert "text budget" in result.stderr
    assert not (huge / "index.html").exists()
    assert not (huge / "summary.md").exists()
    assert not (huge / "export" / "summary.json").exists()


# spec: ORG-FRONT-R010.4
def test_workflow_builds_the_shell_after_the_export_check():
    """The workflow builds the shell after Verify export and before the upload."""
    text = WORKFLOW.read_text(encoding="utf-8")
    verify = "      - name: Verify export\n"
    shell = "      - name: Build the light Canopy shell and agent text\n"
    upload = "      - name: Upload Pages artifact\n"
    assert text.index(verify) < text.index(shell) < text.index(upload)
    block = text.split(shell, 1)[1].split("      - name:", 1)[0]
    assert "hub/scripts/build_canopy.py" in block
    assert "--architecture hub/site/architecture" in block
    assert "set -euo pipefail" in block
    assert "continue-on-error" not in block and "||" not in block


# spec: ORG-FRONT-R010.5
def test_shards_and_summary_agree_with_the_export(tmp_path):
    """Every exported row lands in exactly one shard and the summary agrees."""
    rows = [
        make_row(1, "medulla", row_id="MEDULLA-R001.1"),
        make_row(2, "medulla", state="SPECIFIED"),
        make_row(1, "arbora", state="RETIRED"),
        make_row(2, "arbora"),
        make_row(1, "pipelines"),
    ]
    arch = tmp_path / "site" / "architecture"
    write_export(arch, rows)
    result = run_builder(arch)
    assert result.returncode == 0, result.stderr
    summary = json.loads((arch / "export" / "summary.json").read_text(encoding="utf-8"))
    assert summary["row_count"] == len(rows)
    assert summary["built_at"] == BUILT_AT
    assert summary["states"] == {"RETIRED": 1, "SPECIFIED": 1, "VERIFIED": 3}
    seen: list[str] = []
    total = 0
    for entry in summary["repos"]:
        shard = json.loads((arch / entry["shard"]).read_text(encoding="utf-8"))
        assert shard["repo"] == entry["repo"]
        assert shard["row_count"] == entry["rows"] == len(shard["rows"])
        assert shard["built_at"] == BUILT_AT
        assert (arch / entry["text"]).is_file()
        assert entry["github"] == "https://github.com/Knuckles-Team/" + entry["repo"]
        for row in shard["rows"]:
            seen.append(row["id"])
            assert stem_of(row["id"]) in entry["stems"]
            assert row["proof"] == {"formal_row": "", "theorem": "", "state": ""}
        total += entry["rows"]
    assert total == len(rows)
    assert sorted(seen) == sorted(row["id"] for row in rows)
    medulla = next(entry for entry in summary["repos"] if entry["repo"] == "medulla")
    assert medulla["families"] == 1
    assert medulla["stems"] == ["MEDULLA"]


# spec: ORG-FRONT-R010.6
def test_agent_text_files_stay_under_the_byte_budget(tmp_path):
    """Every text file stays under the budget and a large repo chunks."""
    big = [
        make_row(i, "bigrepo", title=f"BIG TITLE {i:04d} " + "padding" * 15)
        for i in range(1, 1301)
    ]
    rows = big + [make_row(1, "medulla"), make_row(2, "medulla", state="SPECIFIED")]
    arch = tmp_path / "site" / "architecture"
    write_export(arch, rows)
    result = run_builder(arch)
    assert result.returncode == 0, result.stderr
    assert len((arch / "summary.md").read_bytes()) < TEXT_BUDGET
    assert "bigrepo" in (arch / "summary.md").read_text(encoding="utf-8")
    chunk_dir = arch / "repos" / "bigrepo"
    assert chunk_dir.is_dir(), "the 1300-row repository must chunk"
    chunks = sorted(chunk_dir.glob("rows-*.md"))
    assert len(chunks) >= 2
    index_text = (arch / "repos" / "bigrepo.md").read_text(encoding="utf-8")
    ids: list[str] = []
    for number, chunk in enumerate(chunks, 1):
        assert len(chunk.read_bytes()) < TEXT_BUDGET
        assert f"[rows-{number:02d}.md](bigrepo/rows-{number:02d}.md)" in index_text
        ids += re.findall(
            r"^- \*\*([^*]+)\*\*", chunk.read_text(encoding="utf-8"), re.MULTILINE
        )
    assert ids == [row["id"] for row in big]
    assert not (arch / "repos" / "medulla").exists(), (
        "a small repository stays one file"
    )
    whole = "\n".join(
        path.read_text(encoding="utf-8")
        for path in [arch / "repos" / "bigrepo.md", *chunks]
    )
    for row in (big[0], big[650], big[-1]):
        assert row["id"] in whole
        assert row["title"] in whole
        assert row["state"] in whole
        assert row["family"] in whole
    for path in [arch / "summary.md", arch / "repos" / "bigrepo.md", *chunks]:
        body = path.read_text(encoding="utf-8")
        for tag in ("<table", "<td", "<tr", "<div", "<span", "<script", "<style"):
            assert tag not in body
        assert not any(line.startswith("<") for line in body.splitlines())


# spec: ORG-FRONT-R010.7
def test_llms_txt_points_agents_at_the_agent_text(tmp_path):
    """Both llms.txt files name the agent text and the build stays idempotent."""
    arch = tmp_path / "site" / "architecture"
    write_export(arch, small_rows())
    existing = "# Canopy: a map of every part and spec row.\nFront door: https://knuckles-team.github.io/.github/\n"
    (arch / "llms.txt").write_text(existing, encoding="utf-8")
    result = run_builder(arch)
    assert result.returncode == 0, result.stderr
    llms = (arch / "llms.txt").read_text(encoding="utf-8")
    assert existing.rstrip("\n") in llms
    assert f"Canopy agent summary: {PUBLISHED_BASE}summary.md" in llms
    for repo in ("medulla", "arbora", "pipelines"):
        assert f"Canopy agent text, {repo}: {PUBLISHED_BASE}repos/{repo}.md" in llms
    assert f"Canopy export summary JSON: {PUBLISHED_BASE}export/summary.json" in llms
    assert f"Canopy export rows JSON: {PUBLISHED_BASE}export/rows.json" in llms
    result = run_builder(arch)
    assert result.returncode == 0, result.stderr
    assert (arch / "llms.txt").read_text(encoding="utf-8") == llms
    site = SITE_LLMS.read_text(encoding="utf-8")
    assert f"{EXPLORER}summary.md" in site
    assert f"{EXPLORER}export/summary.json" in site


# spec: ORG-FRONT-R010.8
def test_shell_keeps_the_hash_route_contract(tmp_path):
    """The shell parses every explorer hash key and keeps unknown keys in the URL."""
    arch = tmp_path / "site" / "architecture"
    write_export(arch, small_rows())
    result = run_builder(arch)
    assert result.returncode == 0, result.stderr
    page = (arch / "index.html").read_text(encoding="utf-8")
    match = re.search(
        r"/\* canopy-route-parse-begin \*/(.*?)/\* canopy-route-parse-end \*/",
        page,
        re.DOTALL,
    )
    assert match, "the shell must carry the marked route parser"
    assert "location.replace" not in page
    assert "location.hash =" not in page and "location.hash=" not in page
    node = shutil.which("node")
    if node is None:
        pytest.skip(
            "node is not installed; the marked route parser is checked structurally"
        )
    vectors = [
        (
            "",
            {"node": "", "q": "", "row": "", "mode": "", "filter": [], "release": ""},
            [],
        ),
        ("#row=ABC-R001", {"row": "ABC-R001"}, []),
        ("#repo=medulla", {"repo": "medulla"}, []),
        ("#q=a+b%20c", {"q": "a b c"}, []),
        ("#node=N1", {"node": "N1"}, []),
        ("#part=P1", {"node": "P1"}, []),
        ("#node=N1&part=P1", {"node": "P1"}, []),
        ("#part=P1&node=N1", {"node": "P1"}, []),
        ("#filter=VERIFIED,SPECIFIED", {"filter": ["VERIFIED", "SPECIFIED"]}, []),
        ("#filter=", {"filter": []}, []),
        ("#mode=list&release=2026.1", {"mode": "list", "release": "2026.1"}, []),
        (
            "#doc=medulla/core.md&sec=heading",
            {"doc": "medulla/core.md", "sec": "heading"},
            [],
        ),
        ("#ABC-R001", {"node": "ABC-R001"}, []),
        (
            "#repo=medulla&row=MEDULLA-R001&foo=bar",
            {"repo": "medulla", "row": "MEDULLA-R001"},
            ["foo"],
        ),
    ]
    harness = tmp_path / "route-test.cjs"
    harness.write_text(
        match.group(1)
        + "\nconst vectors = "
        + json.dumps(vectors)
        + ";\nconsole.log(JSON.stringify(vectors.map(([h]) => parseHash(h))));\n",
        encoding="utf-8",
    )
    result = subprocess.run(
        [node, str(harness)], capture_output=True, text=True, check=False
    )
    assert result.returncode == 0, result.stderr
    got = json.loads(result.stdout)
    assert len(got) == len(vectors)
    for (hash_text, expected, absent), actual in zip(vectors, got, strict=True):
        for key, want in expected.items():
            assert actual.get(key) == want, (hash_text, key, actual)
        for key in absent:
            assert key not in actual, (hash_text, key, actual)


# spec: ORG-FRONT-R010.9
def test_proof_fields_are_reserved_and_passed_through(tmp_path):
    """Shard rows reserve the proof fields and pass a present proof through."""
    proof = {"formal_row": "F-9", "theorem": "T-9", "state": "proved", "extra": "kept"}
    rows = [make_row(1, "medulla"), make_row(2, "medulla", proof=proof)]
    arch = tmp_path / "site" / "architecture"
    write_export(arch, rows)
    result = run_builder(arch)
    assert result.returncode == 0, result.stderr
    shard = json.loads(
        (arch / "export" / "repos" / "medulla.json").read_text(encoding="utf-8")
    )
    assert shard["rows"][0]["proof"] == {"formal_row": "", "theorem": "", "state": ""}
    assert shard["rows"][1]["proof"] == proof
    summary = json.loads((arch / "export" / "summary.json").read_text(encoding="utf-8"))
    reservation = summary["proof_reservation"]
    assert reservation["formal_row"] == ""
    assert reservation["theorem"] == ""
    assert reservation["state"] == ""
    assert reservation["note"]
    page = (arch / "index.html").read_text(encoding="utf-8")
    assert "formal_row" in page
