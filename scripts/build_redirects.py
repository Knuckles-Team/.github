"""Write the redirect pages that keep every old organization-site address working."""

from __future__ import annotations

import argparse
import html
from pathlib import Path

ORIGIN = "https://knuckles-team.github.io"

# old path under /.github/  ->  new path at the root
REDIRECTS = {
    "index.html": "/",
    "skills.html": "/contribute/",
    "build-first.html": "/contribute/",
    "spec-status.html": "/status/",
    "use-cases/index.html": "/use-cases/",
    "architecture/index.html": "/architecture/",
}

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>This page has moved</title>
<link rel="canonical" href="{target}">
<meta http-equiv="refresh" content="0; url={target}">
<meta name="robots" content="noindex">
<script>location.replace({target_js} + location.hash);</script>
</head><body>
<p>This page has moved to <a href="{target}">{target}</a>.</p>
</body></html>
"""


def build(out: Path) -> list[str]:
    written = []
    for old, new in REDIRECTS.items():
        target = ORIGIN + new
        text = PAGE.format(
            target=html.escape(target, quote=True), target_js='"' + target + '"'
        )
        path = out / old
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        written.append(old)
    (out / ".nojekyll").write_text("", encoding="utf-8")
    return written


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    args = parser.parse_args(argv)
    for name in build(args.out):
        print(name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
