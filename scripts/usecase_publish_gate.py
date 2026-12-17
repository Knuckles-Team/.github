"""Refuse the use-case explorer's publication when it is not honest (ORG-CATALOGUE-R015).

Before the explorer publishes, this gate renders it and checks four things:

1. Every name resolves (ORG-CATALOGUE-R009): every hop node is a universe
   entry (a connector the workspace manifest names or an engine capability
   with its real crate) or a planned entry carrying its proposed row; every
   agent is a served prompt reference ``<owner>/prompts/<name>`` whose owner
   is a connector repository or arbora — the venue ORG-CATALOGUE-R009.1
   names — or an explicitly planned row.
2. No banned phrasing appears (ORG-CATALOGUE-R010): neither "still to build"
   nor "waits on the engine property declaration" occurs in the rendered
   page or in the data it draws.
3. Every link resolves: the page's relative and repository links exist in
   the checkout, and its http(s) links answer 200.
4. The viewport checks (ORG-CATALOGUE-R014) pass: a headless browser opens
   the rendered page at 360, 768, 1440 and 3440 pixels wide and finds no
   horizontal scrolling, no text below the token meta size, no interactive
   target below the comfortable touch size and the token variables resolved.

Publication refuses on any failure: the run ends with PUBLISH_GATE_FAILED
and a non-zero exit, so the Pages workflow never uploads the artifact.

Standard library only. The browser discovery follows the fleet's
headless-Chrome pattern (no browser download); a runner without a browser
cannot certify the viewport checks and the gate refuses.

Usage: python3 scripts/usecase_publish_gate.py [--root <repo>] [--output <report.json>]
"""

from __future__ import annotations

import argparse
import glob
import html as html_mod
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import UTC, datetime
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]


def _module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# The front-door link checker is the repository's own: the gate reuses its
# link inventory and its relative-target rule instead of keeping a second one.
_front_door = _module("check_front_door", ROOT / "scripts" / "check_front_door.py")
SELF_BLOB = _front_door.SELF_BLOB
check_relative = _front_door.check_relative
extract_links = _front_door.extract_links

# The phrasing ORG-CATALOGUE-R010 bans from public text.
BANNED_PHRASING = ("still to build", "waits on the engine property declaration")

SERVED_PROMPT = re.compile(r"^([\w.-]+)/prompts/([\w.-]+)$")
ROW_ID = re.compile(r"^[A-Z][A-Z0-9]*(-[A-Z0-9]+)*-R[0-9]{3}(\.[0-9]+)*$")

# ORG-CATALOGUE-R009.1 names the two venues a served prompt comes from: a
# connector repository's prompts/ directory, and arbora's own out-of-the-box
# agents. The connector set is the catalogue universe; arbora is the platform
# repository that serves its own prompts.
PLATFORM_PROMPT_VENUE = "arbora"

# The viewports ORG-CATALOGUE-R014 names, at phone-to-ultrawide heights.
VIEWPORTS = (
    ("360x800", 360, 800),
    ("768x1024", 768, 1024),
    ("1440x900", 1440, 900),
    ("3440x1440", 3440, 1440),
)

PROBE = """<script>
(function(){
  function measure(){
    const out={errors:[]};
    try{
      const cs=getComputedStyle(document.documentElement);
      out.vars={background:cs.getPropertyValue('--background').trim(),
                foreground:cs.getPropertyValue('--foreground').trim()};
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


class GateError(RuntimeError):
    """The gate could not run (as opposed to refusing the publication)."""


def find_chrome() -> str | None:
    """The fleet's headless-Chrome discovery: installed browsers, no download."""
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


def _builder_module():
    return _module(
        "build_usecase_explorer", ROOT / "scripts" / "build_usecase_explorer.py"
    )


def _check_http(url: str, *, timeout: float = 20) -> bool:
    request = Request(
        url, headers={"User-Agent": "ORG-CATALOGUE-R015-publish-gate/1.0"}
    )
    try:
        with urlopen(request, timeout=timeout) as response:
            return response.status == 200
    except (HTTPError, URLError, OSError, ValueError):
        return False


def check_names(records: list[dict], universe: set[str], gap_rows: dict) -> list[str]:
    """Every hop node and every agent resolves (ORG-CATALOGUE-R009)."""
    findings = []
    planned_rows = {entry["row"] for entry in gap_rows.values()}
    for record in records:
        for hop in record["chain"]:
            node = hop["node"]
            planned = hop.get("planned", "")
            if node in universe:
                continue
            if planned and ROW_ID.match(planned) and planned in planned_rows:
                continue
            findings.append(
                f"{record['id']} hop {hop['n']}: the node {node!r} resolves to "
                "nothing — not a universe entry and no planned row with it "
                "(ORG-CATALOGUE-R009)"
            )
        for agent in record["agents"]:
            served = SERVED_PROMPT.match(agent)
            if served and (
                served.group(1) in universe or served.group(1) == PLATFORM_PROMPT_VENUE
            ):
                continue
            rows = [row for row in planned_rows if row in agent]
            if rows:
                continue
            findings.append(
                f"{record['id']}: the agent {agent!r} is neither a served "
                "prompt reference nor an explicitly planned row "
                "(ORG-CATALOGUE-R009)"
            )
    return findings


def check_phrasing(page_text: str, data_text: str) -> list[str]:
    """No banned phrasing in the rendered page or the data it draws."""
    findings = []
    for phrase in BANNED_PHRASING:
        for place, text in (("the page", page_text), ("the data", data_text)):
            if phrase.lower() in text.lower():
                findings.append(
                    f"the {place} holds the banned phrasing {phrase!r} "
                    "(ORG-CATALOGUE-R010)"
                )
    return findings


def check_links(root: Path, texts: dict[str, str], *, checker=_check_http) -> list[str]:
    """Every link of the rendered surface resolves."""
    findings = []
    for name, text in texts.items():
        for url in extract_links(text):
            parts = urlsplit(url)
            if url.startswith(SELF_BLOB):
                row = check_relative(root, "AGENTS.md", url[len(SELF_BLOB) :])
                if row["result"] != "passed":
                    findings.append(
                        f"{name}: the repository link {url!r} has no file in the checkout"
                    )
            elif parts.scheme in {"http", "https"}:
                if not checker(url):
                    findings.append(f"{name}: the link {url!r} did not answer 200")
            elif not parts.scheme and not parts.netloc:
                row = check_relative(root, f"site/use-cases/{name}", url)
                if row["result"] != "passed":
                    findings.append(f"{name}: the relative link {url!r} has no target")
            else:
                findings.append(
                    f"{name}: the link {url!r} carries an unsupported scheme"
                )
    return findings


def _run_probe(chrome: str, url: str, size: tuple[int, int]) -> dict:
    path = Path(unquote(urlsplit(url).path))
    text = path.read_text(encoding="utf-8")
    injected = path.with_name(path.stem + ".probe" + path.suffix)
    injected.write_text(text.replace("</body>", PROBE + "</body>"), encoding="utf-8")
    try:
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
            injected.as_uri(),
        ]
        result = subprocess.run(
            cmd, capture_output=True, text=True, timeout=120, check=False
        )
        out = result.stdout
        start = out.find('<pre id="probe">')
        if start == -1:
            raise GateError(
                f"the page carried no probe output (rc {result.returncode})"
            )
        start += len('<pre id="probe">')
        end = out.find("</pre>", start)
        payload = json.loads(html_mod.unescape(out[start:end]))
        if payload.get("errors"):
            raise GateError(str(payload["errors"]))
        return payload
    finally:
        injected.unlink(missing_ok=True)


def check_viewports(
    site_dir: Path,
    page_name: str,
    *,
    chrome: str | None = None,
    sizes=VIEWPORTS,
    meta_px: float = 12.0,
) -> list[str]:
    """The R014 layout checks at every named viewport, in a real browser."""
    findings = []
    if not sizes:
        return findings
    chrome = chrome if chrome is not None else find_chrome()
    if chrome is None:
        return [
            (
                "no headless browser is available: the viewport checks "
                "(ORG-CATALOGUE-R014) cannot run, and publication refuses on any "
                "failure (ORG-CATALOGUE-R015)"
            )
        ]
    page = site_dir / page_name
    url = page.as_uri()
    for label, width, height in sizes:
        try:
            payload = _run_probe(chrome, url, (width, height))
        except (GateError, subprocess.SubprocessError, OSError) as error:
            findings.append(f"the viewport check at {label} could not run: {error}")
            continue
        where = f"at {label}"
        if payload["scrollWidth"] > payload["innerWidth"]:
            findings.append(
                f"the page scrolls sideways {where} "
                f"({payload['scrollWidth']} > {payload['innerWidth']}, ORG-CATALOGUE-R014)"
            )
        if not payload["vars"]["background"] or not payload["vars"]["foreground"]:
            findings.append(f"the token variables do not resolve {where}")
        if payload["minFont"] is None or payload["minFont"] < meta_px - 0.5:
            findings.append(
                f"text below the token meta size {where} ({payload['minFont']}px)"
            )
        if payload["targetCount"] and payload["minTarget"] < 43.5:
            findings.append(
                f"an interactive target below the comfortable touch size {where} "
                f"({payload['minTarget']}px)"
            )
    return findings


def _meta_px(page_text: str) -> float:
    """The page's own token meta size in pixels: the floor the gate holds."""
    match = re.search(r"--text-meta:([\d.]+)rem", page_text)
    return float(match.group(1)) * 16 if match else 12.0


def run_gate(
    root: Path,
    *,
    link_checker=_check_http,
    viewport_sizes=VIEWPORTS,
    chrome: str | None = None,
) -> dict:
    """Render the explorer and run every check; return the gate report."""
    findings: list[str] = []
    catalogue = root / "catalogue"
    page_path = root / "site" / "use-cases" / "index.html"
    page_text = page_path.read_text(encoding="utf-8")
    builder = _builder_module()
    with tempfile.TemporaryDirectory() as work:
        work_dir = Path(work)
        uc_path = work_dir / "uc.json"
        records = builder.render(catalogue / "questions.md", uc_path)
        data_text = uc_path.read_text(encoding="utf-8")
        universe = builder.load_universe(catalogue / "universe.json")
        gap_rows = builder.load_gap_rows(catalogue / "gap-rows.md")
        universe_names = set(universe)
        findings += check_names(records, universe_names, gap_rows)
        findings += check_phrasing(page_text, data_text)
        findings += check_links(
            root,
            {"index.html": page_text, "uc.json": data_text},
            checker=link_checker,
        )
        site_dir = work_dir / "site"
        (site_dir / "use-cases").mkdir(parents=True)
        shutil.copyfile(page_path, site_dir / "use-cases" / "index.html")
        shutil.copyfile(uc_path, site_dir / "use-cases" / "uc.json")
        findings += check_viewports(
            site_dir,
            "use-cases/index.html",
            chrome=chrome,
            sizes=viewport_sizes,
            meta_px=_meta_px(page_text),
        )
    return {
        "checked_at": datetime.now(UTC).isoformat(),
        "questions": len(records),
        "findings": findings,
        "result": "passed" if not findings else "PUBLISH_GATE_FAILED",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    try:
        report = run_gate(args.root)
    except (OSError, ValueError, GateError) as error:
        print(f"publish-gate: {error}", file=sys.stderr)
        print("PUBLISH_GATE_FAILED", file=sys.stderr)
        return 1
    rendered = json.dumps(report, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    if report["result"] != "passed":
        for finding in report["findings"]:
            print(f"publish-gate: {finding}", file=sys.stderr)
        print("PUBLISH_GATE_FAILED", file=sys.stderr)
        return 1
    print(
        f"publish-gate: {report['questions']} questions, every name resolved, "
        "no banned phrasing, every link resolves, the viewport checks pass"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
