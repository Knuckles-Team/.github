"""Old organization-site addresses redirect to the front site (ORG-FRONT-R019, R020)."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from scripts.build_redirects import ORIGIN, REDIRECTS, build

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.spec("ORG-FRONT-R019")
def test_every_old_address_redirects_and_keeps_the_fragment(tmp_path: Path) -> None:
    build(tmp_path)
    for old, new in REDIRECTS.items():
        text = (tmp_path / old).read_text(encoding="utf-8")
        target = ORIGIN + new
        assert f'<meta http-equiv="refresh" content="0; url={target}">' in text
        assert f'<link rel="canonical" href="{target}">' in text
        assert f'location.replace("{target}" + location.hash)' in text
        assert f'<a href="{target}">' in text
    assert (
        REDIRECTS["use-cases/index.html"] == "/use-cases/"
        and REDIRECTS["architecture/index.html"] == "/architecture/"
    )
    assert REDIRECTS["build-first.html"] == "/build/"
    assert REDIRECTS["skills.html"] == "/skills/"


@pytest.mark.spec("ORG-FRONT-R020")
def test_no_site_pages_remain_beside_the_redirects() -> None:
    assert not (ROOT / "site/index.html").exists()
    assert not (ROOT / "scripts/public_spec_report.py").exists()
    assert not re.search(
        r"<html",
        "".join(p.read_text(errors="ignore") for p in (ROOT / "site").glob("*.html")),
    )
