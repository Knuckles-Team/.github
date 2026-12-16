"""The one-theme contract on the committed pages and the generator (ORG-FRONT-R018.2, ORG-FRONT-R018.3).

The scan is honest about scope: the committed ``site/spec-status.html`` is a
generator-owned snapshot the Pages workflow overwrites before every publish
(AGENTS.md forbids hand-editing it), and ``site/architecture/`` is built by
the pipelines explorer generator. Neither is a committed source. The scan
covers every committed page source plus the generator output rendered from
the fixture block, and the generator output is checked separately.
"""

import re
from pathlib import Path

from scripts.public_spec_report import render
from tests.theme_fixture import CORE_TOKENS, FIXTURE_TOKEN_BLOCK

ROOT = Path(__file__).resolve().parents[1]

# Committed page sources this lane owns.
SOURCES = (
    "site/index.html",
    "site/skills.html",
    "site/build-first.html",
    "site/use-cases/index.html",
)

MARKER_RE = re.compile(
    r"/\*arbora-design-tokens:begin\*/(.*?)/\*arbora-design-tokens:end\*/", re.DOTALL
)
HEX_RE = re.compile(
    r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{4}|[0-9a-fA-F]{3})(?![0-9a-fA-F])"
)
RGB_RE = re.compile(r"\brgba?\(|\bhsla?\(")
VAR_USE_RE = re.compile(r"var\((--[\w-]+)")
VAR_DEF_RE = re.compile(r"(--[\w-]+):")


def _contexts(text: str) -> tuple[str, str, str]:
    """The three places a colour literal could hide: style blocks, style
    attributes and script blocks."""
    styles = "\n".join(re.findall(r"<style>(.*?)</style>", text, re.DOTALL))
    attrs = "\n".join(re.findall(r'style="([^"]*)"', text))
    scripts = "\n".join(re.findall(r"<script>(.*?)</script>", text, re.DOTALL))
    return styles, attrs, scripts


def _outside_block(text: str) -> str:
    return MARKER_RE.sub("", text)


def _page_css(text: str) -> str:
    styles, attrs, scripts = _contexts(text)
    return _outside_block(styles) + "\n" + attrs + "\n" + scripts


# spec: ORG-FRONT-R018.2
def test_pages_carry_the_token_variables_and_no_raw_colour():
    for name in SOURCES:
        text = (ROOT / name).read_text(encoding="utf-8")
        block = MARKER_RE.search(text)
        assert block is not None, f"{name} holds no token block"
        assert "@knuckles-team/arbora-design-tokens" in block.group(1)
        assert ':root[data-theme="dark"]{' in block.group(1)
        assert (
            "@media (prefers-color-scheme:dark){:root:not([data-theme=light]){"
            in block.group(1)
        )
        # No raw colour literal anywhere outside the verified package block.
        css = _page_css(text)
        assert not HEX_RE.search(css), f"{name} holds a raw hex colour"
        assert not RGB_RE.search(css), f"{name} holds a raw rgb colour"
        # No remote webfont: the pages load nothing but their own bytes.
        assert "fonts.googleapis" not in text and "fonts.gstatic" not in text
        assert "@import" not in css
    # Every variable a page uses is defined by the block or by the page itself.
    for name in SOURCES:
        text = (ROOT / name).read_text(encoding="utf-8")
        defined = set(VAR_DEF_RE.findall(_outside_block(_contexts(text)[0])))
        defined |= set(VAR_DEF_RE.findall(MARKER_RE.search(text).group(1)))
        used = set(VAR_USE_RE.findall(_page_css(text)))
        dangling = used - defined
        assert not dangling, f"{name} resolves undefined variables: {sorted(dangling)}"
        # The core theme vocabulary is actually in use on every page.
        page_vars = set(VAR_USE_RE.findall(_page_css(text)))
        assert page_vars & set(CORE_TOKENS), f"{name} uses no core token"


# spec: ORG-FRONT-R018.2
def test_the_spec_status_generator_renders_from_the_token_block():
    row = {
        "repo": "arbora",
        "spec_id": "ARB-001",
        "spec_path": "specs/one/spec.md",
        "delivery": "SPECIFIED",
        "acceptance": "NOT_AUDITED",
        "requirements": [],
        "evidence": [],
        "problem": "",
    }
    page = render({"arbora": "a" * 40}, [row], token_block=FIXTURE_TOKEN_BLOCK)
    block = MARKER_RE.search(page)
    assert block is not None
    css = _page_css(page)
    assert not HEX_RE.search(css), "the generated page holds a raw hex colour"
    assert not RGB_RE.search(css), "the generated page holds a raw rgb colour"
    defined = set(VAR_DEF_RE.findall(MARKER_RE.search(page).group(1)))
    used = set(VAR_USE_RE.findall(css))
    assert not used - defined, (
        f"the generated page resolves undefined variables: {sorted(used - defined)}"
    )
    # The card pattern and the fluid width are in the generated stylesheet.
    assert "@media(max-width:760px)" in css
    assert "content: attr(data-label)" in css
    assert 'data-label="Specification"' in page


# spec: ORG-FRONT-R018.3
def test_tables_become_cards_and_the_layout_grows_with_the_viewport():
    # The skills table labels every cell so the phone cards can name it.
    skills = (ROOT / "site/skills.html").read_text(encoding="utf-8")
    assert skills.count('data-label="Stage"') == 7
    assert 'data-label="Skill"' in skills and 'data-label="Use it for"' in skills
    skills_css = _page_css(skills)
    assert "@media(max-width:760px)" in skills_css
    assert "table tr{border:1px solid var(--border)".replace(
        " ", ""
    ) in skills_css.replace(" ", "")
    assert "content:attr(data-label)" in skills_css.replace(" ", "")
    # Wide screens use the width: multi-column grids grow with the viewport.
    assert "@media(min-width:1024px)" in skills_css
    assert "@media(min-width:1500px)" in skills_css
    index_css = _page_css((ROOT / "site/index.html").read_text(encoding="utf-8"))
    assert "@media(min-width:1024px)" in index_css
    assert "@media(min-width:1500px)" in index_css
    # The use-case explorer stacks its grids on a phone and widens at 1800.
    uc = (ROOT / "site/use-cases/index.html").read_text(encoding="utf-8")
    uc_css = _page_css(uc)
    assert (
        "@media(max-width:820px){.hero{grid-template-columns:minmax(0,1fr)}}" in uc_css
    )
    assert (
        "@media(max-width:820px){.cols{grid-template-columns:minmax(0,1fr)}}" in uc_css
    )
    assert "@media(min-width:1800px){.wrap{max-width:1600px}}" in uc_css
    assert "repeat(auto-fill,minmax(min(100%,340px),1fr))" in uc_css
    # Phone controls reach the comfortable touch size.
    assert "min-height:var(--target-comfortable)" in uc_css.replace(" ", "")
    nav = _page_css((ROOT / "site/index.html").read_text(encoding="utf-8"))
    assert "min-height:var(--target-comfortable)" in nav.replace(" ", "")
    # The page never scrolls sideways on a narrow screen.
    assert "overflow-x:clip" in uc_css
