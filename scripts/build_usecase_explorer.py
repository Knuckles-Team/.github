"""Render the use-case catalogue as the data of the use-case explorer page.

Rows: ORG-CATALOGUE-R006 (the page is built from catalogue/questions.md at
Pages build time and the data is never committed), ORG-CATALOGUE-R013 (the
page explains itself to an outsider: every record carries its plain summary
and every identifier carries its label) and ORG-CATALOGUE-R014 (the hop view
draws the dependency graph: stages, critical path and width are computed
here and drawn by the page).

Reads catalogue/questions.md (the machine-readable metadata blocks of each
question) plus the sibling catalogue/universe.json and catalogue/gap-rows.md,
and writes one JSON array, a record per question. The record keeps the
explorer shape of R006 (id, title, role, domains, hop count, chain, checks,
actions with approval steps, agents, missing) and adds the R013/R014 fields:
per-hop node kind, record-class label, resolved hop dependencies, stages,
critical path and width, and the plain summary (who asks, what they get
back, what works today, what is not connected yet).

Raw join ids, join evidence and wait notes are never emitted: the page shows
labels and plain words only (ORG-CATALOGUE-R013), and the banned phrasings
of ORG-CATALOGUE-R010 live in the evidence text, not here.

Standard library only.

Usage: python3 scripts/build_usecase_explorer.py <questions.md> <out.json>
"""

import json
import re
import sys
from pathlib import Path

JOIN_STATES = frozenset({"EXISTS", "INFERRABLE", "MISSING"})
HEAD = re.compile(r"^## (UC-Q\d+) — (.*)$", re.MULTILINE)
BLOCK = re.compile(r"```json\n(.*?)\n```", re.DOTALL)
GAP_ROW = re.compile(
    r"\| `([a-z0-9-]+)` \| `([A-Z][A-Z0-9-]*-R\d{3})` \| (.*) \|$", re.MULTILINE
)
GAP_OWNED = re.compile(
    r"\| \d+ \| `([A-Z][A-Z0-9-]*-R\d{3})` \| (.+?) \| .+? \| (.+?) \|$",
    re.MULTILINE,
)

# The plain-language kind of every universe entry (ORG-CATALOGUE-R013 labels).
KIND_LABELS = {"connector": "connector", "capability": "engine capability"}


class ExplorerError(ValueError):
    """The catalogue could not be rendered honestly."""


def load_universe(path: Path) -> dict[str, str]:
    """The universe's entries as name -> plain-language kind label."""
    doc = json.loads(path.read_text(encoding="utf-8"))
    kinds = {}
    for entry in doc.get("entries", []):
        kind = KIND_LABELS.get(entry.get("kind", ""), "")
        if kind:
            kinds[entry["name"]] = kind
    return kinds


def load_gap_rows(path: Path) -> dict[str, dict]:
    """The gap name -> {row, owner, what} table of catalogue/gap-rows.md.

    The mapping table names each gap's proposed row; the ranked table carries
    the row's owner repository and what the row proposes.
    """
    text = path.read_text(encoding="utf-8")

    def plain(value: str) -> str:
        return value.replace("**", "").replace("`", "").strip()

    ranked = {
        match.group(1): {
            "owner": plain(match.group(2)),
            "what": plain(match.group(3)),
        }
        for match in GAP_OWNED.finditer(text)
    }
    gaps = {}
    for match in GAP_ROW.finditer(text):
        name, row, listed = match.groups()
        detail = ranked.get(row, {"owner": "", "what": ""})
        gaps[name] = {
            "row": row,
            "owner": detail["owner"],
            "what": detail["what"],
            "questions": [q.strip() for q in listed.split(",") if q.strip()],
        }
    return gaps


def _dependencies(hops: list[dict]) -> list[list[int]]:
    """The resolved dependency of every hop as 1-based hop numbers.

    A hop declares the hops it needs in its ``after`` list (ORG-CATALOGUE-
    R011). A catalogue written before that field existed chains its hops in
    order, so a hop without declarations depends on the hop before it. An
    unknown reference, a self reference or a cycle is refused (HOP_CYCLE,
    HOP_DEPENDENCY_UNKNOWN).
    """
    count = len(hops)
    deps: list[list[int]] = []
    for index, hop in enumerate(hops, start=1):
        declared = hop.get("after")
        if declared is None:
            after = [index - 1] if index > 1 else []
        else:
            after = [int(value) for value in declared]
        for value in after:
            if not 1 <= value <= count:
                raise ExplorerError(
                    f"HOP_DEPENDENCY_UNKNOWN: hop {index} needs hop {value}, "
                    "which the question does not have"
                )
            if value == index:
                raise ExplorerError(f"HOP_CYCLE: hop {index} needs itself")
        deps.append(sorted(set(after)))
    return deps


def _stages(deps: list[list[int]]) -> list[list[int]]:
    """The topological layering: one stage per dependency depth."""
    stage_of: dict[int, int] = {}
    state: dict[int, int] = {}

    def depth(hop: int) -> int:
        if state.get(hop) == 1:
            raise ExplorerError(f"HOP_CYCLE: hop {hop} closes a dependency cycle")
        if state.get(hop) == 2:
            return stage_of[hop]
        state[hop] = 1
        value = 1 + max((depth(a) for a in deps[hop - 1]), default=0)
        stage_of[hop] = value
        state[hop] = 2
        return value

    for hop in range(1, len(deps) + 1):
        depth(hop)
    stages: list[list[int]] = []
    for hop in range(1, len(deps) + 1):
        stage = stage_of[hop]
        while len(stages) < stage:
            stages.append([])
        stages[stage - 1].append(hop)
    return stages


def _critical_path(deps: list[list[int]]) -> list[int]:
    """The longest chain of dependent hops, walk-back deterministic.

    Every hop on the path must finish before the next may start; the other
    hops can run alongside it. Ties break towards the lowest hop number.
    """
    length: dict[int, int] = {}

    def depth(hop: int) -> int:
        if hop not in length:
            length[hop] = 1 + max((depth(a) for a in deps[hop - 1]), default=0)
        return length[hop]

    for hop in range(1, len(deps) + 1):
        depth(hop)
    end = max(length, key=lambda hop: (length[hop], -hop))
    path = [end]
    while deps[end - 1]:
        predecessor = min(
            (a for a in deps[end - 1] if length[a] == length[end] - 1),
        )
        path.append(predecessor)
        end = predecessor
    path.reverse()
    return path


def parse(
    markdown: str,
    *,
    universe: dict[str, str] | None = None,
    gap_rows: dict[str, dict] | None = None,
) -> list[dict]:
    """Every question of the catalogue as one explorer record, in catalogue
    order. The metadata block of each question is the source; the heading
    order and the declared hop count are cross-checked, never trusted."""
    universe = universe or {}
    gap_rows = gap_rows or {}
    parts = HEAD.split(markdown)
    records = []
    for index in range(1, len(parts), 3):
        qid, title, body = parts[index], parts[index + 1].strip(), parts[index + 2]
        found = BLOCK.search(body)
        if found is None:
            raise ExplorerError(f"{qid}: the question carries no metadata block")
        meta = json.loads(found.group(1))
        if meta.get("id") != qid:
            raise ExplorerError(f"{qid}: the metadata block names {meta.get('id')!r}")
        if title and meta.get("title", title) != title:
            raise ExplorerError(f"{qid}: the metadata block and the heading disagree")
        hops = meta.get("hops", [])
        declared = meta.get("hop_count", len(hops))
        if declared != len(hops):
            raise ExplorerError(
                f"{qid}: the block declares {declared} hops and holds {len(hops)}"
            )
        if not meta.get("question") or not meta.get("actions"):
            raise ExplorerError(f"{qid}: the question needs its text and actions")
        deps = _dependencies(hops)
        stages = _stages(deps)
        critical = _critical_path(deps)
        stage_index = {
            hop: position
            for position, stage in enumerate(stages, start=1)
            for hop in stage
        }
        chain = []
        for number, hop in enumerate(hops, start=1):
            state = hop.get("join_state", "")
            if state not in JOIN_STATES:
                raise ExplorerError(f"{qid} hop {number}: unknown join state {state!r}")
            node = hop.get("node", "")
            if universe:
                # With the universe in hand the build is strict: a node that
                # resolves to nothing is refused (ORG-CATALOGUE-R009).
                kind = "planned" if hop.get("planned") else universe.get(node, "")
                if not kind:
                    raise ExplorerError(
                        f"{qid} hop {number}: node {node!r} resolves to nothing "
                        "(ORG-CATALOGUE-R009)"
                    )
            else:
                kind = "planned" if hop.get("planned") else None
            chain.append(
                {
                    "n": number,
                    "node": node,
                    "node_kind": kind,
                    "planned": hop.get("planned", ""),
                    "cls": hop.get("class", ""),
                    "class_label": "record class",
                    "what": hop.get("via", ""),
                    "status": state,
                    "after": deps[number - 1],
                    "stage": stage_index[number],
                    "critical": number in critical,
                }
            )
        actions = [
            {"do": action.get("action", ""), "approval": action.get("approval", "")}
            for action in meta.get("actions", [])
        ]
        missing = []
        for name in meta.get("missing", []):
            row = gap_rows.get(name) if gap_rows else None
            if gap_rows and row is None:
                raise ExplorerError(
                    f"{qid}: missing join {name!r} has no proposed row "
                    "(ORG-CATALOGUE-R005)"
                )
            detail = row or {"row": "", "owner": "", "what": "", "questions": []}
            missing.append({"gap": name, **detail})
        connected = sum(1 for hop in chain if hop["status"] == "EXISTS")
        inferred = sum(1 for hop in chain if hop["status"] == "INFERRABLE")
        records.append(
            {
                "id": qid,
                "title": title,
                "role": meta.get("role", ""),
                "showcase": meta.get("showcase", 0),
                "domains": meta.get("domains", []),
                "hops": declared,
                "question": meta.get("question", ""),
                "chain": chain,
                "checks": [
                    f"{check.get('layer', '')} — {check.get('what', '')}"
                    for check in meta.get("checks", [])
                ],
                "actions": actions,
                "agents": meta.get("agents", []),
                "missing": missing,
                "stages": stages,
                "critical_path": critical,
                "width": max((len(stage) for stage in stages), default=0),
                "summary": {
                    "asks": meta.get("role", ""),
                    "gets": actions[-1] if actions else {"do": "", "approval": ""},
                    "works_today": connected,
                    "inferred": inferred,
                    "not_connected": sum(
                        1 for hop in chain if hop["status"] == "MISSING"
                    ),
                },
            }
        )
    if not records:
        raise ExplorerError("the catalogue holds no questions")
    return records


def render(source: Path, target: Path) -> list[dict]:
    """Build the explorer data of one catalogue tree; the CLI and the gate use it."""
    universe = load_universe(source.parent / "universe.json")
    gap_rows = load_gap_rows(source.parent / "gap-rows.md")
    records = parse(
        source.read_text(encoding="utf-8"), universe=universe, gap_rows=gap_rows
    )
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(records, ensure_ascii=False), encoding="utf-8")
    return records


def main(argv: list[str]) -> int:
    source, target = Path(argv[1]), Path(argv[2])
    try:
        render(source, target)
    except (ExplorerError, OSError, json.JSONDecodeError) as error:
        print(f"build_usecase_explorer: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
