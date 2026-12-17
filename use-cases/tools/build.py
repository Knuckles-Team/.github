"""Build the use-case explorer: verify, resolve, embed. Spec: ORG-CATALOGUE-R006.

Usage: python3 build.py --sources <root> --out <dir>

Refuses to build (exit 1) when the verifier reports a violation, so a page with
an invented tool, agent, class, join or approval rule is never published. The
output is one self-contained index.html: the data, the styles and the script
are inline, every link is relative or points at a connector's own page.
"""

import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import verify  # noqa: E402
from sources import Sources  # noqa: E402

ORG_PAGES = "https://knuckles-team.github.io"
ORG_REPOS = "https://github.com/Knuckles-Team"
STATUS = {
    "works_today": {
        "label": "Works today",
        "long": "Every tool, agent and engine feature named here is in a released version.",
    },
    "next_release": {
        "label": "Needs the next release",
        "long": "Everything named exists in the source, but at least one part is not in a released version yet.",
    },
    "planned": {
        "label": "Planned",
        "long": "At least one part is written down as a requirement but not built yet.",
    },
}
INTRO = (
    "A use case is a question a person asks, the systems that help answer it, what comes back and what happens "
    "with your approval. Each one below is checked against the real connectors, agents and released versions "
    "when this page is built, and anything that cannot be proven is left out."
)
FOOT = (
    "Works today means every named tool, agent and engine feature is in a released version. It does not mean "
    "your own deployment has those connectors set up. Answers shown are examples with made-up data."
)


def prompt_view(sources: Sources, ref: str) -> dict:
    owner, _, stem = ref.partition("/prompts/")
    repo = sources.repo(owner)
    p = repo.main.prompts()[stem]
    sha = repo.meta["main_sha"]
    return {
        "ref": ref,
        "owner": owner,
        "builtin": owner == "arbora",
        "name": p["title"] or p["role"],
        "role_line": p["goal"] or p["description"],
        "goal": p["goal"],
        "directive": p["directive"],
        "workflow": p["workflow"],
        "guardrails": p["guardrails"],
        "source_label": f"{owner}/{p['path']}",
        "source_url": f"{ORG_REPOS}/{owner}/blob/{sha}/{p['path']}",
    }


def resolve(case: dict, result: dict, sources: Sources, labels: dict) -> dict:
    steps = case["steps"]
    index = {s["id"]: i + 1 for i, s in enumerate(steps)}
    short = {s["id"]: s["short"] for s in steps}
    stages = verify.stages_of(steps)
    joins_at: dict[str, list[str]] = {}
    for j in case.get("joins", []):
        text = j["on"] + (" (a person approves the link once)" if j["kind"] == "approved-edge" else "")
        joins_at.setdefault(j["at"], []).append(text)
    approval_at = {a["step"]: a for a in case.get("approvals", [])}
    steps_out = []
    systems: list[str] = []
    crates: dict[str, str] = {}
    for s in steps:
        conn = s.get("connector")
        if conn and conn not in systems:
            systems.append(conn)
        if s.get("engine"):
            crates[s["engine"]["crate"]] = s["engine"]["label"]
        steps_out.append({
            "id": s["id"], "n": index[s["id"]], "kind": s["kind"], "label": s["label"], "short": s["short"],
            "system": conn or "", "engine": bool(s.get("engine")), "tool": s.get("tool", ""),
            "crate": (s.get("engine") or {}).get("crate", ""), "records": s.get("records", ""),
            "after": s.get("after", []), "agent": s.get("agent", ""),
            "planned": bool(s.get("planned")), "planned_row": (s.get("planned") or {}).get("row", ""),
            "join": "; ".join(joins_at.get(s["id"], [])),
            "approval": "Waits for your approval" if s["id"] in approval_at else "",
        })
    for ref in case.get("agents", []):
        if ref.startswith("arbora/") and "arbora" not in systems:
            systems.append("arbora")
    reasons = result["reasons"]
    word = result["computed"]
    why = []
    seen = set()
    for state, text in reasons:
        if state != "works_today" and text not in seen:
            seen.add(text)
            why.append(text)
    if word == "works_today":
        why = ["Every tool and agent named is in a released version of its connector, and the engine features are in the released engine."]
    approvals = []
    for a in case.get("approvals", []):
        approvals.append({
            "label": a["label"], "who": a["who"],
            "rules": [{
                "quote": r["quote"].replace("`", ""),
                "source_label": r.get("label") or f"{r['repo']}: {Path(r['path']).name}",
                "source_url": f"{ORG_REPOS}/{r['repo']}/blob/{sources.repo(r['repo']).meta['main_sha']}/{r['path']}",
            } for r in a["rules"]],
        })
    ans = case["answer"]
    kind_of = {s["id"]: s["kind"] for s in steps}
    statements = [{
        "text": st["text"],
        "evidence": [{"step": ref, "label": short[ref], "kind": kind_of[ref]} for ref in st["from"]],
    } for st in ans["statements"]]
    technical = [["Steps", " | ".join(f"{index[s['id']]}. {s.get('tool') or (s.get('engine') or {}).get('crate') or (s.get('planned') or {}).get('row') or 'agent'}" for s in steps)]]
    for j in case.get("joins", []):
        technical.append(["Join", f"{j['kind']}: " + (j.get("contract") or j.get("core_class") or j["row"]["row"])])
    technical.append(["Checked against", ", ".join(f"{n} {sources.repo(n).meta.get('release_tag','')}".strip() for n in systems + ["medulla"] if n != "arbora" or True)])
    by_id = {s["id"]: s for s in steps}
    widest = max(sum(1 for i in st if by_id[i]["kind"] == "read") for st in stages)
    return {
        "id": case["id"], "aliases": case.get("aliases", []), "title": case["title"], "question": case["question"],
        "askedBy": case["asked_by"], "who": case["who"], "wants": case["wants"],
        "whoLabels": [labels[w] for w in case["who"]], "featured": case.get("featured", False),
        "owner": case.get("owner", False), "summary": case["summary"], "flowIntro": case["flow_intro"],
        "avail": {"word": word, "why": why}, "steps": steps_out, "stages": stages,
        "parallel": widest, "systems": systems,
        "engineUsed": [{"crate": c, "label": l} for c, l in crates.items()],
        "agents": [prompt_view(sources, r) for r in case.get("agents", [])],
        "approvals": approvals,
        "answer": {"intro": ans["intro"], "statements": statements},
        "run": {"note": case["run_note"]}, "technical": technical,
    }


def build(sources_root: Path, out: Path, data_path: Path | None = None) -> int:
    data_path = data_path or ROOT / "data" / "usecases.json"
    report, results = verify.verify(data_path, sources_root)
    if report.errors:
        for e in report.errors:
            print(f"{e['code']}  {e['use_case']}: {e['message']}", file=sys.stderr)
        print(f"USECASE_VERIFY_FAIL: {len(report.errors)} violations; nothing built", file=sys.stderr)
        return 1
    doc = json.loads(data_path.read_text(encoding="utf-8"))
    sources = Sources(sources_root)
    labels = {w["id"]: w["label"] for w in doc["who"]}
    by_id = {r["id"]: r for r in results}
    cases = [resolve(c, by_id[c["id"]], sources, labels) for c in doc["use_cases"]]
    order = {"works_today": 0, "next_release": 1, "planned": 2}
    cases.sort(key=lambda c: (not c["featured"], order[c["avail"]["word"]], c["title"]))
    systems = {}
    for key, v in doc["systems"].items():
        url = f"{ORG_PAGES}/{key}/" if key not in ("arbora", "medulla") else f"{ORG_PAGES}/{key}/"
        systems[key] = {"name": v["name"], "what": v["what"], "url": url}
    page = {
        "who": doc["who"], "wants": doc["wants"], "status": STATUS, "systems": systems,
        "intro": INTRO, "foot": FOOT, "canopy": "../architecture/", "cases": cases,
    }
    template = (ROOT / "site" / "template.html").read_text(encoding="utf-8")
    html = (template
            .replace("/*TOKENS*/", (ROOT / "site" / "tokens.css").read_text(encoding="utf-8"))
            .replace("/*CSS*/", (ROOT / "site" / "app.css").read_text(encoding="utf-8"))
            .replace("/*JS*/", (ROOT / "site" / "app.js").read_text(encoding="utf-8"))
            .replace("/*DATA*/", json.dumps(page, ensure_ascii=False).replace("</", "<\\/")))
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(html, encoding="utf-8")
    counts: dict[str, int] = {}
    for c in cases:
        counts[c["avail"]["word"]] = counts.get(c["avail"]["word"], 0) + 1
    print(f"built {len(cases)} use cases {counts} -> {out / 'index.html'}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--data", type=Path)
    args = parser.parse_args()
    return build(args.sources, args.out, args.data)


if __name__ == "__main__":
    sys.exit(main())
