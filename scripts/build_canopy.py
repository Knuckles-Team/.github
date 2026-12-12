#!/usr/bin/env python3
"""Build the light Canopy shell and the agent-readable text from the export.

The pipelines explorer build writes a heavy ``index.html`` that embeds every
row plus ``export/rows.json``. This script rewrites that page as a light
shell that fetches the export at view time, splits the export into per
repository JSON shards with a summary, writes the agent-readable markdown
(``summary.md`` and ``repos/<repo>.md``, chunked into ``repos/<repo>/`` when a
repository would exceed the text budget), and appends the agent-text pointers
to the architecture ``llms.txt``.

Every output is fail-closed against its byte budget: the shell stays under
``--max-shell-bytes`` (default 300000) and every text file under
``--max-text-bytes`` (default 100000). A breach fails the build with a message
naming the file and the budget; nothing over budget is written.

Entry point: ``python3 scripts/build_canopy.py --architecture site/architecture``
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

DEFAULT_SHELL_BYTES = 300_000
DEFAULT_TEXT_BYTES = 100_000
#: Headroom the chunk furniture (headers, index links) leaves under the text
#: budget so every chunk file itself stays under the budget.
CHUNK_HEADROOM_BYTES = 8_000
CHUNK_FLOOR_BYTES = 1_024
PUBLISHED_BASE = "https://knuckles-team.github.io/.github/architecture/"
ORG_BASE = "https://github.com/Knuckles-Team/"
STEM_TAIL_RE = re.compile(r"-R\d+(?:\.\d+)*$")
ROUTE_BEGIN = "/* canopy-route-parse-begin */"
ROUTE_END = "/* canopy-route-parse-end */"


class BuildError(Exception):
    """A fail-closed build refusal: the reason the build will not publish."""


def stem_of(row_id: str) -> str:
    """The family stem of a row ID: the ID minus its trailing ``-Rnnn[.n...]``."""
    return STEM_TAIL_RE.sub("", row_id)


def load_export(arch: Path) -> tuple[dict, list[dict]]:
    """Read ``export/rows.json`` or refuse: the shell build needs the export."""
    source = arch / "export" / "rows.json"
    if not source.is_file():
        raise BuildError(f"missing export: {source}")
    try:
        doc = json.loads(source.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise BuildError(f"unreadable export {source}: {exc}") from exc
    if not isinstance(doc, dict):
        raise BuildError(f"{source}: the export document is not an object")
    rows = doc.get("rows")
    if not isinstance(rows, list):
        raise BuildError(f"{source}: no rows list in the export document")
    for index, row in enumerate(rows):
        if not isinstance(row, dict) or not row.get("id") or not row.get("repo"):
            raise BuildError(f"{source}: row {index} has no id or repo")
    return doc, rows


def group_by_repo(rows: list[dict]) -> dict[str, list[dict]]:
    """Group the rows by repository, repositories in sorted order."""
    groups: dict[str, list[dict]] = {}
    for row in rows:
        groups.setdefault(str(row["repo"]), []).append(row)
    return {repo: groups[repo] for repo in sorted(groups)}


def shard_row(row: dict) -> dict:
    """One export row with its proof state: reserved when absent, passed through."""
    out = dict(row)
    proof = row.get("proof")
    out["proof"] = (
        proof if proof is not None else {"formal_row": "", "theorem": "", "state": ""}
    )
    return out


def build_summary(
    header: dict, rows: list[dict], groups: dict[str, list[dict]]
) -> dict:
    """The summary document: counts, per-repository pointers, and the proof note."""
    states = Counter(str(row.get("state", "")) for row in rows)
    entries = []
    for repo, group in groups.items():
        repo_states = Counter(str(row.get("state", "")) for row in group)
        families = {str(row.get("family", "")) for row in group if row.get("family")}
        stems = {stem_of(str(row["id"])) for row in group}
        entries.append(
            {
                "repo": repo,
                "rows": len(group),
                "states": dict(sorted(repo_states.items())),
                "families": len(families),
                "stems": sorted(stems),
                "shard": f"export/repos/{repo}.json",
                "text": f"repos/{repo}.md",
                "github": ORG_BASE + repo,
            }
        )
    return {
        "schema_version": 1,
        "built_at": str(header.get("built_at", "")),
        "row_count": len(rows),
        "states": dict(sorted(states.items())),
        "heads": header.get("heads", {}),
        "view": header.get("view", ""),
        "digest": header.get("digest", ""),
        "proof_reservation": {
            "formal_row": "",
            "theorem": "",
            "state": "",
            "note": (
                "Reserved for the proof state of every row: a later build fills "
                "formal_row, theorem and state; empty today."
            ),
        },
        "repos": entries,
    }


def row_line(row: dict) -> str:
    """One markdown line for one row: ID, state, title, family — no HTML."""
    title = " ".join(str(row.get("title", "")).split())
    family = str(row.get("family", ""))
    tail = f" ({family})" if family else ""
    return f"- **{row['id']}** — {row.get('state', '')} — {title}{tail}"


def _state_note(summary: dict) -> str:
    counts = ", ".join(
        f"{count} {state}"
        for state, count in sorted(summary["states"].items())
        if state
    )
    return (
        f"{summary['row_count']} rows ({counts})"
        if counts
        else f"{summary['row_count']} rows"
    )


def summary_md(summary: dict) -> str:
    """The agent-readable index: one table row per repository."""
    states = sorted(summary["states"])
    lines = [
        "# Canopy: specification rows by repository",
        "",
        f"Source export built at {summary['built_at']}: {_state_note(summary)}.",
        "",
        "Agent-readable text: this summary, one markdown list per repository under",
        "`repos/` (chunked into `repos/<repo>/rows-NN.md` when a repository would",
        "exceed the text budget), and JSON shards under `export/repos/`. The",
        "interactive page `index.html` reads `export/summary.json` and the shards.",
        "Every shard row reserves the proof fields `formal_row`, `theorem` and",
        "`state`; they are empty today and pass through unchanged when a later",
        "export fills them.",
        "",
        "| Repository | Rows | " + " | ".join(states) + " | Text | Shard JSON |",
        "|---|---|" + "---|" * (len(states) + 2),
    ]
    for entry in summary["repos"]:
        cells = " | ".join(str(entry["states"].get(state, 0)) for state in states)
        lines.append(
            f"| {entry['repo']} | {entry['rows']} | {cells} "
            f"| [{entry['repo']}]({entry['text']}) | [{entry['repo']}]({entry['shard']}) |"
        )
    lines.append("")
    return "\n".join(lines)


def _chunk_rows(lines: list[str], budget: int) -> list[list[str]]:
    """Pack row lines into chunks whose content stays under ``budget`` bytes."""
    chunks: list[list[str]] = []
    current: list[str] = []
    current_bytes = 0
    for line in lines:
        add = len(line.encode("utf-8")) + 1
        if current and current_bytes + add > budget:
            chunks.append(current)
            current = []
            current_bytes = 0
        current.append(line)
        current_bytes += add
    if current:
        chunks.append(current)
    return chunks


def repo_text_files(
    repo: str,
    group: list[dict],
    summary: dict,
    text_budget: int,
) -> list[tuple[Path, str]]:
    """The markdown files for one repository: one file, or an index plus chunks."""
    entry = next(item for item in summary["repos"] if item["repo"] == repo)
    built_at = summary["built_at"]
    head = (
        f"Source export built at {built_at}: {len(group)} rows "
        f"({', '.join(f'{count} {state}' for state, count in sorted(entry['states'].items()))})."
    )
    lines = [row_line(row) for row in group]
    chunk_budget = max(CHUNK_FLOOR_BYTES, text_budget - CHUNK_HEADROOM_BYTES)
    total_bytes = sum(len(line.encode("utf-8")) + 1 for line in lines)
    shard_rel = "../" + entry["shard"]
    shard_rel_deep = "../../" + entry["shard"]
    if total_bytes <= chunk_budget:
        body = "\n".join(
            [
                f"# {repo}: specification rows",
                "",
                head,
                f"JSON shard: `{shard_rel}`. Index: [summary.md](../summary.md).",
                "",
                *lines,
                "",
            ]
        )
        return [(Path(f"repos/{repo}.md"), body)]
    chunks = _chunk_rows(lines, chunk_budget)
    index_lines = [
        f"# {repo}: specification rows",
        "",
        head,
        f"The list is chunked into {len(chunks)} files under `{repo}/`; the JSON shard is",
        f"`{shard_rel}` and the index is [summary.md](../summary.md).",
        "",
        "| Chunk | Rows | First row | Last row | Bytes |",
        "|---|---|---|---|---|",
    ]
    files: list[tuple[Path, str]] = []
    offset = 0
    for number, chunk in enumerate(chunks, 1):
        name = f"rows-{number:02d}.md"
        first, last = offset, offset + len(chunk) - 1
        offset += len(chunk)
        chunk_body = "\n".join(
            [
                f"# {repo}: rows {first + 1}-{last + 1} of {len(group)} (chunk {number} of {len(chunks)})",
                "",
                head,
                f"Index: [{repo}.md](../{repo}.md). JSON shard: `{shard_rel_deep}`.",
                "",
                *chunk,
                "",
            ]
        )
        files.append((Path(f"repos/{repo}/{name}"), chunk_body))
        size = len(chunk_body.encode("utf-8"))
        index_lines.append(
            f"| [{name}]({repo}/{name}) | {len(chunk)} | {group[first]['id']} "
            f"| {group[last]['id']} | {size} |"
        )
    index_lines.append("")
    files.insert(0, (Path(f"repos/{repo}.md"), "\n".join(index_lines)))
    return files


def llms_pointers(summary: dict, existing: str) -> str:
    """Append the agent-text pointers to the architecture llms.txt, idempotently."""
    lines = [f"Canopy agent summary: {PUBLISHED_BASE}summary.md"]
    for entry in summary["repos"]:
        lines.append(
            f"Canopy agent text, {entry['repo']}: {PUBLISHED_BASE}{entry['text']}"
        )
    lines.append(f"Canopy export summary JSON: {PUBLISHED_BASE}export/summary.json")
    lines.append(f"Canopy export rows JSON: {PUBLISHED_BASE}export/rows.json")
    lines.append(f"Canopy export rows Markdown: {PUBLISHED_BASE}export/rows.md")
    if not existing.strip():
        return "\n".join(lines) + "\n"
    base = existing.rstrip("\n")
    held = set(base.split("\n"))
    additions = [line for line in lines if line not in held]
    if not additions:
        return existing if existing.endswith("\n") else existing + "\n"
    return base + "\n" + "\n".join(additions) + "\n"


SHELL_HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Canopy — Knuckles-Team specification map</title>
<style>
:root{color-scheme:light dark}
body{font:16px/1.5 system-ui,sans-serif;margin:0 auto;max-width:60em;padding:1em}
h1{margin:0}
.sub{margin:.2em 0;color:#666}
#status{margin:.4em 0;font-size:.9em;color:#444}
table{border-collapse:collapse;width:100%;font-size:.9em}
th,td{border:1px solid #ccc;padding:.25em .5em;text-align:left;vertical-align:top}
th{background:#f2f2f2}
.rowitem{border-bottom:1px solid #ddd;padding:.4em 0}
.rowitem .meta{color:#666;font-size:.85em}
.error{color:#b00020}
nav.pager{margin:.6em 0}
nav.pager button{margin-right:.4em}
code{background:#f2f2f2;padding:.1em .3em}
footer{margin-top:2em;font-size:.85em;color:#666;border-top:1px solid #ddd;padding-top:.6em}
</style>
</head>
<body>
<header>
<h1>Canopy</h1>
<p class="sub">Specification rows of the Knuckles-Team ecosystem, read from the export at view time.</p>
<p id="status" role="status">Loading the export summary…</p>
</header>
<main id="view"></main>
<footer>
<p>Agent text: <a href="summary.md">summary.md</a> (per-repository markdown listed there) ·
JSON: <a href="export/summary.json">export/summary.json</a> ·
full export: <a href="export/rows.json">export/rows.json</a> (loaded once per session for search).</p>
<p>Routes: <code>#row=&lt;id&gt;</code> · <code>#repo=&lt;name&gt;</code> · <code>#q=&lt;term&gt;</code> ·
<code>#node=</code>/<code>#part=&lt;family&gt;</code> · <code>#filter=&lt;states&gt;</code> ·
<code>#mode=</code> · <code>#release=</code> · <code>#doc=</code> · <code>#sec=</code>.
Unknown keys stay in the URL.</p>
</footer>
<script>
"use strict";
__ROUTE_BLOCK__
const state = { summary: null, rows: null, shards: new Map(), page: 0 };
const PAGE_SIZE = 200;

function esc(value) {
  return String(value == null ? "" : value).replace(/[&<>"]/g, (c) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;",
  }[c]));
}

async function fetchJson(url) {
  const response = await fetch(url);
  if (!response.ok) throw new Error(url + ": HTTP " + response.status);
  return response.json();
}

function summaryDoc() {
  if (!state.summary) state.summary = fetchJson("export/summary.json");
  return state.summary;
}

function shardDoc(repo) {
  if (!state.shards.has(repo)) {
    state.shards.set(repo, fetchJson("export/repos/" + encodeURIComponent(repo) + ".json"));
  }
  return state.shards.get(repo);
}

function rowsDoc() {
  if (!state.rows) state.rows = fetchJson("export/rows.json");
  return state.rows;
}

function view() {
  return document.getElementById("view");
}

function setStatus(text) {
  document.getElementById("status").textContent = text;
}

function routeLabel(route) {
  const bits = [];
  if (route.row) bits.push("row=" + route.row);
  if (route.repo) bits.push("repo=" + route.repo);
  if (route.q) bits.push("q=" + route.q);
  if (route.node) bits.push("node=" + route.node);
  if (route.filter.length) bits.push("filter=" + route.filter.join(","));
  if (route.mode) bits.push("mode=" + route.mode);
  if (route.release) bits.push("release=" + route.release);
  if (route.doc) bits.push("doc=" + route.doc);
  if (route.sec) bits.push("sec=" + route.sec);
  return bits.length ? "route: " + bits.join(" ") : "default view (no route)";
}

function keepStates(rows, route) {
  if (!route.filter.length) return rows;
  const wanted = new Set(route.filter);
  return rows.filter((row) => wanted.has(String(row.state || "")));
}

function stemOf(id) {
  return String(id).replace(/-R\\d+(\\.\\d+)*$/, "");
}

function rowItem(row) {
  const proof = row.proof && typeof row.proof === "object" ? row.proof : null;
  const bits = [];
  if (proof) {
    if (proof.formal_row) bits.push("formal row: " + proof.formal_row);
    if (proof.theorem) bits.push("theorem: " + proof.theorem);
    if (proof.state) bits.push("proof state: " + proof.state);
  }
  return '<div class="rowitem"><a href="#row=' + encodeURIComponent(row.id) + '"><code>' +
    esc(row.id) + "</code></a> — <strong>" + esc(row.state) + "</strong> — " + esc(row.title) +
    (row.family ? ' <span class="meta">(' + esc(row.family) + ")</span>" : "") +
    (bits.length ? '<div class="meta">' + esc(bits.join(" · ")) + "</div>" : "") +
    ' <span class="meta">repo: ' + esc(row.repo) + "</span></div>";
}

function pager(total, shown) {
  const pages = Math.max(1, Math.ceil(total / PAGE_SIZE));
  if (pages <= 1) return "";
  return '<nav class="pager"><button id="prev"' + (state.page === 0 ? " disabled" : "") +
    ">previous</button><button id=\"next\"" + (state.page >= pages - 1 ? " disabled" : "") +
    ">next</button> page " + (state.page + 1) + " of " + pages + " (" + shown + " on this page)</nav>";
}

function bindPager(onChange) {
  const prev = document.getElementById("prev");
  const next = document.getElementById("next");
  if (prev) prev.onclick = () => { state.page -= 1; onChange(); };
  if (next) next.onclick = () => { state.page += 1; onChange(); };
}

function renderList(rows, route, title) {
  const kept = keepStates(rows, route);
  const start = state.page * PAGE_SIZE;
  const slice = kept.slice(start, start + PAGE_SIZE);
  view().innerHTML =
    "<h2>" + esc(title) + "</h2>" +
    "<p class=\"meta\">" + kept.length + " rows.</p>" +
    pager(kept.length, slice.length) +
    slice.map(rowItem).join("");
  bindPager(() => renderList(rows, route, title));
}

async function showSummary() {
  const summary = await summaryDoc();
  const states = [...new Set(summary.repos.flatMap((entry) => Object.keys(entry.states)))].sort();
  const rows = summary.repos.map((entry) => {
    const cells = states.map((s) => "<td>" + (entry.states[s] || 0) + "</td>").join("");
    return "<tr><td><a href=\"#repo=" + encodeURIComponent(entry.repo) + "\"><code>" +
      esc(entry.repo) + "</code></a></td><td>" + entry.rows + "</td>" + cells +
      '<td><a href="' + esc(entry.text) + '">text</a></td>' +
      '<td><a href="' + esc(entry.shard) + '">json</a></td></tr>';
  }).join("");
  view().innerHTML =
    "<h2>Repositories</h2><table><thead><tr><th>Repository</th><th>Rows</th>" +
    states.map((s) => "<th>" + esc(s) + "</th>").join("") +
    "<th>Text</th><th>Shard</th></tr></thead><tbody>" + rows + "</tbody></table>";
}

async function showRepo(repo, route) {
  const shard = await shardDoc(repo);
  renderList(shard.rows, route, "Repository " + repo);
}

async function showRow(id, route) {
  const summary = await summaryDoc();
  const stem = stemOf(id);
  const candidates = summary.repos.filter((entry) => entry.stems.includes(stem));
  for (const entry of candidates) {
    const shard = await shardDoc(entry.repo);
    const row = shard.rows.find((item) => item.id === id);
    if (row) { renderRow(row); return; }
  }
  view().innerHTML =
    "<h2>Row not found</h2><p><code>" + esc(id) + "</code> is not in the export of repositories " +
    "whose stems include <code>" + esc(stem) + "</code>. <a href=\"\">Back to the map</a>.</p>";
}

function renderRow(row) {
  const fields = [
    ["State", row.state], ["Phase", row.phase], ["Priority", row.priority],
    ["Release", row.release], ["Family", row.family], ["Part", row.part],
    ["Next step", row.next_step], ["Open questions", row.open_questions],
  ];
  const files = row.files && typeof row.files === "object" ? row.files : {};
  const fileLines = Object.entries(files)
    .filter(([, value]) => value)
    .map(([key, value]) => "<li>" + esc(key) + ": <code>" + esc(Array.isArray(value) ? value.join(", ") : value) + "</code></li>")
    .join("");
  const proof = row.proof && typeof row.proof === "object" ? row.proof : null;
  const proofLines = proof
    ? ["formal_row", "theorem", "state"]
        .filter((key) => proof[key])
        .map((key) => "<li>" + esc(key) + ": <code>" + esc(proof[key]) + "</code></li>").join("")
    : "";
  view().innerHTML =
    "<h2><code>" + esc(row.id) + "</code></h2><p>" + esc(row.title) + "</p>" +
    "<p class=\"meta\">repository: <a href=\"#repo=" + encodeURIComponent(row.repo) + "\">" +
    esc(row.repo) + "</a> · <a href=\"repos/" + esc(row.repo) + ".md\">agent text</a> · " +
    "<a href=\"export/repos/" + encodeURIComponent(row.repo) + ".json\">shard JSON</a></p>" +
    "<table><tbody>" +
    fields.filter(([, value]) => value).map(([label, value]) =>
      "<tr><th>" + esc(label) + "</th><td>" + esc(value) + "</td></tr>").join("") +
    (fileLines ? "<tr><th>Files</th><td><ul>" + fileLines + "</ul></td></tr>" : "") +
    (proofLines ? "<tr><th>Proof</th><td><ul>" + proofLines + "</ul></td></tr>" : "") +
    "</tbody></table><p><a href=\"\">Back to the map</a></p>";
}

async function showSearch(term, route) {
  const doc = await rowsDoc();
  const needle = term.toLowerCase();
  const hits = doc.rows.filter((row) =>
    String(row.id).toLowerCase().includes(needle) ||
    String(row.title).toLowerCase().includes(needle) ||
    String(row.family).toLowerCase().includes(needle));
  renderList(hits, route, "Search: " + term + " (" + hits.length + " matches)");
}

async function showNode(node, route) {
  const doc = await rowsDoc();
  const hits = doc.rows.filter((row) =>
    String(row.family) === node || stemOf(row.id) === node ||
    String(row.id).startsWith(node + "-R"));
  renderList(hits, route, "Part: " + node + " (" + hits.length + " rows)");
}

async function applyRoute() {
  const route = parseHash(location.hash);
  setStatus(routeLabel(route));
  state.page = 0;
  try {
    if (route.row) await showRow(route.row, route);
    else if (route.repo) await showRepo(route.repo, route);
    else if (route.q) await showSearch(route.q, route);
    else if (route.node) await showNode(route.node, route);
    else await showSummary();
  } catch (err) {
    view().innerHTML = '<p class="error">Canopy could not load the export: ' + esc(err.message) +
      ". The export is built by the site workflow; try again once it is published.</p>";
  }
}

(async function boot() {
  try {
    const summary = await summaryDoc();
    setStatus("route state below · " + summary.row_count + " rows in " + summary.repos.length +
      " repositories · export built " + (summary.built_at || "unknown"));
  } catch (err) {
    setStatus("Export summary failed to load: " + err.message);
  }
  await applyRoute();
  window.addEventListener("hashchange", applyRoute);
}());
</script>
</body>
</html>
"""


def render_shell() -> str:
    """The shell document with the route parser inlined between the markers."""
    parts = SHELL_HTML.split("__ROUTE_BLOCK__")
    if len(parts) != 2:
        raise BuildError("the shell template lost its route block marker")
    route_block = (
        ROUTE_BEGIN
        + """
function parseHash(hash) {
  const out = { node: "", q: "", row: "", mode: "", filter: [], release: "" };
  let h = String(hash || "").replace(/^#/, "");
  if (!h) return out;
  if (h.indexOf("=") < 0) {
    try { out.node = decodeURIComponent(h); } catch (_) { out.node = h; }
    return out;
  }
  let part = "";
  h.split("&").forEach((pair) => {
    const i = pair.indexOf("=");
    if (i < 0) return;
    const key = pair.slice(0, i);
    let val = pair.slice(i + 1).replace(/\\+/g, " ");
    try { val = decodeURIComponent(val); } catch (_) { /* keep raw */ }
    if (key === "q") out.q = val;
    else if (key === "node") out.node = val;
    else if (key === "part") part = val;
    else if (key === "filter") out.filter = val.split(",").filter(Boolean);
    else if (key === "doc" || key === "sec" || key === "repo" || key === "row" || key === "mode" || key === "release") out[key] = val;
  });
  if (part) out.node = part;
  return out;
}
"""
        + ROUTE_END
    )
    return parts[0] + route_block + parts[1]


def write_json(path: Path, doc: dict) -> None:
    """Write one JSON document, compact and deterministic."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(doc, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )


def build(args: argparse.Namespace) -> None:
    """Build every output in memory, check every budget, then write."""
    arch = args.architecture
    header, rows = load_export(arch)
    groups = group_by_repo(rows)
    summary = build_summary(header, rows, groups)

    shell = render_shell()
    shell_bytes = len(shell.encode("utf-8"))
    if shell_bytes >= args.max_shell_bytes:
        raise BuildError(
            f"index.html: {shell_bytes} bytes is not under the "
            f"{args.max_shell_bytes}-byte shell budget"
        )

    text_files: list[tuple[Path, str]] = [(Path("summary.md"), summary_md(summary))]
    for repo, group in groups.items():
        text_files.extend(repo_text_files(repo, group, summary, args.max_text_bytes))
    for path, body in text_files:
        size = len(body.encode("utf-8"))
        if size >= args.max_text_bytes:
            raise BuildError(
                f"{path}: {size} bytes is not under the {args.max_text_bytes}-byte text budget"
            )

    export = arch / "export"
    (arch / "index.html").write_text(shell, encoding="utf-8")
    write_json(export / "summary.json", summary)
    for repo, group in groups.items():
        shard = {
            "schema_version": 1,
            "repo": repo,
            "built_at": str(header.get("built_at", "")),
            "row_count": len(group),
            "rows": [shard_row(row) for row in group],
        }
        write_json(export / "repos" / f"{repo}.json", shard)
    for path, body in text_files:
        target = arch / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(body, encoding="utf-8")

    llms = arch / "llms.txt"
    existing = llms.read_text(encoding="utf-8") if llms.is_file() else ""
    llms.write_text(llms_pointers(summary, existing), encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    """CLI entry: build the shell, shards, agent text, and llms.txt pointers."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--architecture",
        type=Path,
        required=True,
        help="the architecture directory holding export/rows.json",
    )
    parser.add_argument(
        "--max-shell-bytes",
        type=int,
        default=DEFAULT_SHELL_BYTES,
        help="shell byte budget",
    )
    parser.add_argument(
        "--max-text-bytes",
        type=int,
        default=DEFAULT_TEXT_BYTES,
        help="text byte budget",
    )
    args = parser.parse_args(argv)
    try:
        build(args)
    except BuildError as exc:
        print(f"build_canopy: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
