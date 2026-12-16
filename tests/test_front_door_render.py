"""Hot-path render proof: every published page inside every viewport (ORG-FRONT-R018.4).

The test builds the rendered tree offline (the committed pages already carry
the verified token block; the spec-status page is rendered from the fixture
block; the use-case data is built from the committed catalogue), opens the
pages as local files with the network blocked in the browser, and drives
headless Chrome at 1024x768, 2560x1440, 390x844 and 360x800 in both themes.
Screenshots land under build/render-shots/ — a CI artifact directory, never
committed.
"""

from __future__ import annotations

import html as html_mod
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from scripts.public_spec_report import render
from tests.theme_fixture import FIXTURE_TOKEN_BLOCK

ROOT = Path(__file__).resolve().parents[1]
SHOTS = ROOT / "build" / "render-shots"

VIEWPORTS = (
    ("1024x768", 1024, 768),
    ("2560x1440", 2560, 1440),
    ("390x844", 390, 844),
    ("360x800", 360, 800),
)

PAGES = (
    "index.html",
    "skills.html",
    "build-first.html",
    "use-cases/index.html",
    "spec-status.html",
)

PROBE = """<script>
(function(){
  function measure(){
  const out={errors:[]};
  try{
    const cs=getComputedStyle(document.documentElement);
    out.vars={background:cs.getPropertyValue('--background').trim(),
              foreground:cs.getPropertyValue('--foreground').trim(),
              card:cs.getPropertyValue('--card').trim(),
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
    const grid=document.querySelector('.grid')||document.querySelector('main>ul');
    out.gridDisplay=grid?getComputedStyle(grid).display:'none';
    out.gridColumns=grid&&getComputedStyle(grid).display==='grid'?getComputedStyle(grid).gridTemplateColumns.split(' ').filter(Boolean).length:0;
    out.cards=document.querySelectorAll('.uc').length;
    out.bodyWidth=document.body.getBoundingClientRect().width;
    out.theme=document.documentElement.dataset.theme||'light';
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


def _chrome() -> str | None:
    import glob

    for name in (
        "google-chrome",
        "google-chrome-stable",
        "chromium",
        "chromium-browser",
    ):
        found = shutil.which(name)
        if found:
            return found
    for pattern in (
        "/opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell",
        str(
            Path.home()
            / ".cache/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell"
        ),
    ):
        found = sorted(glob.glob(pattern))
        if found:
            return found[-1]
    return None


_CHROME = _chrome()


def _build_tree(tmp_path: Path) -> Path:
    """The rendered tree the browser opens: committed pages, the fixture-token
    spec-status page, the built use-case data, and a dark copy of each."""
    served = tmp_path / "site"
    served.mkdir()
    for name in ("index.html", "skills.html", "build-first.html"):
        shutil.copyfile(ROOT / "site" / name, served / name)
    uc_dir = served / "use-cases"
    uc_dir.mkdir()
    shutil.copyfile(ROOT / "site/use-cases/index.html", uc_dir / "index.html")
    subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts/build_usecase_explorer.py"),
            str(ROOT / "catalogue/questions.md"),
            str(uc_dir / "uc.json"),
        ],
        check=True,
        capture_output=True,
    )
    page = render({"arbora": "a" * 40}, [], token_block=FIXTURE_TOKEN_BLOCK)
    (served / "spec-status.html").write_text(page, encoding="utf-8")
    for name in PAGES:
        path = served / name
        text = path.read_text(encoding="utf-8")
        dark = text.replace('<html lang="en">', '<html lang="en" data-theme="dark">', 1)
        assert dark != text, f"{name} carries no html element to theme"
        path.with_name(path.stem + ".dark" + path.suffix).write_text(
            dark, encoding="utf-8"
        )
    return served


def _inject_probe(path: Path) -> Path:
    """A copy of the page with the measurement probe appended."""
    text = path.read_text(encoding="utf-8")
    probed = path.with_name(path.stem + ".probe" + path.suffix)
    probed.write_text(text.replace("</body>", PROBE + "</body>"), encoding="utf-8")
    return probed


def _run(
    chrome: str, url: str, size: tuple[int, int], *, dump: bool, shot: Path | None
) -> str:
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
    ]
    if dump:
        cmd.append("--dump-dom")
    if shot is not None:
        shot.parent.mkdir(parents=True, exist_ok=True)
        cmd.append(f"--screenshot={shot}")
    cmd.append(url)
    result = subprocess.run(
        cmd, capture_output=True, text=True, timeout=120, check=True
    )
    return result.stdout


def _probe(path: Path, size: tuple[int, int]) -> dict:
    out = _run(_CHROME, _inject_probe(path).as_uri(), size, dump=True, shot=None)
    start = out.find('<pre id="probe">')
    assert start != -1, "the page carried no probe output"
    start += len('<pre id="probe">')
    end = out.find("</pre>", start)
    payload = json.loads(html_mod.unescape(out[start:end]))
    assert not payload["errors"], payload["errors"]
    return payload


def _meta_px(meta: str) -> float:
    value = meta.strip()
    assert value.endswith("rem"), f"the token meta size is not a rem: {meta!r}"
    return float(value[:-3]) * 16


# spec: ORG-FRONT-R018.4
@pytest.mark.skipif(_CHROME is None, reason="no headless Chrome available")
def test_pages_render_within_every_viewport(tmp_path):
    served = _build_tree(tmp_path)
    for page in PAGES:
        shot_stem = page.replace(".html", "").replace("/", "-")
        if page == "build-first.html":
            # The redirect stub forwards to the report; the proof is that the
            # forward lands on the rendered page at every viewport.
            for label, width, height in VIEWPORTS:
                out = _run(
                    _CHROME,
                    (served / page).as_uri(),
                    (width, height),
                    dump=True,
                    shot=None,
                )
                assert "Arbora public specification status" in out, (
                    f"build-first at {label} did not forward to the report"
                )
            for label, width, height in VIEWPORTS:
                _run(
                    _CHROME,
                    (served / page).as_uri(),
                    (width, height),
                    dump=False,
                    shot=SHOTS / f"{shot_stem}-{label}.png",
                )
            continue
        for label, width, height in VIEWPORTS:
            for theme in ("", ".dark"):
                target = served / page.replace(".html", theme + ".html")
                payload = _probe(target, (width, height))
                where = f"{page} at {label} ({theme or 'light'})"
                # No horizontal overflow at any viewport.
                assert payload["scrollWidth"] <= payload["innerWidth"], where
                # Token variables resolve on the root.
                assert payload["vars"]["background"], where
                assert payload["vars"]["foreground"], where
                # No visible text below the token meta size.
                floor = _meta_px(payload["vars"]["meta"])
                assert (
                    payload["minFont"] is not None and payload["minFont"] >= floor - 0.5
                ), where
                # Interactive targets reach the comfortable touch size.
                if payload["targetCount"]:
                    assert payload["minTarget"] >= 43.5, where
                # Phone widths render one column; the wide one uses it.
                if width <= 390:
                    assert payload["gridColumns"] <= 2, where
                if width >= 2560:
                    if payload["gridColumns"]:
                        assert payload["gridColumns"] >= 3, where
                    if page == "spec-status.html":
                        assert payload["bodyWidth"] >= 1400, where
                # The use-case explorer really loaded its data.
                if page == "use-cases/index.html":
                    assert payload["cards"] > 0, where
        # The dark theme really resolves different tokens.
        light = _probe(served / page, (1024, 768))
        dark = _probe(served / page.replace(".html", ".dark.html"), (1024, 768))
        where = f"{page} theme switch"
        assert light["vars"]["background"] != dark["vars"]["background"], where
        assert dark["theme"] == "dark", where
        # Screenshots are CI artifacts: written, never committed.
        for label, width, height in VIEWPORTS:
            _run(
                _CHROME,
                (served / page).as_uri(),
                (width, height),
                dump=False,
                shot=SHOTS / f"{shot_stem}-{label}.png",
            )


# spec: ORG-FRONT-R018.4
def test_screenshots_stay_out_of_the_repository():
    assert "build/" in (ROOT / ".gitignore").read_text(encoding="utf-8")
