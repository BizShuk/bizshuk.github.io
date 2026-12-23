"""HTML page format for pkg/career-roadmap/ai/docs/: render pages and parse question pages back."""

from __future__ import annotations

import html
import re
from pathlib import Path

import markdown
import yaml

QUESTION_PAGE_RE = re.compile(
    r'<details class="frontmatter">.*?<pre><code>(?P<meta>.*?)</code></pre>\s*</details>'
    r"\s*<h1>.*?</h1>\s*(?P<body>.*?)\s*</main>",
    re.DOTALL,
)


def render_page(title: str, body_md: str, asset_root: str, frontmatter: str = "") -> str:
    """Render one page. `asset_root` is the relative path to the repo root, e.g. `../../`."""
    meta_block = ""
    if frontmatter:
        meta_block = f"""    <details class="frontmatter">
      <summary>Metadata</summary>
      <pre><code>{html.escape(frontmatter)}</code></pre>
    </details>
"""
    body = markdown.markdown(body_md, extensions=["tables", "fenced_code"])
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="referrer" content="no-referrer" />
  <title>{html.escape(title)}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&family=Montserrat:wght@400;500;600;700&family=Noto+Sans+TC:wght@400;500;700&family=Noto+Serif+TC:wght@600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="{asset_root}assets/css/article.css" />
</head>
<body>
  <main>
{meta_block}{body}
  </main>
</body>
</html>
"""


def parse_question_page(path: Path) -> tuple[dict, str]:
    """Return (frontmatter, body HTML without the <h1>) of one question page."""
    match = QUESTION_PAGE_RE.search(path.read_text(encoding="utf-8"))
    if not match:
        raise ValueError(f"{path}: missing frontmatter block, <h1> or </main>")
    return yaml.safe_load(html.unescape(match["meta"])), match["body"]
