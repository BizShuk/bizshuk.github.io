#!/usr/bin/env python3
"""Highlight Go <pre><code> blocks in static HTML files using Pygments.

Usage:
    python3 pkg/coding/scripts/highlight_go.py pkg/coding/language/golang.html
    python3 pkg/coding/scripts/highlight_go.py pkg/coding/hard/squarepoint/frog_jump/index.html
"""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path

from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import GoLexer

CSS_START = "/* go-syntax:start */"
CSS_END = "/* go-syntax:end */"

# Warm light palette aligned with pkg color tokens
GO_SYNTAX_CSS = f"""{CSS_START}
    .go-hl .c, .go-hl .c1, .go-hl .cm {{ color: #6e7781; font-style: italic; }} /* comment */
    .go-hl .k, .go-hl .kd, .go-hl .kn, .go-hl .kp, .go-hl .kr {{ color: #c45c26; font-weight: 600; }} /* keyword */
    .go-hl .kt {{ color: #1a5f8a; font-weight: 600; }} /* type */
    .go-hl .nf, .go-hl .fm {{ color: #0f3f5c; font-weight: 600; }} /* func name */
    .go-hl .s, .go-hl .s1, .go-hl .s2, .go-hl .sb, .go-hl .sc {{ color: #256d4f; }} /* string / rune */
    .go-hl .m, .go-hl .mi, .go-hl .mf, .go-hl .mh, .go-hl .mo {{ color: #8a5a00; }} /* number */
    .go-hl .nb, .go-hl .bp {{ color: #1a5f8a; }} /* builtin */
    .go-hl .o, .go-hl .ow {{ color: #5c6b76; }} /* operator */
    .go-hl .p {{ color: #1f2933; }} /* punctuation */
    .go-hl .kc {{ color: #c45c26; font-weight: 600; }} /* true/false/nil */
{CSS_END}"""

PRE_CODE_RE = re.compile(
    r'(<pre(?P<pre_attrs>[^>]*)><code(?P<code_attrs>[^>]*)>)(?P<body>.*?)(</code></pre>)',
    re.DOTALL,
)

FORMATTER = HtmlFormatter(nowrap=True, cssclass="go-hl")
LEXER = GoLexer()


def highlight_go_html(source: str) -> tuple[str, int]:
    """Inject Go syntax CSS and highlight all <pre><code> blocks in source."""
    count = 0

    def _replace(match: re.Match[str]) -> str:
        nonlocal count
        pre_attrs = match.group("pre_attrs")
        code_attrs = match.group("code_attrs")
        raw_body = match.group("body")

        # Skip non-Go blocks (e.g. mermaid or data-role solution placeholders)
        if 'data-role="solution-code"' in code_attrs or "mermaid" in pre_attrs:
            return match.group(0)
        if not raw_body.strip():
            return match.group(0)

        unescaped = html.unescape(raw_body)
        highlighted = highlight(unescaped, LEXER, FORMATTER).rstrip("\n")

        if "go-hl" not in pre_attrs:
            if 'class="' in pre_attrs:
                pre_attrs = re.sub(r'class="([^"]*)"', r'class="\1 go-hl"', pre_attrs, count=1)
            else:
                pre_attrs = f'{pre_attrs} class="go-hl"'

        count += 1
        return f"<pre{pre_attrs}><code{code_attrs}>{highlighted}</code></pre>"

    updated = PRE_CODE_RE.sub(_replace, source)

    # Inject or refresh CSS block inside <style>
    css_block_re = re.compile(rf"{re.escape(CSS_START)}.*?{re.escape(CSS_END)}", re.DOTALL)
    if css_block_re.search(updated):
        updated = css_block_re.sub(GO_SYNTAX_CSS, updated, count=1)
    elif "</style>" in updated:
        updated = updated.replace("</style>", f"    {GO_SYNTAX_CSS}\n  </style>", 1)

    return updated, count


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: highlight_go.py <html_file> [more_html_files...]", file=sys.stderr)
        return 1

    for arg in sys.argv[1:]:
        path = Path(arg)
        if not path.is_file():
            print(f"Skip (not found): {path}", file=sys.stderr)
            continue
        original = path.read_text(encoding="utf-8")
        updated, count = highlight_go_html(original)
        path.write_text(updated, encoding="utf-8")
        print(f"Highlighted {count} Go block(s) in {path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
