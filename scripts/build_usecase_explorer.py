"""Render the use-case catalogue as the data of the use-case explorer page (ORG-CATALOGUE-R006).

Reads catalogue/questions.md and writes one JSON array, a record per question:
its id, title, role, domains, hop count, question text, hop chain (node, class,
contribution, join state, wait note), checks, actions with their approval
steps, agent graph and missing joins. The Pages build runs it; the JSON is
never committed. Standard library only.

Usage: python3 scripts/build_usecase_explorer.py <questions.md> <out.json>
"""

import json
import re
import sys
from pathlib import Path

HEAD = re.compile(r"^## (UC-Q\d+) — (.*)$", re.MULTILINE)
META = re.compile(
    r"\*\*Role:\*\* (.*?) · .*?\*\*Domains:\*\* (.*?) · \*\*Hops:\*\* (\d+)"
)
HOP = re.compile(r"^\| (\d+) \| `([^`]+)` \| (\S+) \| (.*?) \| (.*?) \|$", re.MULTILINE)
ACTION = re.compile(r"\d+\. (.*?)(?: — \*approval:\* (.*))?$")


def _section(body: str, name: str) -> str:
    found = re.search(
        r"^### " + name + r".*?\n(.*?)(?=^### |\Z)", body, re.MULTILINE | re.DOTALL
    )
    return found.group(1).strip() if found else ""


def _bullets(text: str) -> list[str]:
    return [
        line[2:].replace("**", "").replace("`", "").strip()
        for line in text.splitlines()
        if line.startswith("- ")
    ]


def parse(markdown: str) -> list[dict]:
    """Every question of the catalogue as one explorer record, in catalogue order."""
    parts = HEAD.split(markdown)
    records = []
    for index in range(1, len(parts), 3):
        qid, title, body = parts[index], parts[index + 1].strip(), parts[index + 2]
        meta = META.search(body)
        quote = re.search(r"^> (.*)$", body, re.MULTILINE)
        chain = []
        for n, node, cls, what, join in HOP.findall(body):
            seg = [p.strip() for p in join.split("·")]
            chain.append(
                {
                    "n": int(n),
                    "node": node,
                    "cls": cls,
                    "what": what,
                    "status": seg[0],
                    "note": seg[2] if len(seg) > 2 else "",
                }
            )
        actions = []
        for line in _section(body, "Actions").splitlines():
            step = ACTION.match(line)
            if step:
                actions.append({"do": step.group(1), "approval": step.group(2) or ""})
        records.append(
            {
                "id": qid,
                "title": title,
                "role": meta.group(1) if meta else "",
                "domains": [d.strip() for d in meta.group(2).split(",")]
                if meta
                else [],
                "hops": int(meta.group(3)) if meta else len(chain),
                "question": quote.group(1).strip() if quote else "",
                "chain": chain,
                "checks": _bullets(_section(body, "Checks")),
                "actions": actions,
                "agents": [
                    re.sub(r"^\d+\. ", "", line)
                    for line in _section(body, "Agent graph").splitlines()
                    if re.match(r"\d+\. ", line)
                ],
                "missing": _bullets(_section(body, "Missing joins")),
            }
        )
    return records


def main(argv: list[str]) -> int:
    source, target = Path(argv[1]), Path(argv[2])
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        json.dumps(parse(source.read_text(encoding="utf-8")), ensure_ascii=False),
        encoding="utf-8",
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
