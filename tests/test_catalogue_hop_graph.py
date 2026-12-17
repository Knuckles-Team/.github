"""The hop graph of every question is a dependency graph, not a line
(ORG-CATALOGUE-R011).

Each hop declares the hops it needs (``after: [n, ...]``); the committed
stages are the topological layering of that relation, the width is the widest
stage, the critical path is a chain of direct dependencies, and one checkable
claim is written as a machine-checkable proof obligation bound to the
scheduling row MERISTEM-RUN-R021. A cyclic after graph is refused with
HOP_CYCLE and a dependency on a hop that does not exist with
HOP_DEPENDENCY_UNKNOWN. Standard library and pytest only, offline from the
committed files.
"""

import itertools
import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
QUESTIONS_MD = ROOT / "catalogue" / "questions.md"


class HopCycleError(Exception):
    """HOP_CYCLE: the after relation has a cycle."""


class HopDependencyUnknownError(Exception):
    """HOP_DEPENDENCY_UNKNOWN: a hop needs a hop that does not exist."""


def _layering(afters):
    """The ASAP topological layering of the after relation: a hop's stage is
    0 when it needs nothing, else 1 + the largest stage of its dependencies.
    Refuses HOP_CYCLE (a cyclic after graph) and HOP_DEPENDENCY_UNKNOWN (a
    dependency on a hop that does not exist)."""
    n = len(afters)
    for i, deps in enumerate(afters):
        for dep in deps:
            if not isinstance(dep, int) or isinstance(dep, bool) or not 0 <= dep < n:
                raise HopDependencyUnknownError(
                    f"hop {i} needs hop {dep!r}, which does not exist"
                )
    WHITE, GREY, BLACK = 0, 1, 2
    color = [WHITE] * n
    stage = [0] * n

    def visit(i, stack):
        if color[i] == GREY:
            raise HopCycleError(
                "HOP_CYCLE: " + " -> ".join(str(x) for x in stack + [i])
            )
        if color[i] == BLACK:
            return stage[i]
        color[i] = GREY
        best = -1
        for dep in afters[i]:
            best = max(best, visit(dep, stack + [i]))
        stage[i] = best + 1
        color[i] = BLACK
        return stage[i]

    for i in range(n):
        visit(i, [])
    return stage


def _question_metas():
    text = QUESTIONS_MD.read_text(encoding="utf-8")
    metas = []
    for block in re.findall(r"```json\n(.*?)```", text, flags=re.DOTALL):
        meta = json.loads(block)
        if isinstance(meta, dict) and str(meta.get("id", "")).startswith("UC-Q"):
            metas.append(meta)
    return metas


# spec: ORG-CATALOGUE-R011
def test_stages_are_a_topological_layering():
    """Every question's after lists are valid dependencies into earlier hops,
    the committed stages are exactly the topological layering of that relation,
    the width is the widest stage, stage-mates run in parallel, the critical
    path is a chain of direct dependencies, and the proof obligation is bound
    to MERISTEM-RUN-R021."""
    metas = _question_metas()
    assert metas, "questions.md carries no question"
    for meta in metas:
        qid = meta["id"]
        hops = meta["hops"]
        assert meta["hop_count"] == len(hops), f"{qid}: hop_count disagrees"
        afters = [hop["after"] for hop in hops]
        for i, deps in enumerate(afters):
            assert isinstance(deps, list), f"{qid}: hop {i} declares no after list"
            assert len(set(deps)) == len(deps), f"{qid}: hop {i} needs a hop twice"
        # refuses HOP_CYCLE and HOP_DEPENDENCY_UNKNOWN on the committed graph
        stage = _layering(afters)
        by_stage = {}
        for i, s in enumerate(stage):
            by_stage.setdefault(s, []).append(i)
        recomputed = [sorted(by_stage[s]) for s in sorted(by_stage)]
        committed = [sorted(s) for s in meta["stages"]]
        assert committed == recomputed, (
            f"{qid}: the committed stages are not the topological layering of "
            f"the after relation"
        )
        flat = [i for s in meta["stages"] for i in s]
        assert sorted(flat) == list(range(len(hops))), (
            f"{qid}: the stages do not partition the hops exactly once"
        )
        assert meta["width"] == max(len(s) for s in meta["stages"]), (
            f"{qid}: the width is not the widest stage"
        )
        # hops with no ordering between them run in parallel: stage-mates
        for s in meta["stages"]:
            for a in s:
                for b in s:
                    if a != b:
                        assert b not in afters[a], (
                            f"{qid}: hops {a} and {b} share a stage but {a} needs {b}"
                        )
        # the critical path is a chain of direct dependencies
        cp = meta["critical_path"]
        assert cp, f"{qid}: no critical path"
        for x, y in itertools.pairwise(cp):
            assert 0 <= x < len(hops) and 0 <= y < len(hops), (
                f"{qid}: critical path {cp} names a hop that does not exist"
            )
            assert x in afters[y], (
                f"{qid}: critical path {cp} is not a dependency chain"
            )
        # one checkable claim, bound to the scheduling row
        po = meta["proof_obligation"]
        assert "MERISTEM-RUN-R021" in po, (
            f"{qid}: the proof obligation is not bound to MERISTEM-RUN-R021"
        )
        assert "HOP_CYCLE" in po and "HOP_DEPENDENCY_UNKNOWN" in po, (
            f"{qid}: the proof obligation does not name the refusals"
        )
        assert "same answer" in po, (
            f"{qid}: the proof obligation does not state the schedule claim"
        )


# spec: ORG-CATALOGUE-R011
def test_cycle_is_refused():
    """A cyclic after graph is refused with HOP_CYCLE and a dependency on a
    hop that does not exist with HOP_DEPENDENCY_UNKNOWN; an acyclic graph
    layers into parallel stages."""
    with pytest.raises(HopCycleError):
        _layering([[1], [0], []])
    with pytest.raises(HopCycleError):
        _layering([[2], [], [0]])
    with pytest.raises(HopCycleError):
        _layering([[1], [2], [0]])
    with pytest.raises(HopDependencyUnknownError):
        _layering([[5], [], []])
    with pytest.raises(HopDependencyUnknownError):
        _layering([[-1], [], []])
    with pytest.raises(HopDependencyUnknownError):
        _layering([[0], [], ["1"]])
    # a chain layers one hop per stage; independent roots run in parallel
    assert _layering([[], [0], [1]]) == [0, 1, 2]
    assert _layering([[], [], [0, 1]]) == [0, 0, 1]
    assert _layering([[], [0], [0, 1]]) == [0, 1, 2]
