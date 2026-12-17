"""The explorer's layout and parallel-stage proof (ORG-CATALOGUE-R014).

The page is styled only from the published design tokens; it lays out from a
360-wide phone to a 3440-wide screen without horizontal scrolling or wasted
width; the hop view draws the dependency graph as parallel stages with the
critical path marked. The viewport proof drives headless Chrome over the
committed catalogue; the parallel-stage proof drives it over a fixture whose
hops declare their dependencies, so the drawing's parallelism is proven
rather than assumed (the committed catalogue chains its hops in order until
the hop graph of ORG-CATALOGUE-R011 lands). Standard library and pytest
only; the browser is discovered, never downloaded.
"""

import html as html_mod
import importlib.util
import json
import shutil
import subprocess
from pathlib import Path

import pytest

from tests.test_front_door_render import _CHROME, _meta_px

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "site" / "use-cases" / "index.html"

VIEWPORTS = (
    ("360x800", 360, 800, 1),
    ("768x1024", 768, 1024, 2),
    ("1440x900", 1440, 900, 3),
    ("3440x1440", 3440, 1440, 4),
)

PROBE = """<script>
(function(){
  function measure(){
    const out={errors:[]};
    try{
      const cs=getComputedStyle(document.documentElement);
      out.vars={background:cs.getPropertyValue('--background').trim(),
                foreground:cs.getPropertyValue('--foreground').trim(),
                meta:cs.getPropertyValue('--text-meta').trim()};
      out.scrollWidth=document.documentElement.scrollWidth;
      out.innerWidth=window.innerWidth;
      let min=Infinity;
      for(const el of document.querySelectorAll('body *')){
        const st=getComputedStyle(el);
        if(st.display==='none'||st.visibility==='hidden')continue;
        const r=el.getBoundingClientRect();
        if(!r.width&&!r.height)continue;
        const hasText=[...el.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());
        if(!hasText)continue;
        const fs=parseFloat(st.fontSize);
        if(fs<min)min=fs;
      }
      out.minFont=min===Infinity?null:min;
      let target=Infinity,count=0;
      for(const el of document.querySelectorAll('nav a,button,.chip,.uc,.back,input,select,summary')){
        const st=getComputedStyle(el);
        if(st.display==='none')continue;
        const r=el.getBoundingClientRect();
        if(!r.width&&!r.height)continue;
        count++;
        const size=Math.min(r.width,r.height);
        if(size<target)target=size;
      }
      out.minTarget=count?target:null;
      out.targetCount=count;
      const grid=document.querySelector('.grid');
      out.gridColumns=grid&&getComputedStyle(grid).display==='grid'?getComputedStyle(grid).gridTemplateColumns.split(' ').filter(Boolean).length:0;
      out.cards=document.querySelectorAll('.uc').length;
      const wrap=document.querySelector('#list .wrap');
      out.wrapWidth=wrap?wrap.getBoundingClientRect().width:0;
    }catch(e){out.errors.push(String(e));}
    const pre=document.createElement('pre');
    pre.id='probe';
    pre.textContent=JSON.stringify(out);
    document.body.appendChild(pre);
  }
  function settle(n){
    const grid=document.getElementById('grid');
    if(!grid||n>60||document.querySelectorAll('.uc').length>0||grid.textContent.includes('did not load')){measure();return}
    setTimeout(function(){settle(n+1)},16);
  }
  if(document.readyState==='loading'){addEventListener('DOMContentLoaded',function(){settle(0)})}
  else{settle(0)}
})();
</script>"""

STAGE_PROBE = """<script>
(function(){
  function measure(){
    const out={errors:[]};
    try{
      const stages=[...document.querySelectorAll('#dbody .stage')];
      out.stages=stages.map(stage=>({
        index:stage.dataset.stage,
        head:stage.querySelector('.stage-head').textContent.trim(),
        hops:[...stage.querySelectorAll('.hop')].map(hop=>({
          hop:hop.dataset.hop,
          critical:hop.dataset.critical,
          top:Math.round(hop.getBoundingClientRect().top),
          left:Math.round(hop.getBoundingClientRect().left),
          right:Math.round(hop.getBoundingClientRect().right)
        }))
      }));
      out.hopCount=document.querySelectorAll('#dbody .hop').length;
      out.criticalChip=!!document.querySelector('#dbody .crit');
      out.text=document.getElementById('dbody').textContent;
    }catch(e){out.errors.push(String(e));}
    const pre=document.createElement('pre');
    pre.id='stageprobe';
    pre.textContent=JSON.stringify(out);
    document.body.appendChild(pre);
  }
  function settle(n){
    if(n>90||document.querySelectorAll('#dbody .hop').length===6){measure();return}
    setTimeout(function(){settle(n+1)},16);
  }
  if(document.readyState==='loading'){addEventListener('DOMContentLoaded',function(){settle(0)})}
  else{settle(0)}
})();
</script>"""


def _builder():
    spec = importlib.util.spec_from_file_location(
        "build_usecase_explorer", ROOT / "scripts" / "build_usecase_explorer.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _run(chrome: str, url: str, size: tuple[int, int]) -> str:
    cmd = [
        chrome,
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        "--allow-file-access-from-files",
        "--host-resolver-rules=MAP * ~NOTFOUND",
        f"--window-size={size[0]},{size[1]}",
        "--virtual-time-budget=8000",
        "--hide-scrollbars",
        "--dump-dom",
        url,
    ]
    result = subprocess.run(
        cmd, capture_output=True, text=True, timeout=120, check=False
    )
    assert result.returncode == 0, result.stderr[-400:]
    return result.stdout


def _probe(
    path: Path, size: tuple[int, int], marker: str, probe: str, fragment: str = ""
) -> dict:
    text = path.read_text(encoding="utf-8")
    injected = path.with_name(path.stem + ".probe" + path.suffix)
    injected.write_text(text.replace("</body>", probe + "</body>"), encoding="utf-8")
    try:
        out = _run(_CHROME, injected.as_uri() + fragment, size)
        start = out.find(f'<pre id="{marker}">')
        assert start != -1, "the page carried no probe output"
        start += len(f'<pre id="{marker}">')
        end = out.find("</pre>", start)
        payload = json.loads(html_mod.unescape(out[start:end]))
        assert not payload["errors"], payload["errors"]
        return payload
    finally:
        injected.unlink(missing_ok=True)


def _serve(tmp_path: Path, questions: Path) -> Path:
    """The rendered tree the browser opens: the committed page over the data."""
    served = tmp_path / "site" / "use-cases"
    served.mkdir(parents=True)
    shutil.copyfile(PAGE, served / "index.html")
    builder = _builder()
    builder.render(questions, served / "uc.json")
    return served


# spec: ORG-CATALOGUE-R014
@pytest.mark.skipif(_CHROME is None, reason="no headless Chrome available")
def test_layout_holds_at_each_viewport(tmp_path):
    served = _serve(tmp_path, ROOT / "catalogue" / "questions.md")
    page = served / "index.html"
    for label, width, height, min_columns in VIEWPORTS:
        payload = _probe(page, (width, height), "probe", PROBE)
        where = f"the explorer at {label}"
        # No horizontal scrolling at any viewport.
        assert payload["scrollWidth"] <= payload["innerWidth"], where
        # The token block resolves on the root.
        assert payload["vars"]["background"] and payload["vars"]["foreground"], where
        # No visible text below the token meta size.
        floor = _meta_px(payload["vars"]["meta"])
        assert payload["minFont"] is not None and payload["minFont"] >= floor - 0.5, (
            where
        )
        # Interactive targets reach the comfortable touch size.
        assert payload["targetCount"] > 0 and payload["minTarget"] >= 43.5, where
        # The grid grows with the viewport instead of capping at a fixed width.
        assert payload["cards"] > 0, where
        assert payload["gridColumns"] >= min_columns, where
        if width <= 390:
            assert payload["gridColumns"] <= 2, where
        # No wasted width on the ultrawide screen: the content uses it.
        if width >= 3440:
            assert payload["wrapWidth"] >= 0.55 * payload["innerWidth"], where


# spec: ORG-CATALOGUE-R014
@pytest.mark.skipif(_CHROME is None, reason="no headless Chrome available")
def test_parallel_stages_are_drawn(tmp_path):
    """The hop view draws the dependency graph as parallel stages.

    The fixture declares a two-branch dependency (hop 4 needs hops 2 and 3),
    so stage 2 holds two parallel steps and the critical path is the left
    branch. The drawing must place the parallel steps side by side in one
    stage and mark the critical steps.
    """
    catalogue = tmp_path / "catalogue"
    catalogue.mkdir()
    hops = [
        {
            "node": "fixture-alpha",
            "class": "Thing",
            "via": "the walk starts",
            "join_state": "EXISTS",
        },
        {
            "node": "fixture-beta",
            "class": "Thing",
            "via": "the left branch",
            "join_state": "EXISTS",
            "after": [1],
        },
        {
            "node": "fixture-gamma",
            "class": "Thing",
            "via": "the right branch",
            "join_state": "EXISTS",
            "after": [1],
        },
        {
            "node": "fixture-delta",
            "class": "Thing",
            "via": "the branches meet",
            "join_state": "EXISTS",
            "after": [2, 3],
        },
        {
            "node": "fixture-alpha",
            "class": "Thing",
            "via": "the proof",
            "join_state": "EXISTS",
            "after": [4],
        },
        {
            "node": "fixture-beta",
            "class": "Thing",
            "via": "the decision",
            "join_state": "EXISTS",
            "after": [5],
        },
    ]
    question = {
        "id": "UC-Q1",
        "title": "The parallel-stage fixture",
        "role": "tester",
        "question": "A fixture question whose hops declare their dependencies.",
        "hops": hops,
        "hop_count": len(hops),
        "checks": [],
        "actions": [{"action": "decide", "approval": "the tester approves"}],
        "agents": ["arbora/prompts/tester"],
        "missing": [],
        "domains": ["security"],
    }
    (catalogue / "questions.md").write_text(
        "## UC-Q1 — The parallel-stage fixture\n\n"
        "**Role:** tester · **Domains:** security · **Hops:** 6\n\n"
        "> A fixture question whose hops declare their dependencies.\n\n"
        "```json\n" + json.dumps(question) + "\n```\n",
        encoding="utf-8",
    )
    (catalogue / "universe.json").write_text(
        json.dumps(
            {
                "entries": [
                    {"name": "fixture-alpha", "kind": "connector"},
                    {"name": "fixture-beta", "kind": "connector"},
                    {"name": "fixture-gamma", "kind": "connector"},
                    {"name": "fixture-delta", "kind": "capability"},
                ]
            }
        ),
        encoding="utf-8",
    )
    (catalogue / "gap-rows.md").write_text("", encoding="utf-8")
    served = _serve(tmp_path, catalogue / "questions.md")
    page = served / "index.html"
    # The hash route opens the detail view as soon as the data loads.
    payload = _probe(page, (1440, 900), "stageprobe", STAGE_PROBE, fragment="#uc-q1")
    # Every hop is drawn exactly once, in five stages.
    assert payload["hopCount"] == 6
    assert [stage["index"] for stage in payload["stages"]] == ["1", "2", "3", "4", "5"]
    stage_two = payload["stages"][1]
    assert [hop["hop"] for hop in stage_two["hops"]] == ["2", "3"]
    # The parallel steps sit side by side: one row, disjoint columns.
    left, right = stage_two["hops"]
    assert abs(left["top"] - right["top"]) < 5, "the parallel steps share no row"
    assert left["right"] <= right["left"] or right["right"] <= left["left"], (
        "the parallel steps do not sit side by side"
    )
    assert "2 steps run in parallel" in stage_two["head"]
    # The critical path is marked: the left branch, not the right one.
    critical = {
        hop["hop"]: hop["critical"]
        for stage in payload["stages"]
        for hop in stage["hops"]
    }
    assert critical == {
        "1": "true",
        "2": "true",
        "3": "false",
        "4": "true",
        "5": "true",
        "6": "true",
    }
    assert payload["criticalChip"]
    assert "critical path" in payload["text"]
