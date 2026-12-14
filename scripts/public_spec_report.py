#!/usr/bin/env python3
"""Build the organization-wide public HTML index from owner-native specs.

Only committed files in public GitHub checkouts are read. No workspace
manifest, private draft repository, deployment inventory, or live service is
needed. The output is a point-in-time snapshot, not a live CI status feed.
"""

from __future__ import annotations

import argparse
import functools
import json
import re
import subprocess
import sys
from collections import Counter
from datetime import UTC, datetime
from html import escape
from pathlib import Path
from typing import Any

try:
    from .authority_register import register_summary
    from .requirement_progress import progress, requirement_rows
except ImportError:  # direct script invocation from the workflow
    from authority_register import register_summary
    from requirement_progress import progress, requirement_rows

REPOS = (
    ".github",
    "medulla",
    "scion-sdk",
    "meristem",
    "arbora",
    "overstory",
    "repository-manager",
    "pipelines",
    "tuig",
    "emerald-exchange",
    "tunnel-manager",
    "universal-skills",
    "skill-graphs",
    "axil",
)
# Canonical repositories whose Pages site serves /spec-delivery/.
SPEC_DELIVERY_PAGES = (
    "medulla",
    "scion-sdk",
    "meristem",
    "arbora",
    "overstory",
    "tuig",
    "axil",
)
V1_DELIVERY = frozenset(
    {
        "UNKNOWN",
        "SPECIFIED",
        "BUILDING",
        "BUILT",
        "LANDED",
        "CLOSED",
        "DEFERRED",
        "REJECTED",
    }
)
V2_DELIVERY = frozenset({"SPECIFIED", "LANDED", "VERIFIED", "RETIRED"})
DELIVERY = V1_DELIVERY | V2_DELIVERY
ACCEPTANCE = frozenset({"NOT_AUDITED", "PENDING", "ACCEPTED", "FAILED"})
SHA = re.compile(r"[0-9a-f]{40}\Z")
PUBLIC_URL = re.compile(
    r"https://github\.com/Knuckles-Team/[A-Za-z0-9_.-]+/(?:commit|pull|actions|issues)/[^\s]+\Z"
)


class StatusUncomputable(Exception):
    """The spec-status generator could not compute a repository's status.

    A tooling fault is reported as this typed finding and fails the render;
    it never becomes UNKNOWN for a whole repository, so the workflow keeps
    the last deployed page instead of publishing a guess.
    """

    def __init__(self, repo: str, reason: str) -> None:
        super().__init__(f"status-uncomputable: {repo}: {reason}")
        self.repo = repo
        self.reason = reason


def git(repo: Path, *args: str) -> str:
    process = subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        capture_output=True,
        text=True,
    )
    return process.stdout


def on_main(repo: Path, commit: str) -> bool:
    """True when the commit is an ancestor of the fetched default branch."""
    return (
        subprocess.run(
            [
                "git",
                "-C",
                str(repo),
                "merge-base",
                "--is-ancestor",
                commit,
                "refs/remotes/origin/main",
            ],
            check=False,
            capture_output=True,
        ).returncode
        == 0
    )


def read_status_documents(repo: Path, head: str) -> dict[str, dict]:
    """Schema version 2 status documents at ``head``, computed at read time.

    The map comes from ``generate_at`` in the pipelines repository: it clones
    the source into a throwaway directory and never writes the source. The
    import stays inside the function so test collection and ``--help`` never
    need the pipelines package. A path key with no spec directory is absent.
    """
    from pipelines_hooks.specs.generator import generate_at

    return generate_at(str(repo), head)


@functools.cache
def generator_commit() -> str:
    """The pipelines checkout HEAD the status documents were computed with.

    Empty when the generator package is not importable or its checkout
    carries no Git metadata; the page then states only the computed head.
    """
    try:
        import pipelines_hooks

        root = Path(pipelines_hooks.__file__).resolve().parents[1]
        return git(root, "rev-parse", "HEAD").strip()
    except (ImportError, OSError, TypeError, subprocess.CalledProcessError):
        return ""


def committed_specs(
    repo: Path, owner_repo: str
) -> tuple[tuple[str, str], list[dict[str, Any]]]:
    """Read HEAD blobs only, so dirty worktrees cannot create false claims.

    The manifests are computed at read time by the pipelines generator at
    the repository's HEAD; a committed status.json is never read. A spec
    directory without requirements rows produces no document and stays off
    the page. The revision names the computed head and the generator
    commit used, so every claim on the page carries its evidence.
    """
    revision = git(repo, "rev-parse", "HEAD").strip()
    try:
        documents = read_status_documents(repo, revision)
    except Exception as error:
        # read_status_documents only imports and invokes the generator; every
        # failure there (missing package, shallow history, git errors) is a
        # tooling fault, reported as a typed finding instead of a traceback.
        raise StatusUncomputable(owner_repo, str(error)) from error
    rows: list[dict[str, Any]] = []
    for key in sorted(documents):
        slug = Path(key).parent.name
        if slug.startswith("_"):
            continue
        document = documents[key]
        row = evaluate_status(owner_repo, slug, key, document)
        row["requirements"] = requirement_rows(
            owner_repo, document, valid_evidence, lambda sha: on_main(repo, sha)
        )
        if document.get("schema_version") == 2:
            demote_v2(row)
        rows.append(row)
    return (revision, generator_commit()), rows


def demote_v2(row: dict[str, Any]) -> None:
    """A spec-level LANDED or VERIFIED claim must survive its own rows."""
    if row["delivery"] not in {"LANDED", "VERIFIED"}:
        return
    failed = [item for item in row["requirements"] if item["state"] == "UNKNOWN"]
    if failed:
        row["delivery"] = "UNKNOWN"
        row["problem"] = (
            f"{len(failed)} requirement claim(s) lack proof: {failed[0]['problem']}"
        )
    elif row["delivery"] == "VERIFIED":
        row["acceptance"] = "ACCEPTED"


def valid_evidence(item: Any) -> bool:
    return (
        isinstance(item, dict)
        and item.get("kind")
        in {
            "merged_head",
            "implementation",
            "branch",
            "pr",
            "test",
            "consumer",
            "release",
            "decision",
        }
        and item.get("result") in {"passed", "failed"}
        and isinstance(item.get("commit"), str)
        and SHA.fullmatch(item["commit"]) is not None
        and isinstance(item.get("url"), str)
        and PUBLIC_URL.fullmatch(item["url"]) is not None
    )


def evaluate_status_v2(row: dict[str, Any], manifest: dict[str, Any]) -> dict[str, Any]:
    spec_id = manifest.get("spec_id")
    ids = manifest.get("requirement_ids")
    if not isinstance(spec_id, str) or not spec_id.strip():
        row["problem"] = "Missing spec_id"
        return row
    row["spec_id"] = spec_id
    if not isinstance(ids, list) or not all(isinstance(v, str) for v in ids):
        row["problem"] = "Invalid requirement_ids"
        return row
    row["requirement_ids"] = ids
    if manifest.get("delivery_state") not in V2_DELIVERY:
        row["problem"] = "Unsupported spec delivery_state"
        return row
    row["delivery"] = manifest["delivery_state"]
    return row


def evaluate_status(
    repo: str,
    slug: str,
    spec_path: str,
    manifest: dict[str, Any] | None,
    problem: str = "",
) -> dict[str, Any]:
    row: dict[str, Any] = {
        "repo": repo,
        "slug": slug,
        "spec_path": spec_path,
        "spec_id": slug,
        "requirement_ids": [],
        "delivery": "UNKNOWN",
        "acceptance": "NOT_AUDITED",
        "evidence": [],
        "requirements": [],
        "problem": problem,
    }
    if manifest is None:
        return row
    version = manifest.get("schema_version")
    if version not in {1, 2} or manifest.get("owner_repo") != repo:
        row["problem"] = "Unsupported schema version or owner mismatch"
        return row
    if version == 2:
        return evaluate_status_v2(row, manifest)
    spec_id = manifest.get("spec_id")
    requirement_ids = manifest.get("requirement_ids")
    delivery = manifest.get("delivery_state")
    acceptance = manifest.get("acceptance_state")
    evidence = manifest.get("evidence")
    if not isinstance(spec_id, str) or not spec_id.strip():
        row["problem"] = "Missing spec_id"
        return row
    row["spec_id"] = spec_id
    if not isinstance(requirement_ids, list) or not all(
        isinstance(v, str) for v in requirement_ids
    ):
        row["problem"] = "Invalid requirement_ids"
        return row
    row["requirement_ids"] = requirement_ids
    if (
        delivery not in V1_DELIVERY
        or acceptance not in ACCEPTANCE
        or not isinstance(evidence, list)
    ):
        row["problem"] = "Unknown state or malformed evidence array"
        return row
    if not all(valid_evidence(item) for item in evidence):
        row["problem"] = "Evidence needs a public URL, full commit SHA, kind and result"
        return row
    row["evidence"] = evidence
    passed = [item for item in evidence if item["result"] == "passed"]
    merged = [
        item
        for item in passed
        if item["kind"] == "merged_head"
        and item["url"]
        == f"https://github.com/Knuckles-Team/{repo}/commit/{item['commit']}"
    ]
    merged_shas = {item["commit"] for item in merged}
    if delivery in {"LANDED", "CLOSED"} and not merged:
        row["problem"] = (
            "Landed or closed claim lacks an exact public merged-head commit"
        )
        delivery = "UNKNOWN"
    elif delivery in {"BUILDING", "BUILT"} and not any(
        item["kind"] in {"implementation", "branch", "pr", "merged_head"}
        for item in passed
    ):
        row["problem"] = "Build claim lacks public implementation evidence"
        delivery = "UNKNOWN"
    elif delivery in {"DEFERRED", "REJECTED"} and not any(
        item["kind"] == "decision" for item in passed
    ):
        row["problem"] = "Disposition lacks a public decision record"
        delivery = "UNKNOWN"
    row["delivery"] = delivery
    if acceptance == "ACCEPTED":
        kinds = {item["kind"] for item in passed if item["commit"] in merged_shas}
        if (
            delivery not in {"LANDED", "CLOSED"}
            or "test" not in kinds
            or not ({"consumer", "release"} & kinds)
        ):
            row["problem"] = (
                "Acceptance lacks merged-head test and consumer or release proof"
            )
            acceptance = "NOT_AUDITED"
    elif acceptance == "FAILED" and not any(
        item["kind"] == "test" and item["result"] == "failed" for item in evidence
    ):
        row["problem"] = "Failed acceptance lacks a public failed test result"
        acceptance = "NOT_AUDITED"
    row["acceptance"] = acceptance
    return row


def breakdown(done: dict[str, int]) -> str:
    return (
        f"SPECIFIED {done['specified']} · LANDED {done['landed']} · "
        f"VERIFIED {done['verified']} · RETIRED {done['retired']}"
        + (f" · UNKNOWN {done['unknown']}" if done["unknown"] else "")
    )


def progress_cell(row: dict[str, Any]) -> str:
    """Delivered count, percentage, and the requirements still open."""
    done = progress(row["requirements"])
    remaining = "".join(
        f"<li><code>{escape(item['id'])}</code> {escape(item['state'])}"
        f"{' — ' + escape(item['title']) if item['title'] else ''}"
        f"{' (' + escape(item['problem']) + ')' if item['problem'] else ''}</li>"
        for item in row["requirements"]
        if item["state"] not in {"LANDED", "VERIFIED", "CLOSED", "RETIRED"}
    )
    detail = (
        f"<details><summary>{done['total'] - done['delivered']} open</summary>"
        f"<ul>{remaining}</ul></details>"
        if remaining
        else ""
    )
    return (
        f'<progress max="{done["total"] or 1}" value="{done["delivered"]}"></progress> '
        f"{done['delivered']}/{done['total']} ({done['percent']}%)"
        f"<br><small>{breakdown(done)}</small>{detail}"
    )


def repo_summary(rows: list[dict[str, Any]]) -> str:
    """One line per repository plus the organization total."""
    lines = []
    everything: list[dict[str, str]] = []
    for repo in REPOS:
        owned = [
            item for row in rows if row["repo"] == repo for item in row["requirements"]
        ]
        if not owned:
            continue
        everything.extend(owned)
        done = progress(owned)
        lines.append(
            f"<tr><td>{escape(repo)}</td><td>{done['specified']}</td>"
            f"<td>{done['landed']}</td><td>{done['verified']}</td>"
            f"<td>{done['retired']}</td><td>{done['unknown']}</td>"
            f"<td>{done['delivered']}</td><td>{done['total']}</td>"
            f"<td>{done['percent']}%</td></tr>"
        )
    done = progress(everything)
    lines.append(
        f"<tr><th>All repositories</th><th>{done['specified']}</th>"
        f"<th>{done['landed']}</th><th>{done['verified']}</th>"
        f"<th>{done['retired']}</th><th>{done['unknown']}</th>"
        f"<th>{done['delivered']}</th><th>{done['total']}</th>"
        f"<th>{done['percent']}%</th></tr>"
    )
    return (
        "<table><thead><tr><th>Repository</th><th>Specified</th><th>Landed</th><th>Verified</th>"
        "<th>Retired</th><th>Unknown</th><th>Delivered (landed + verified)</th>"
        "<th>Active requirements</th><th>Complete</th></tr></thead>"
        f"<tbody>{''.join(lines)}</tbody></table>"
    )


def committed_register() -> list[dict[str, Any]]:
    """The committed duplicate-authority register entries; absent means empty."""
    path = (
        Path(__file__).resolve().parents[1]
        / "specs/crossrepo-authority-governance/authority-register.json"
    )
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    entries = document.get("entries") if isinstance(document, dict) else None
    if not isinstance(entries, list):
        return []
    return [entry for entry in entries if isinstance(entry, dict)]


def render(
    revisions: dict[str, str | tuple[str, str]],
    rows: list[dict[str, Any]],
    source_time: str = "unknown",
    register: list[dict[str, Any]] | None = None,
) -> str:
    delivery_counts = Counter(row["delivery"] for row in rows)
    acceptance_counts = Counter(row["acceptance"] for row in rows)

    def badge(state: str) -> str:
        return f'<span class="badge {escape(state.lower())}">{escape(state.replace("_", " "))}</span>'

    body: list[str] = []
    for row in sorted(rows, key=lambda value: (value["repo"], value["spec_id"])):
        repo = escape(row["repo"])
        spec_url = f"https://github.com/Knuckles-Team/{repo}/blob/main/{escape(row['spec_path'])}"
        proof = " ".join(
            f'<a href="{escape(item["url"], quote=True)}">{escape(item["kind"])}</a>'
            for item in row["evidence"]
        )
        issue = (
            f'<span class="issue">{escape(row["problem"])}</span>'
            if row["problem"]
            else ""
        )
        body.append(
            f'<tr data-repo="{repo}" data-delivery="{escape(row["delivery"])}" data-acceptance="{escape(row["acceptance"])}">'
            f'<td><a href="{spec_url}">{escape(row["spec_id"])}</a></td><td>{repo}</td>'
            f"<td>{badge(row['delivery'])}</td><td>{badge(row['acceptance'])}</td>"
            f"<td>{progress_cell(row)}</td><td>{proof}{issue}</td></tr>"
        )

    def revision_item(repo: str, revision: str | tuple[str, str]) -> str:
        head, generator = revision if isinstance(revision, tuple) else (revision, "")
        item = (
            f'<li><a href="https://github.com/Knuckles-Team/{escape(repo)}'
            f'/commit/{escape(head[:12])}">{escape(repo)} @ {escape(head[:12])}</a>'
        )
        if generator:
            item += (
                " computed with "
                f'<a href="https://github.com/Knuckles-Team/pipelines/commit/'
                f'{escape(generator[:12])}">generator {escape(generator[:12])}</a>'
            )
        return f"{item}</li>"

    source_rows = "".join(
        revision_item(repo, revision) for repo, revision in revisions.items()
    )
    count_text = ", ".join(
        f"{state}: {delivery_counts[state]}"
        for state in sorted(DELIVERY)
        if delivery_counts[state]
    )
    accept_text = ", ".join(
        f"{state}: {acceptance_counts[state]}"
        for state in sorted(ACCEPTANCE)
        if acceptance_counts[state]
    )
    register_section = ""
    if register is not None:
        register_section = (
            "<h2>Authority register</h2>"
            "<p>Cross-repository duplicate-authority decisions from the "
            "organization register. An entry with no authority yet is shown "
            "as unresolved and never as accepted.</p>"
            f"{register_summary(register)}"
        )
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Arbora public specification status</title>
<style>
:root {{ color-scheme: light dark; font: 16px system-ui, sans-serif; }} body {{ max-width: 100rem; margin: auto; padding: 1.5rem; }}
table {{ width: 100%; border-collapse: collapse; }} th,td {{ padding: .5rem; border-bottom: 1px solid #8886; text-align: left; vertical-align: top; }}
th {{ position: sticky; top: 0; background: Canvas; }} .badge {{ border: 1px solid #888; border-radius: .4rem; padding: .12rem .35rem; white-space: nowrap; }}
.accepted,.landed,.closed {{ border-color: #18964a; }} .failed,.rejected {{ border-color: #c33; }} .issue {{ display: block; color: #b33; }}
progress {{ width: 6rem; }} details ul {{ margin: .3rem 0; padding-left: 1.1rem; }} label {{ display: inline-block; margin: .3rem 1rem .3rem 0; }} input,select {{ font: inherit; padding: .3rem; }}
</style></head><body>
<main><p><a href="./">Arbora ecosystem</a> · <a href="https://github.com/Knuckles-Team/.github/blob/main/CONTRIBUTING.md">Contribute</a></p><h1>Arbora public specification status</h1>
<p>Snapshot through {escape(source_time)} from the committed <code>specs/</code> revisions listed below in the public repositories. The repository specs and linked CI results are the evidence; source presence alone cannot establish completion.</p>
<p><strong>{len(rows)} specs</strong> · Delivery: {escape(count_text)} · Acceptance: {escape(accept_text)}</p>
<h2>Requirement delivery</h2>
<p>A requirement counts as delivered (LANDED or VERIFIED) only when its status entry cites an implementing commit in <code>landed_in</code> that is on the owner repository's default branch; VERIFIED also needs <code>verified_by</code> test ids. RETIRED requirements are closed and leave the percentage. Everything else is still open, whatever its label.</p>
{repo_summary(rows)}
<h2>Specifications</h2>
<p>To find work ready for contributors, open a specification's remaining requirements below. Each linked owner spec supplies its design, tasks, test contract, and a <code>requirements.md</code> that defines every ID.</p>
<details><summary>State legend and evidence rules</summary>
<p><strong>Delivery (schema version 2):</strong> SPECIFIED = build contract published, not built; LANDED = at least one <code>landed_in</code> commit is on the owner's default branch; VERIFIED = landed and at least one <code>verified_by</code> test id is recorded; RETIRED = closed without delivery, excluded from the percentage. Percent delivered = (LANDED + VERIFIED) / (all requirements minus RETIRED). A claim whose evidence fails (for example a commit not on the default branch) is shown as UNKNOWN with the reason and does not count. Older version 1 manifests (BUILDING, BUILT, CLOSED, DEFERRED, REJECTED, merged-head evidence) are still read.</p>
<p><strong>Acceptance:</strong> NOT AUDITED = no verified acceptance decision; PENDING = review is open; ACCEPTED = merged-head tests plus consumer or release proof at the same commit (version 1) or a spec whose requirements are all proven and VERIFIED (version 2); FAILED = linked failed test. Delivery and acceptance are independent.</p>
<p>This report validates the shape of public evidence and exact commit references. Human reviewers must still evaluate whether linked tests satisfy every requirement.</p></details>
<label>Search <input id="search" type="search" placeholder="Spec, repo, requirement"></label>
<label>Repository <select id="repo"><option value="">All</option>{"".join(f'<option value="{escape(repo)}">{escape(repo)}</option>' for repo in REPOS)}</select></label>
<label>Delivery <select id="delivery"><option value="">All</option>{"".join(f"<option>{escape(s)}</option>" for s in sorted(DELIVERY))}</select></label>
<label>Acceptance <select id="acceptance"><option value="">All</option>{"".join(f"<option>{escape(s)}</option>" for s in sorted(ACCEPTANCE))}</select></label>
<p id="visible" aria-live="polite"></p>
<table><thead><tr><th>Specification</th><th>Owner</th><th>Delivery</th><th>Acceptance</th><th>Requirements delivered</th><th>Public evidence / issue</th></tr></thead><tbody>{"".join(body)}</tbody></table>
{register_section}
<details><summary>Source revisions</summary><ul>{source_rows}</ul></details></main>
<script>
const controls = ['search','repo','delivery','acceptance'].map(id => document.getElementById(id));
function filter() {{ let count = 0; for (const row of document.querySelectorAll('tbody tr')) {{
  const show = row.textContent.toLowerCase().includes(controls[0].value.toLowerCase()) &&
    (!controls[1].value || row.dataset.repo === controls[1].value) &&
    (!controls[2].value || row.dataset.delivery === controls[2].value) &&
    (!controls[3].value || row.dataset.acceptance === controls[3].value);
  row.hidden = !show; if (show) count++;
}} document.getElementById('visible').textContent = `${{count}} matching specs`; }}
controls.forEach(control => control.addEventListener('input', filter)); filter();
</script></body></html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--checkouts-root",
        type=Path,
        help="Directory containing the public repository checkouts",
    )
    parser.add_argument(
        "--repo",
        action="append",
        default=[],
        metavar="NAME=PATH",
        help="Explicit public checkout; repeat for each repository",
    )
    parser.add_argument(
        "--output",
        type=Path,
        required=True,
        help="HTML output path (for the organization hub: site/spec-status.html)",
    )
    args = parser.parse_args()
    paths: dict[str, Path] = {}
    if args.checkouts_root:
        paths = {name: args.checkouts_root / name for name in REPOS}
    for item in args.repo:
        if "=" not in item:
            parser.error("--repo must be NAME=PATH")
        name, path = item.split("=", 1)
        if name not in REPOS:
            parser.error(f"unknown repository {name}")
        paths[name] = Path(path)
    if not paths:
        parser.error("provide --checkouts-root or at least one --repo NAME=PATH")
    revisions: dict[str, tuple[str, str]] = {}
    source_times: list[datetime] = []
    rows: list[dict[str, Any]] = []
    for name in REPOS:
        if name not in paths:
            continue
        path = paths[name]
        if not (path / ".git").exists():
            parser.error(f"not a Git checkout: {path}")
        try:
            revision, found = committed_specs(path, name)
        except StatusUncomputable as finding:
            print(f"error: {finding}", file=sys.stderr)
            return 1
        revisions[name] = revision
        source_times.append(
            datetime.fromisoformat(
                git(path, "show", "-s", "--format=%cI", "HEAD").strip()
            )
        )
        rows.extend(found)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    source_time = max(source_times).astimezone(UTC).strftime("%Y-%m-%d %H:%M UTC")
    args.output.write_text(
        render(revisions, rows, source_time, register=committed_register()),
        encoding="utf-8",
    )
    print(f"Wrote {args.output}: {len(rows)} committed public specs", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
