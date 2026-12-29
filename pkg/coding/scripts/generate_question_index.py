#!/usr/bin/env python3
"""Generate and refresh self-contained index.html for each question under pkg/coding/<level>/<tag>/<question>/."""

from __future__ import annotations

import glob
import html
import json
import re
from pathlib import Path

import markdown
import yaml
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import GoLexer, TextLexer

from ds_algo_catalog import (
    ALGO_DOMAIN_CATALOG,
    DS_CATALOG,
    GENERAL_ALGOS,
    get_algo_href,
    get_ds_href,
)
from sig_parser import extract_signatures, extract_signatures_from_go_files

CODING_ROOT = Path(__file__).resolve().parent.parent
LEVELS = ("easy", "medium", "hard")

MERMAID_RE = re.compile(r"```mermaid\s*\n(.*?)```", re.DOTALL)
SVG_RE = re.compile(r"<svg\b[^>]*>.*?</svg>", re.DOTALL | re.IGNORECASE)
FENCED_CODE_RE = re.compile(r"```([^\n`]*)\n(.*?)```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`([^`\n]+)`")
DISPLAY_MATH_RE = re.compile(r"\$\$(.+?)\$\$", re.DOTALL)
INLINE_MATH_RE = re.compile(r"(?<!\$)\$(?!\$)(.+?)(?<!\$)\$(?!\$)")
README_LINK_RE = re.compile(r'href="([^"]*?)README\.md(#[^"]*)?"')


def parse_frontmatter(text: str) -> tuple[dict, str]:
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            raw_fm = text[3:end].strip()
            body = text[end + 4 :].lstrip("\n")
            data = yaml.safe_load(raw_fm) or {}
            if isinstance(data, dict):
                return data, body
    return {}, text


def extract_title(body: str, fallback: str) -> tuple[str, str]:
    lines = body.splitlines()
    for idx, line in enumerate(lines):
        if line.startswith("# "):
            title = line[2:].strip()
            remaining = "\n".join(lines[:idx] + lines[idx + 1 :]).lstrip("\n")
            return title, remaining
    return fallback.replace("_", " ").title(), body


def render_markdown_with_assets(body: str) -> tuple[str, bool, bool]:
    placeholders: dict[str, str] = {}
    counter = 0
    has_mermaid = False
    has_math = False

    def stash(html_fragment: str) -> str:
        nonlocal counter
        key = f"@@PLACEHOLDER_{counter}@@"
        counter += 1
        placeholders[key] = html_fragment
        return key

    # 1. Extract mermaid blocks before markdown touches them.
    def repl_mermaid(match: re.Match[str]) -> str:
        nonlocal has_mermaid
        has_mermaid = True
        diagram = match.group(1).strip("\n")
        return stash(f'<div class="mermaid-wrap"><pre class="mermaid">{html.escape(diagram)}</pre></div>')

    text = MERMAID_RE.sub(repl_mermaid, body)

    # 1b. Extract inline SVG blocks before markdown/math touches them.
    def repl_svg(match: re.Match[str]) -> str:
        return stash(f'<div class="svg-wrap">{match.group(0)}</div>')

    text = SVG_RE.sub(repl_svg, text)

    # 2. Protect fenced code blocks so math regex never touches code.
    code_stash: dict[str, str] = {}

    def stash_code(match: re.Match[str]) -> str:
        nonlocal counter
        key = f"@@CODE_BLOCK_{counter}@@"
        counter += 1
        code_stash[key] = match.group(0)
        return key

    text = FENCED_CODE_RE.sub(stash_code, text)

    def stash_inline_code(match: re.Match[str]) -> str:
        nonlocal counter
        key = f"@@INLINE_CODE_{counter}@@"
        counter += 1
        code_stash[key] = match.group(0)
        return key

    text = INLINE_CODE_RE.sub(stash_inline_code, text)

    # 3. Protect display and inline math from markdown emphasis/underscore mangling.
    def repl_display_math(match: re.Match[str]) -> str:
        nonlocal has_math
        has_math = True
        return stash(f'<div class="math-display">$${html.escape(match.group(1).strip())}$$</div>')

    def repl_inline_math(match: re.Match[str]) -> str:
        nonlocal has_math
        has_math = True
        return stash(f'<span class="math-inline">${html.escape(match.group(1))}$</span>')

    text = DISPLAY_MATH_RE.sub(repl_display_math, text)
    text = INLINE_MATH_RE.sub(repl_inline_math, text)

    # Restore code blocks for markdown rendering.
    for key, raw in code_stash.items():
        text = text.replace(key, raw)

    md = markdown.Markdown(
        extensions=["fenced_code", "tables", "sane_lists", "codehilite"],
        extension_configs={
            "codehilite": {
                "css_class": "highlight",
                "guess_lang": False,
            }
        },
    )
    rendered = md.convert(text)

    for key, fragment in placeholders.items():
        rendered = rendered.replace(f"<p>{key}</p>", fragment)
        rendered = rendered.replace(key, fragment)

    # Rewrite relative README.md links to index.html for browser navigation.
    rendered = README_LINK_RE.sub(
        lambda m: f'href="{m.group(1)}index.html{m.group(2) or ""}"',
        rendered,
    )

    return rendered, has_mermaid, has_math


def sort_go_files(files: list[Path]) -> list[Path]:
    def key(p: Path) -> tuple[int, str]:
        name = p.name
        if name == "main.go":
            return (1, name)
        if name.startswith("example"):
            return (2, name)
        if name.endswith("_test.go"):
            return (3, name)
        return (0, name)

    return sorted(files, key=key)


def render_go_tabs(
    go_files: list[Path],
    prefix: str = "file",
    heading: str = "Go Implementation &amp; Tests",
) -> str:
    if not go_files:
        return ""

    formatter = HtmlFormatter(cssclass="highlight", linenos=False)
    tabs_html = []
    panels_html = []
    for idx, path in enumerate(go_files):
        active = " active" if idx == 0 else ""
        src = path.read_text(encoding="utf-8")
        try:
            highlighted = highlight(src, GoLexer(), formatter)
        except Exception:
            highlighted = highlight(src, TextLexer(), formatter)

        pid = f"{prefix}-{idx}"
        fname = html.escape(path.name)
        tabs_html.append(
            f'<button type="button" class="code-tab{active}" data-tab="{pid}">{fname}</button>'
        )
        panels_html.append(
            f'<div class="code-panel{active}" id="{pid}">'
            f'<div class="code-toolbar">'
            f'<span class="code-filename">{fname}</span>'
            f'<button type="button" class="copy-btn" data-copy-target="{pid}">Copy</button>'
            f"</div>"
            f'<div class="code-body">{highlighted}</div>'
            f"</div>"
        )

    h2 = f"<h2>{heading}</h2>" if heading else ""
    return (
        '<section class="source-section">'
        f"{h2}"
        f'<div class="code-tabs">{"".join(tabs_html)}</div>'
        f'<div class="code-panels">{"".join(panels_html)}</div>'
        "</section>"
    )


def build_badges(fm: dict, level: str, tag: str) -> str:
    badges = []
    lvl = str(fm.get("level") or level).lower()
    badges.append(f'<span class="badge badge-level badge-{html.escape(lvl)}">{html.escape(lvl.upper())}</span>')

    if fm.get("number"):
        badges.append(f'<span class="badge badge-num">{html.escape(str(fm["number"]))}</span>')

    if fm.get("platform"):
        badges.append(f'<span class="badge badge-meta">{html.escape(str(fm["platform"]))}</span>')

    company = fm.get("company")
    if company:
        badges.append(f'<span class="badge badge-company">{html.escape(str(company))}</span>')
    elif tag not in ("leetcode", "hackerrank", "general"):
        badges.append(f'<span class="badge badge-company">{html.escape(tag)}</span>')

    return "".join(badges)


def build_complexity_bar(fm: dict) -> str:
    tc = fm.get("time_complexity")
    sc = fm.get("space_complexity")
    if not tc and not sc:
        return ""
    items = []
    if tc:
        items.append(f'<div class="cx-item"><span class="cx-label">Time</span><code>{html.escape(str(tc))}</code></div>')
    if sc:
        items.append(f'<div class="cx-item"><span class="cx-label">Space</span><code>{html.escape(str(sc))}</code></div>')
    return f'<div class="complexity-bar">{"".join(items)}</div>'


PYGMENTS_CSS = HtmlFormatter(style="default").get_style_defs(".highlight")

SHARED_HEADER_CSS = """    .q-header {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      flex-wrap: wrap;
      gap: 0.5rem 1rem;
      margin-bottom: 0.7rem;
    }
    .q-header h1 {
      margin: 0;
      font-size: 1.65rem;
      font-weight: 700;
      line-height: 1.25;
    }
    .breadcrumb {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 0.4rem;
      color: var(--muted);
      font-size: 0.88rem;
      font-weight: 500;
    }
    .breadcrumb span.sep { color: #b0b8c0; }
    .breadcrumb strong { color: var(--ink); font-weight: 600; }
    .nav-links {
      display: flex;
      gap: 0.55rem;
      flex-wrap: wrap;
      align-items: center;
    }
    .pill-link {
      padding: 0.25rem 0.65rem;
      border: 1px solid var(--line);
      border-radius: 999px;
      background: #faf8f3;
      font-size: 0.82rem;
    }
    .pill-link:hover { background: var(--header); text-decoration: none; }
    .q-meta {
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 0.55rem 1rem;
      padding-bottom: 0.9rem;
      border-bottom: 1px solid var(--line);
      margin-bottom: 1.25rem;
    }"""

CODE_TAB_JS = """
  <script>
    document.querySelectorAll('.code-tab').forEach((btn) => {
      btn.addEventListener('click', () => {
        const scope = btn.closest('.source-section') || document;
        const target = btn.getAttribute('data-tab');
        scope.querySelectorAll('.code-tab').forEach((b) => b.classList.remove('active'));
        scope.querySelectorAll('.code-panel').forEach((p) => p.classList.remove('active'));
        btn.classList.add('active');
        const panel = document.getElementById(target);
        if (panel) panel.classList.add('active');
      });
    });

    document.querySelectorAll('.copy-btn').forEach((btn) => {
      btn.addEventListener('click', async () => {
        const id = btn.getAttribute('data-copy-target');
        const panel = document.getElementById(id);
        const pre = panel ? panel.querySelector('pre') : null;
        if (!pre) return;
        try {
          await navigator.clipboard.writeText(pre.innerText);
          const orig = btn.textContent;
          btn.textContent = 'Copied!';
          setTimeout(() => { btn.textContent = orig; }, 1400);
        } catch (_) {}
      });
    });
  </script>"""


def render_sig_studio(sigs: list[dict]) -> tuple[str, str]:
    if not sigs:
        return "", ""
    func_select = ""
    if len(sigs) > 1:
        opts = "".join(
            f'<option value="{idx}">{html.escape(s["name"])}</option>'
            for idx, s in enumerate(sigs)
        )
        func_select = f'<select class="sig-func-select" id="sig-func-select" aria-label="Select function">{opts}</select>'

    studio_html = f"""<section class="sig-studio" id="sig-studio">
      <div class="sig-header">
        <div class="sig-title-row">
          <strong>Function &amp; Parameters</strong>
          {func_select}
        </div>
        <div class="lang-pills" id="lang-pills">
          <button type="button" class="lang-pill on" data-lang="go">Go</button>
          <button type="button" class="lang-pill" data-lang="python">Python</button>
          <button type="button" class="lang-pill" data-lang="js">JS</button>
          <button type="button" class="lang-pill" data-lang="java">Java</button>
        </div>
      </div>

      <div class="func-field">
        <div class="field-toolbar">
          <span class="field-label">Function</span>
          <div class="field-actions">
            <button type="button" class="copy-btn" id="reset-func-btn">Reset</button>
            <button type="button" class="copy-btn" id="copy-func-btn">Copy</button>
          </div>
        </div>
        <textarea id="func-editor" rows="25" spellcheck="false"></textarea>
      </div>

      <div class="io-grid">
        <label class="io-field">
          <span class="field-label">Input</span>
          <textarea id="io-input" rows="2" spellcheck="false"></textarea>
        </label>
        <label class="io-field">
          <span class="field-label">Output</span>
          <textarea id="io-output" rows="2" spellcheck="false" placeholder="Expected output"></textarea>
        </label>
      </div>
    </section>"""

    sigs_json = json.dumps(sigs, ensure_ascii=False)
    studio_js = f"""
  <script>
    (function() {{
      const SIGS = {sigs_json};
      let lang = 'go';
      let funcIdx = 0;
      const codeDrafts = {{}};

      const langPills = document.getElementById('lang-pills');
      const funcSel = document.getElementById('sig-func-select');
      const funcEditor = document.getElementById('func-editor');
      const ioInput = document.getElementById('io-input');
      const copyFuncBtn = document.getElementById('copy-func-btn');
      const resetFuncBtn = document.getElementById('reset-func-btn');

      function toSnake(s) {{
        return s.replace(/([a-z0-9])([A-Z])/g, '$1_$2').toLowerCase();
      }}
      function toCamel(s) {{
        return s ? s[0].toLowerCase() + s.slice(1) : s;
      }}
      function paramNameForLang(p) {{
        if (lang === 'python') return toSnake(p.name);
        if (lang === 'js' || lang === 'java') return toCamel(p.name);
        return p.name;
      }}
      function defaultStub(sig, l) {{
        const header = sig.signatures[l] || sig.signatures.go;
        const typePrefix = (sig.typeDefs && sig.typeDefs[l]) ? `${{sig.typeDefs[l]}}\\n\\n` : '';
        if (l === 'python') return `${{typePrefix}}${{header}}\\n    pass`;
        if (l === 'go') return `${{typePrefix}}${{header}} {{\\n\\t\\n}}`;
        if (l === 'js') return `${{typePrefix}}${{header}} {{\\n  \\n}}`;
        return `${{typePrefix}}${{header}} {{\\n    \\n}}`;
      }}

      function renderStudio() {{
        const sig = SIGS[funcIdx];
        const key = funcIdx + ':' + lang;
        funcEditor.value = codeDrafts[key] ?? defaultStub(sig, lang);
        ioInput.placeholder = sig.params.length
          ? sig.params.map((p) => `${{paramNameForLang(p)}} = ${{(p.placeholders && p.placeholders[lang]) || p.placeholder}}`).join(', ')
          : 'No parameters';
      }}

      funcEditor.addEventListener('input', () => {{
        codeDrafts[funcIdx + ':' + lang] = funcEditor.value;
      }});

      langPills.addEventListener('click', (e) => {{
        const btn = e.target.closest('button[data-lang]');
        if (!btn) return;
        lang = btn.dataset.lang;
        langPills.querySelectorAll('button').forEach((b) => b.classList.toggle('on', b === btn));
        renderStudio();
      }});

      if (funcSel) {{
        funcSel.addEventListener('change', () => {{
          funcIdx = Number(funcSel.value) || 0;
          renderStudio();
        }});
      }}

      resetFuncBtn.addEventListener('click', () => {{
        delete codeDrafts[funcIdx + ':' + lang];
        renderStudio();
      }});

      copyFuncBtn.addEventListener('click', async () => {{
        try {{
          await navigator.clipboard.writeText(funcEditor.value);
          const orig = copyFuncBtn.textContent;
          copyFuncBtn.textContent = 'Copied!';
          setTimeout(() => {{ copyFuncBtn.textContent = orig; }}, 1400);
        }} catch (_) {{}}
      }});

      renderStudio();
    }})();
  </script>"""
    return studio_html, studio_js


H2_SPLIT_RE = re.compile(r"(<h2\b[^>]*>.*?</h2>)", re.DOTALL)
H1_RE = re.compile(r"<h1\b[^>]*>(.*?)</h1>", re.DOTALL)
BADGE_LEVEL_RE = re.compile(r'<span class="badge[^"]*badge-level[^"]*">(.*?)</span>', re.DOTALL)
BADGE_NUM_RE = re.compile(r'<span class="badge[^"]*badge-num[^"]*">(.*?)</span>', re.DOTALL)
BADGE_META_RE = re.compile(r'<span class="badge[^"]*badge-meta[^"]*">(.*?)</span>', re.DOTALL)
BADGE_COMPANY_RE = re.compile(r'<span class="badge[^"]*badge-company[^"]*">(.*?)</span>', re.DOTALL)
CX_TIME_RE = re.compile(r'<span class="cx-label">Time</span>\s*<code>(.*?)</code>', re.DOTALL)
CX_SPACE_RE = re.compile(r'<span class="cx-label">Space</span>\s*<code>(.*?)</code>', re.DOTALL)
ARTICLE_RE = re.compile(r"<article\b[^>]*>(.*?)</article>", re.DOTALL)
SIG_STUDIO_RE = re.compile(r'<section class="sig-studio"[^>]*>.*?</section>', re.DOTALL)
MNEMONIC_SEC_RE = re.compile(r'<section class="mnemonic-section"[^>]*>(.*?)</section>', re.DOTALL)
SIGS_JSON_RE = re.compile(r"const SIGS = (\[.*?\]);", re.DOTALL)
HTML_SIG_BLOCK_RE = re.compile(
    r'(?:<h3\b[^>]*>\s*Signature\s*</h3>\s*)?(?:<div class="highlight"><pre>|<pre><code[^>]*>)(.*?)(?:</pre></div>|</code></pre>)',
    re.DOTALL,
)


def _strip_tags(fragment: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", fragment)).strip()


def parse_question_html(qdir: Path, html_text: str, level: str, tag: str, question_slug: str) -> dict:
    h1_m = H1_RE.search(html_text)
    title = _strip_tags(h1_m.group(1)) if h1_m else question_slug.replace("_", " ").title()

    fm: dict[str, str] = {}
    if m := BADGE_LEVEL_RE.search(html_text):
        fm["level"] = _strip_tags(m.group(1)).lower()
    if m := BADGE_NUM_RE.search(html_text):
        fm["number"] = _strip_tags(m.group(1))
    if m := BADGE_META_RE.search(html_text):
        fm["platform"] = _strip_tags(m.group(1))
    if m := BADGE_COMPANY_RE.search(html_text):
        fm["company"] = _strip_tags(m.group(1))
    if m := CX_TIME_RE.search(html_text):
        fm["time_complexity"] = _strip_tags(m.group(1))
    if m := CX_SPACE_RE.search(html_text):
        fm["space_complexity"] = _strip_tags(m.group(1))

    art_m = ARTICLE_RE.search(html_text)
    article_html = art_m.group(1).strip() if art_m else ""
    article_html = SIG_STUDIO_RE.sub("", article_html)
    article_html = MNEMONIC_SEC_RE.sub(r"\1", article_html)

    sigs: list[dict] = []
    for sig_m in HTML_SIG_BLOCK_RE.finditer(article_html):
        code_text = _strip_tags(sig_m.group(1))
        if "func " in code_text:
            sigs = extract_signatures(f"```go\n{code_text}\n```", qdir)
            if sigs:
                article_html = article_html[: sig_m.start()] + article_html[sig_m.end() :]
                break

    if not sigs:
        if sigs_m := SIGS_JSON_RE.search(html_text):
            try:
                loaded = json.loads(sigs_m.group(1))
                if isinstance(loaded, list):
                    sigs = loaded
            except json.JSONDecodeError:
                sigs = []

    if not sigs:
        sigs = extract_signatures_from_go_files(qdir)

    has_mermaid = 'class="mermaid"' in article_html
    no_code = re.sub(r"<(?:pre|code)\b[^>]*>.*?</(?:pre|code)>", " ", article_html, flags=re.DOTALL)
    has_math = (
        'class="math-inline"' in article_html
        or 'class="math-display"' in article_html
        or bool(DISPLAY_MATH_RE.search(no_code))
        or bool(INLINE_MATH_RE.search(no_code))
    )

    return {
        "title": title,
        "fm": fm,
        "article_html": article_html,
        "sigs": sigs,
        "has_mermaid": has_mermaid,
        "has_math": has_math,
    }


def _section_rank(h2_html: str) -> int:
    title = re.sub(r"<[^>]+>", "", h2_html).strip().lower()
    if title.startswith("problem") or title in ("description", "overview"):
        return 0
    if "解題口訣" in title or "口訣" in title or "mnemonic" in title:
        return 1
    if "data structure" in title:
        return 2
    if "solving direction" in title or "approach" in title or "algorithm" in title:
        return 3
    if "sub-problem" in title or "sub problem" in title:
        return 4
    if "edge case" in title:
        return 6
    if "related" in title:
        return 7
    return 5


def order_sections_and_insert_studio(rendered_md: str, sig_studio_html: str) -> str:
    parts = H2_SPLIT_RE.split(rendered_md)
    intro = parts[0]
    sections: list[tuple[int, int, str]] = []
    for idx in range(1, len(parts), 2):
        h2_tag = parts[idx]
        body_part = parts[idx + 1] if idx + 1 < len(parts) else ""
        sections.append((_section_rank(h2_tag), idx, h2_tag + body_part))

    if not sections:
        return intro + sig_studio_html

    sections.sort(key=lambda item: (item[0], item[1]))
    out = [intro]
    inserted = False
    for rank, _, sec_html in sections:
        if not inserted and rank >= 2:
            out.append(sig_studio_html)
            inserted = True
        if rank == 1:
            sec_html = f'<section class="mnemonic-section">{sec_html}</section>'
        out.append(sec_html)
    if not inserted:
        out.append(sig_studio_html)
    return "".join(out)


def build_html(qdir: Path) -> tuple[str, dict]:
    rel_parts = qdir.relative_to(CODING_ROOT).parts  # (level, tag, question)
    level, tag, question_slug = rel_parts

    existing_html = (qdir / "index.html").read_text(encoding="utf-8")
    parsed = parse_question_html(qdir, existing_html, level, tag, question_slug)
    title = parsed["title"]
    fm = parsed["fm"]
    article_html = parsed["article_html"]
    sigs = parsed["sigs"]
    has_mermaid = parsed["has_mermaid"]
    has_math = parsed["has_math"]

    sig_studio_html, sig_studio_js = render_sig_studio(sigs)
    article_html = order_sections_and_insert_studio(article_html, sig_studio_html)

    go_files = sort_go_files([p for p in qdir.iterdir() if p.is_file() and p.suffix == ".go"])
    go_section = render_go_tabs(go_files)

    badges_html = build_badges(fm, level, tag)
    complexity_html = build_complexity_bar(fm)

    katex_head = ""
    katex_script = ""
    if has_math:
        katex_head = (
            '  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" crossorigin="anonymous" />\n'
        )
        katex_script = """
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js" crossorigin="anonymous"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js" crossorigin="anonymous"
    onload="renderMathInElement(document.getElementById('readme-content'), {delimiters:[{left:'$$',right:'$$',display:true},{left:'$',right:'$',display:false}],throwOnError:false});"></script>"""

    mermaid_script = ""
    if has_mermaid:
        mermaid_script = """
  <script type="module">
    import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs';
    mermaid.initialize({ startOnLoad: true, theme: 'neutral' });
  </script>"""

    rendered_html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="referrer" content="no-referrer" />
  <title>{html.escape(title)} — Coding Practice</title>
  <link rel="icon" type="image/jpeg" href="../../../../assets/images/profile/shuk-profile.jpg" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&family=Montserrat:wght@400;500;600;700&family=Noto+Sans+TC:wght@400;500;700&family=Noto+Serif+TC:wght@600;700&display=swap" rel="stylesheet" />
{katex_head}  <link rel="stylesheet" href="../../../../../assets/css/coding-question.css" />
  <link rel="stylesheet" href="../../../../../assets/css/golang-syntax.css" />
</head>
<body>
  <main>
    <header class="q-header">
      <h1>{html.escape(title)}</h1>
      <nav class="breadcrumb" aria-label="Breadcrumb">
        <a href="/index.html">Portfolio</a>
        <span class="sep">/</span>
        <a href="../../../index.html">coding</a>
        <span class="sep">/</span>
        <a href="../../index.html">{html.escape(level)}</a>
        <span class="sep">/</span>
        <span>{html.escape(tag)}</span>
        <span class="sep">/</span>
        <strong>{html.escape(question_slug)}</strong>
      </nav>
    </header>

    <div class="q-meta">
      <div class="badges">{badges_html}</div>
      {complexity_html}
    </div>

    <article id="readme-content">
      {article_html}
    </article>

    {go_section}
  </main>

  <script>
    document.querySelectorAll('.code-tab').forEach((btn) => {{
      btn.addEventListener('click', () => {{
        const target = btn.getAttribute('data-tab');
        document.querySelectorAll('.code-tab').forEach((b) => b.classList.remove('active'));
        document.querySelectorAll('.code-panel').forEach((p) => p.classList.remove('active'));
        btn.classList.add('active');
        const panel = document.getElementById(target);
        if (panel) panel.classList.add('active');
      }});
    }});

    document.querySelectorAll('.copy-btn').forEach((btn) => {{
      btn.addEventListener('click', async () => {{
        const id = btn.getAttribute('data-copy-target');
        const panel = document.getElementById(id);
        const pre = panel ? panel.querySelector('pre') : null;
        if (!pre) return;
        try {{
          await navigator.clipboard.writeText(pre.innerText);
          const orig = btn.textContent;
          btn.textContent = 'Copied!';
          setTimeout(() => {{ btn.textContent = orig; }}, 1400);
        }} catch (_) {{}}
      }});
    }});
  </script>{sig_studio_js}{katex_script}{mermaid_script}
  <script src="../../../../../assets/js/textarea-tab.js" defer></script>
</body>
</html>
"""
    return rendered_html, parsed


DS_RULES = [
    ("Heap / Priority Queue", r"\b(heap|min-?heap|max-?heap|priority\s*queue|priorityqueue)\b"),
    ("Trie", r"\b(trie|binarytrie|prefix\s*tree)\b"),
    ("Union-Find (DSU)", r"\b(union[-\s]?find|disjoint\s*set|dsu)\b"),
    ("Binary Tree / BST", r"\b(binary\s*tree|bst|treenode|binary\s*search\s*tree|lca)\b"),
    ("Linked List", r"\b(linked\s*list|listnode|doubly\s*linked|dnode)\b"),
    ("Stack", r"\b(stack|monotonic\s*stack)\b"),
    ("Queue / Deque", r"\b(queue|deque|monotonic\s*queue|fifo)\b"),
    ("Graph", r"\b(graph|adjacency|dag|directed\s*graph|undirected\s*graph|topological|dijkstra|bellman|kruskal|prim|tarjan|scc|max[-\s]?flow)\b"),
    ("Matrix / Grid", r"\b(matrix|grid|2d\s*grid|board|plateau)\b"),
    ("Hash Map / Set", r"\b(hash\s*map|hashmap|hash\s*set|hash\s*table|frequency\s*map|visited\s*set|map\[|hash\s*index|complement\s*index)\b"),
    ("Interval", r"\b(interval|intervals)\b"),
    ("Bitmask", r"\b(bitmask|xor|bitwise)\b"),
    ("String", r"\b(string|substring|palindrome|palindromic|anagram|parenthes[ei]s)\b"),
    ("Array / Slice", r"\b(array|slice|subarray|nums|sequence|dp\s*table|table)\b"),
]

ALGO_RULES = [
    ("Topological Sort", r"\b(topological|kahn)\b"),
    ("Shortest Path", r"\b(dijkstra|bellman[-\s]?ford|shortest\s*path|shortest\s*reach)\b"),
    ("MST", r"\b(kruskal|prim|spanning\s*tree|spanning\s*forest)\b"),
    ("Max Flow", r"\b(max[-\s]?flow|edmonds[-\s]?karp|ford[-\s]?fulkerson|dinic)\b"),
    ("SCC", r"\b(tarjan|strongly\s*connected)\b"),
    ("BFS", r"\b(bfs|breadth[-\s]?first|level[-\s]?order|multi[-\s]?source)\b"),
    ("DFS", r"\b(dfs|depth[-\s]?first|flood[-\s]?fill|post[-\s]?order|in[-\s]?order|pre[-\s]?order)\b"),
    ("Dynamic Programming", r"\b(dynamic\s*programming|dp\b|knapsack|tabulation|memoization|subsequence)\b"),
    ("Backtracking", r"\b(backtrack|permutation|combination|subset)\b"),
    ("Sliding Window", r"\b(sliding\s*window)\b"),
    ("Two Pointers", r"\b(two[-\s]?pointer|three[-\s]?pointer|floyd|tortoise|fast[-\s]?slow|expand\s*around|center\s*expansion)\b"),
    ("Binary Search", r"\b(binary\s*search|bisect)\b"),
    ("Prefix Sum / Diff Array", r"\b(prefix\s*sum|difference\s*array|running\s*left\s*sum)\b"),
    ("Kadane", r"\b(kadane)\b"),
    ("Divide & Conquer", r"\b(divide\s*&\s*conquer|divide\s*and\s*conquer|merge\s*sort|inversion\s*count)\b"),
    ("Sorting", r"\b(\bsort\b|sorted|sweep\s*merge)\b"),
    ("Greedy", r"\b(greedy)\b"),
    ("Math / Number Theory", r"\b(gcd|sieve|prime|modulo|arithmetic\s*progression|divisor|parity|factorization)\b"),
    ("Simulation", r"\b(simulation|simulate|heading|coordinate)\b"),
    ("Design", r"\b(lru|getrandom|tic[-\s]?tac[-\s]?toe|medianfinder)\b"),
]


def _extract_focus_text(qdir: Path, title: str, article_html: str) -> str:
    """Use title, Data Structures, Solving Direction, Sub-problems, and Go code for classification."""
    # Strip Related Problems and Mermaid blocks so cross-links/diagrams don't pollute tags
    trimmed = re.split(r"<h2\b[^>]*>\s*Related\s+Problems\b", article_html, flags=re.IGNORECASE)[0]
    trimmed = re.sub(r'<div class="mermaid-wrap">.*?</div>', " ", trimmed, flags=re.DOTALL)
    trimmed = SIG_STUDIO_RE.sub(" ", trimmed)
    plain = html.unescape(re.sub(r"<[^>]+>", " ", trimmed))
    sections = [title, plain]
    for gf in qdir.glob("*.go"):
        if gf.name.endswith("_test.go"):
            continue
        sections.append(gf.read_text(encoding="utf-8"))
    return (qdir.name + "\n" + "\n".join(sections)).lower()


def classify_ds_algo(qdir: Path, title: str, article_html: str) -> tuple[list[str], list[str]]:
    text = _extract_focus_text(qdir, title, article_html)
    ds_list = [name for name, pat in DS_RULES if re.search(pat, text)]
    algo_list = [name for name, pat in ALGO_RULES if re.search(pat, text)]
    if not ds_list:
        ds_list = ["Array / Slice"]
    if not algo_list:
        algo_list = ["Linear Scan"]
    return ds_list, algo_list


def bi(zh: str, en: str) -> str:
    return f'<span data-lang="zh">{html.escape(zh)}</span><span data-lang="en">{html.escape(en)}</span>'


def bi_raw(zh_html: str, en_html: str) -> str:
    return f'<span data-lang="zh">{zh_html}</span><span data-lang="en">{en_html}</span>'


LANG_SWITCH_HTML = (
    '<div class="lang-switch" role="group" aria-label="Language switch">'
    '<button type="button" class="lang-btn active" data-set-lang="zh">中文</button>'
    '<button type="button" class="lang-btn" data-set-lang="en">EN</button>'
    '<button type="button" class="lang-btn" data-set-lang="both">雙語</button>'
    '</div>'
)


def build_root_index(records: list[dict], fixed_level: str | None = None) -> str:
    level_zh = {"easy": "簡單", "medium": "中等", "hard": "困難"}
    if fixed_level:
        filtered_records = [
            {**r, "href": r["href"].split("/", 1)[1]}
            for r in records
            if r["level"] == fixed_level
        ]
        page_title = f"演算法題庫 ({level_zh.get(fixed_level, fixed_level.title())}) — Shuk Liu"
        heading_html = bi(
            f"演算法題庫 — {level_zh.get(fixed_level, fixed_level.title())}",
            f"Coding Questions — {fixed_level.title()}",
        )
        favicon_href = "../../../assets/images/profile/shuk-profile.jpg"
        level_nav_html = (
            '<div class="level-filter">'
            f'<a class="level-link" href="../index.html">{bi("全部", "All")}</a>'
            + "".join(
                f'<a class="level-link{" on" if lvl == fixed_level else ""}" href="../{lvl}/index.html">{bi(level_zh[lvl], lvl.title())}</a>'
                for lvl in LEVELS
            )
            + "</div>"
        )
    else:
        filtered_records = records
        page_title = "演算法題庫 — Shuk Liu"
        heading_html = bi("演算法題庫", "Coding Questions")
        favicon_href = "../../assets/images/profile/shuk-profile.jpg"
        level_nav_html = (
            '<div class="level-filter" id="level-filter">'
            f'<button type="button" class="on" data-level="all">{bi("全部", "All")}</button>'
            f'<button type="button" data-level="easy">{bi("簡單", "Easy")}</button>'
            f'<button type="button" data-level="medium">{bi("中等", "Medium")}</button>'
            f'<button type="button" data-level="hard">{bi("困難", "Hard")}</button>'
            "</div>"
        )

    asset_root = favicon_href.split("assets/")[0]
    data_json = json.dumps(filtered_records, ensure_ascii=False)
    base_prefix = "../" if fixed_level else ""
    if fixed_level:
        breadcrumb_html = (
            '<a href="/index.html">Portfolio</a>'
            '<span class="sep">/</span>'
            '<a href="../index.html">coding</a>'
            '<span class="sep">/</span>'
            f"<strong>{html.escape(fixed_level)}</strong>"
        )
    else:
        breadcrumb_html = (
            '<a href="/index.html">Portfolio</a>'
            '<span class="sep">/</span>'
            "<strong>coding</strong>"
        )
    nav_html = (
        f'<div class="nav-links">'
        f'<a class="pill-link" href="{base_prefix}data_structure/index.html">{bi("資料結構", "Data Structures")}</a>'
        f'<a class="pill-link" href="{base_prefix}algo/index.html">{bi("演算法", "Algorithms")}</a>'
        f'<a class="pill-link" href="{base_prefix}language/golang.html">{bi("Go 速查表", "Go Cheatsheet")}</a>'
        f"{LANG_SWITCH_HTML}"
        f"</div>"
    )
    ds_hrefs_json = json.dumps({k: get_ds_href(k, base_prefix) for k in DS_CATALOG}, ensure_ascii=False)
    all_algos = [a for d in ALGO_DOMAIN_CATALOG.values() for a in d["algos"]] + list(GENERAL_ALGOS.keys())
    algo_hrefs_json = json.dumps({a: get_algo_href(a, base_prefix) for a in all_algos}, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="referrer" content="no-referrer" />
  <title>{html.escape(page_title)}</title>
  <link rel="icon" type="image/jpeg" href="{favicon_href}" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&family=Montserrat:wght@400;500;600;700&family=Noto+Sans+TC:wght@400;500;700&family=Noto+Serif+TC:wght@600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="{asset_root}assets/css/coding-index.css" />
  <link rel="stylesheet" href="{asset_root}assets/css/lang-switch.css" />
</head>
<body class="lang-zh">
  <main>
    <header class="q-header">
      <h1>{heading_html}</h1>
      <nav class="breadcrumb" aria-label="Breadcrumb">{breadcrumb_html}</nav>
    </header>
    <div class="q-meta">
      {nav_html}
      <span class="count" id="count"></span>
    </div>

    <div class="filters">
      {level_nav_html}
      <input type="search" class="filter-input" id="search-filter" placeholder="搜尋題名, LC#, 公司, DS/algo..." aria-label="Filter questions by keyword" />
      <select class="filter-select" id="company-filter" aria-label="Filter by company">
        <option value="all">所有公司</option>
      </select>
      <select class="filter-select" id="ds-filter" aria-label="Filter by data structure">
        <option value="all">所有資料結構</option>
      </select>
      <select class="filter-select" id="algo-filter" aria-label="Filter by algorithm">
        <option value="all">所有演算法</option>
      </select>
      <select class="filter-select" id="status-filter" aria-label="Filter by status">
        <option value="all">所有狀態</option>
        <option value="empty">未標記</option>
        <option value="checked">已練習</option>
        <option value="classic">經典題</option>
      </select>
      <button type="button" class="reset-btn" id="reset-btn">{bi("重設", "Reset")}</button>
    </div>

    <div class="table-wrap">
      <table>
        <thead>
          <tr>
            <th></th>
            <th>{bi("難度", "Level")}</th>
            <th>{bi("題目", "Question")}</th>
            <th>{bi("公司", "Companies")}</th>
            <th>{bi("資料結構 / 演算法", "DS / Algo")}</th>
          </tr>
        </thead>
        <tbody id="tbody"></tbody>
      </table>
    </div>
  </main>

  <script src="{asset_root}assets/js/lang-switch.js" defer></script>
  <script>
    const QUESTIONS = {data_json};
    const DS_HREFS = {ds_hrefs_json};
    const ALGO_HREFS = {algo_hrefs_json};

    const state = {{
      level: 'all',
      query: '',
      company: 'all',
      ds: 'all',
      algo: 'all',
      status: 'all',
    }};

    const levelFilter = document.getElementById('level-filter');
    const searchInput = document.getElementById('search-filter');
    const companySel = document.getElementById('company-filter');
    const dsSel = document.getElementById('ds-filter');
    const algoSel = document.getElementById('algo-filter');
    const statusSel = document.getElementById('status-filter');
    const resetBtn = document.getElementById('reset-btn');
    const tbody = document.getElementById('tbody');
    const countEl = document.getElementById('count');

    const UI_TEXT = {{
      zh: {{
        searchPlaceholder: '搜尋題名, LC#, 公司, DS/algo...',
        companyAll: '所有公司',
        dsAll: '所有資料結構',
        algoAll: '所有演算法',
        status: {{ all: '所有狀態', empty: '未標記', checked: '已練習', classic: '經典題' }},
      }},
      en: {{
        searchPlaceholder: 'Filter by title, LC#, company, DS/algo...',
        companyAll: 'All companies',
        dsAll: 'All data structures',
        algoAll: 'All algorithms',
        status: {{ all: 'All status', empty: 'Empty', checked: 'Checked', classic: 'Classic' }},
      }},
      both: {{
        searchPlaceholder: '搜尋 / Filter: title, LC#, company, DS/algo...',
        companyAll: '所有公司 / All companies',
        dsAll: '所有資料結構 / All DS',
        algoAll: '所有演算法 / All algos',
        status: {{ all: '所有狀態 / All', empty: '未標記 / Empty', checked: '已練習 / Checked', classic: '經典題 / Classic' }},
      }},
    }};

    function currentLang() {{
      if (document.body.classList.contains('lang-en')) return 'en';
      if (document.body.classList.contains('lang-both')) return 'both';
      return 'zh';
    }}

    function syncFilterLabels() {{
      const t = UI_TEXT[currentLang()] || UI_TEXT.zh;
      searchInput.placeholder = t.searchPlaceholder;
      if (companySel.options[0]) companySel.options[0].textContent = t.companyAll;
      if (dsSel.options[0]) dsSel.options[0].textContent = t.dsAll;
      if (algoSel.options[0]) algoSel.options[0].textContent = t.algoAll;
      Array.from(statusSel.options).forEach((opt) => {{
        if (t.status[opt.value]) opt.textContent = t.status[opt.value];
      }});
    }}

    const STATUS_ORDER = ['empty', 'checked', 'classic'];
    const STATUS_ICON = {{ empty: '', checked: '✓', classic: '★' }};
    function getStatus(key) {{
      try {{
        const v = localStorage.getItem('coding-q-status:' + key);
        return STATUS_ORDER.includes(v) ? v : 'empty';
      }} catch (_) {{ return 'empty'; }}
    }}
    function setStatus(key, val) {{
      try {{
        if (val === 'empty') localStorage.removeItem('coding-q-status:' + key);
        else localStorage.setItem('coding-q-status:' + key, val);
      }} catch (_) {{}}
    }}

    function populateOptions(selectEl, values) {{
      values.forEach((v) => {{
        const opt = document.createElement('option');
        opt.value = v;
        opt.textContent = v;
        selectEl.appendChild(opt);
      }});
    }}

    const companies = [...new Set(QUESTIONS.flatMap((q) => q.companies))].sort();
    const dsTags = [...new Set(QUESTIONS.flatMap((q) => q.ds))].sort();
    const algoTags = [...new Set(QUESTIONS.flatMap((q) => q.algo))].sort();

    populateOptions(companySel, companies);
    populateOptions(dsSel, dsTags);
    populateOptions(algoSel, algoTags);

    function escapeHtml(str) {{
      return str
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
    }}

    function render() {{
      const tokens = state.query ? state.query.split(/\s+/).filter(Boolean) : [];
      const filtered = QUESTIONS.filter((q) => {{
        if (state.level !== 'all' && q.level !== state.level) return false;
        if (tokens.length) {{
          const haystack = [
            q.title,
            q.number,
            q.key,
            ...q.companies,
            ...q.ds,
            ...q.algo,
          ].join(' ').toLowerCase();
          if (!tokens.every((t) => haystack.includes(t))) return false;
        }}
        if (state.company !== 'all' && !q.companies.includes(state.company)) return false;
        if (state.ds !== 'all' && !q.ds.includes(state.ds)) return false;
        if (state.algo !== 'all' && !q.algo.includes(state.algo)) return false;
        if (state.status !== 'all' && getStatus(q.key) !== state.status) return false;
        return true;
      }});

      countEl.innerHTML = `<span data-lang="zh">顯示 ${{filtered.length}} / ${{QUESTIONS.length}} 題</span><span data-lang="en">Showing ${{filtered.length}} / ${{QUESTIONS.length}}</span>`;

      if (filtered.length === 0) {{
        tbody.innerHTML = '<tr><td colspan="5" class="empty"><span data-lang="zh">找不到符合條件的題目.</span><span data-lang="en">No matching questions.</span></td></tr>';
        return;
      }}

      tbody.innerHTML = filtered.map((q) => {{
        const st = getStatus(q.key);
        const lvl = escapeHtml(q.level);
        const num = q.number ? `<span class="q-num">${{escapeHtml(q.number)}}</span>` : '';
        const compHtml = q.companies.length
          ? q.companies.map((c) => `<span class="tag-pill">${{escapeHtml(c)}}</span>`).join('')
          : '<span style="color:var(--muted)">—</span>';
        const dsHtml = q.ds.map((d) => {{
          const href = DS_HREFS[d];
          return href
            ? `<a class="tag-pill tag-ds" href="${{escapeHtml(href)}}">${{escapeHtml(d)}}</a>`
            : `<span class="tag-pill tag-ds">${{escapeHtml(d)}}</span>`;
        }}).join('');
        const algoHtml = q.algo.map((a) => {{
          const href = ALGO_HREFS[a];
          return href
            ? `<a class="tag-pill tag-algo" href="${{escapeHtml(href)}}">${{escapeHtml(a)}}</a>`
            : `<span class="tag-pill tag-algo">${{escapeHtml(a)}}</span>`;
        }}).join('');
        return `<tr>
          <td><button type="button" class="q-status-btn" data-qkey="${{escapeHtml(q.key)}}" data-status="${{st}}" title="Status: ${{st}} (click to cycle)" aria-label="Status: ${{st}}">${{STATUS_ICON[st]}}</button></td>
          <td><span class="badge badge-${{lvl}}">${{lvl.toUpperCase()}}</span></td>
          <td><a class="q-title" href="${{escapeHtml(q.href)}}">${{escapeHtml(q.title)}}</a>${{num}}</td>
          <td><div class="tag-list">${{compHtml}}</div></td>
          <td><div class="tag-list">${{dsHtml}}${{algoHtml}}</div></td>
        </tr>`;
      }}).join('');
    }}

    if (levelFilter) {{
      levelFilter.addEventListener('click', (e) => {{
        const btn = e.target.closest('button[data-level]');
        if (!btn) return;
        state.level = btn.dataset.level;
        levelFilter.querySelectorAll('button').forEach((b) => b.classList.toggle('on', b === btn));
        render();
      }});
    }}

    tbody.addEventListener('click', (e) => {{
      const btn = e.target.closest('.q-status-btn[data-qkey]');
      if (!btn) return;
      const key = btn.dataset.qkey;
      const next = STATUS_ORDER[(STATUS_ORDER.indexOf(getStatus(key)) + 1) % STATUS_ORDER.length];
      setStatus(key, next);
      render();
    }});

    searchInput.addEventListener('input', () => {{
      state.query = searchInput.value.trim().toLowerCase();
      render();
    }});
    searchInput.addEventListener('keydown', (e) => {{
      if (e.key === 'Escape' && searchInput.value) {{
        searchInput.value = '';
        state.query = '';
        render();
      }}
    }});

    companySel.addEventListener('change', () => {{ state.company = companySel.value; render(); }});
    dsSel.addEventListener('change', () => {{ state.ds = dsSel.value; render(); }});
    algoSel.addEventListener('change', () => {{ state.algo = algoSel.value; render(); }});
    statusSel.addEventListener('change', () => {{ state.status = statusSel.value; render(); }});

    resetBtn.addEventListener('click', () => {{
      state.level = 'all';
      state.query = '';
      state.company = 'all';
      state.ds = 'all';
      state.algo = 'all';
      state.status = 'all';
      if (levelFilter) {{
        levelFilter.querySelectorAll('button').forEach((b) => b.classList.toggle('on', b.dataset.level === 'all'));
      }}
      searchInput.value = '';
      companySel.value = 'all';
      dsSel.value = 'all';
      algoSel.value = 'all';
      statusSel.value = 'all';
      render();
    }});

    document.addEventListener('langchange', () => {{
      syncFilterLabels();
      render();
    }});

    syncFilterLabels();
    render();
  </script>
</body>
</html>
"""


def render_question_table(questions: list[dict], href_prefix: str) -> str:
    if not questions:
        return f'<p class="muted-note">{bi("此分類尚無已標記的題目.", "No tagged questions in this category yet.")}</p>'
    rows = []
    for q in questions:
        lvl = html.escape(q["level"])
        num = f'<span class="q-num">{html.escape(q["number"])}</span>' if q["number"] else ""
        comp = (
            "".join(f'<span class="tag-pill">{html.escape(c)}</span>' for c in q["companies"])
            if q["companies"]
            else '<span class="muted-note">—</span>'
        )
        rows.append(
            f'<tr data-level="{lvl}">'
            f'<td><button type="button" class="q-status-btn" data-qkey="{html.escape(q["key"])}" data-status="empty" title="Status: empty (click to cycle)" aria-label="Status: empty"></button></td>'
            f'<td><span class="badge badge-{lvl}">{lvl.upper()}</span></td>'
            f'<td><a class="q-title" href="{html.escape(href_prefix + q["href"])}">{html.escape(q["title"])}</a>{num}</td>'
            f'<td><div class="tag-list">{comp}</div></td>'
            f"</tr>"
        )
    return (
        '<div class="table-wrap q-table-wrap"><table>'
        f"<thead><tr><th></th><th>{bi('難度', 'Level')}</th><th>{bi('題目', 'Question')}</th><th>{bi('公司', 'Companies')}</th></tr></thead>"
        f"<tbody>{''.join(rows)}</tbody>"
        "</table></div>"
    )


def build_reference_page(
    title: str,
    subtitle: str,
    breadcrumb_html: str,
    favicon_href: str,
    jump_links: list[tuple[str, str]],
    sections_html: str,
    extra_nav_html: str = "",
    title_zh: str = "",
    subtitle_zh: str = "",
) -> str:
    asset_root = favicon_href.split("assets/")[0]
    jumps = "".join(
        f'<a class="pill-link" href="#{html.escape(slug)}">{label}</a>'
        for slug, label in jump_links
    )
    has_tables = "q-table-wrap" in sections_html
    level_bar_html = (
        '<div class="ref-level-bar" id="ref-level-filter">'
        f'<button type="button" class="on" data-level="all">{bi("全部", "All")}</button>'
        f'<button type="button" data-level="easy">{bi("簡單", "Easy")}</button>'
        f'<button type="button" data-level="medium">{bi("中等", "Medium")}</button>'
        f'<button type="button" data-level="hard">{bi("困難", "Hard")}</button>'
        "</div>"
        if has_tables
        else ""
    )
    level_filter_js = (
        """
  <script>
    (function() {
      const STATUS_ORDER = ['empty', 'checked', 'classic'];
      const STATUS_ICON = { empty: '', checked: '✓', classic: '★' };
      function getStatus(key) {
        try {
          const v = localStorage.getItem('coding-q-status:' + key);
          return STATUS_ORDER.includes(v) ? v : 'empty';
        } catch (_) { return 'empty'; }
      }
      function setStatus(key, val) {
        try {
          if (val === 'empty') localStorage.removeItem('coding-q-status:' + key);
          else localStorage.setItem('coding-q-status:' + key, val);
        } catch (_) {}
      }
      function paintBtn(btn, st) {
        btn.dataset.status = st;
        btn.textContent = STATUS_ICON[st];
        btn.title = 'Status: ' + st + ' (click to cycle)';
        btn.setAttribute('aria-label', 'Status: ' + st);
      }
      document.querySelectorAll('.q-status-btn[data-qkey]').forEach((btn) => {
        paintBtn(btn, getStatus(btn.dataset.qkey));
        btn.addEventListener('click', () => {
          const key = btn.dataset.qkey;
          const next = STATUS_ORDER[(STATUS_ORDER.indexOf(getStatus(key)) + 1) % STATUS_ORDER.length];
          setStatus(key, next);
          document.querySelectorAll(`.q-status-btn[data-qkey="${CSS.escape(key)}"]`).forEach((b) => paintBtn(b, next));
        });
      });

      const bar = document.getElementById('ref-level-filter');
      if (!bar) return;
      bar.addEventListener('click', (e) => {
        const btn = e.target.closest('button[data-level]');
        if (!btn) return;
        const lvl = btn.dataset.level;
        bar.querySelectorAll('button').forEach((b) => b.classList.toggle('on', b === btn));
        document.querySelectorAll('.q-table-wrap').forEach((wrap) => {
          const rows = wrap.querySelectorAll('tbody tr[data-level]');
          let visible = 0;
          rows.forEach((tr) => {
            const show = lvl === 'all' || tr.dataset.level === lvl;
            tr.style.display = show ? '' : 'none';
            if (show) visible++;
          });
          const sec = wrap.closest('.def-section');
          const badge = sec ? sec.querySelector('.badge-count') : null;
          if (badge) {
            if (!badge.dataset.totalHtml) badge.dataset.totalHtml = badge.innerHTML;
            badge.innerHTML = lvl === 'all'
              ? badge.dataset.totalHtml
              : `<span data-lang="zh">${visible} / ${rows.length}</span><span data-lang="en">${visible} / ${rows.length}</span>`;
          }
        });
      });
    })();
  </script>"""
        if has_tables
        else ""
    )

    h1_html = bi(title_zh, title) if title_zh else html.escape(title)
    sub_html = bi(subtitle_zh, subtitle) if subtitle_zh else html.escape(subtitle)
    nav_with_lang = f"{extra_nav_html}{LANG_SWITCH_HTML}"

    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="referrer" content="no-referrer" />
  <title>{html.escape(title_zh or title)} — Coding Practice</title>
  <link rel="icon" type="image/jpeg" href="{favicon_href}" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&family=Montserrat:wght@400;500;600;700&family=Noto+Sans+TC:wght@400;500;700&family=Noto+Serif+TC:wght@600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="{asset_root}assets/css/coding-reference.css" />
  <link rel="stylesheet" href="{asset_root}assets/css/golang-syntax.css" />
  <link rel="stylesheet" href="{asset_root}assets/css/lang-switch.css" />
</head>
<body class="lang-zh">
  <main>
    <header class="q-header">
      <h1>{h1_html}</h1>
      <nav class="breadcrumb" aria-label="Breadcrumb">{breadcrumb_html}</nav>
    </header>
    <p class="subtitle">{sub_html}</p>
    <div class="q-meta">
      {f'<div class="jump-bar">{jumps}</div>' if jumps else ''}
      <div class="nav-links">{nav_with_lang}</div>
    </div>
    {level_bar_html}
    {sections_html}
  </main>
  <script src="{asset_root}assets/js/lang-switch.js" defer></script>
  {CODE_TAB_JS}{level_filter_js}
</body>
</html>
"""


def build_data_structure_index(records: list[dict]) -> str:
    ds_root = CODING_ROOT / "data_structure"
    cards = []
    for name, info in DS_CATALOG.items():
        folder = info["folder"]
        q_count = sum(1 for q in records if name in q["ds"])
        go_count = len(list((ds_root / folder).glob("*.go"))) if (ds_root / folder).is_dir() else 0
        meta_en = f"{q_count} questions" + (f" · {go_count} Go files" if go_count else "")
        meta_zh = f"{q_count} 題" + (f" · {go_count} 個 Go 檔" if go_count else "")
        cards.append(
            f'<a class="domain-card" href="{html.escape(folder)}/index.html">'
            f'<h3>{bi(info.get("title_zh", name), name)}</h3>'
            f'<p>{bi(info.get("summary_zh", info["summary"]), info["summary"])}</p>'
            f'<div class="domain-meta">{bi(meta_zh, meta_en)}</div>'
            f"</a>"
        )

    breadcrumb = (
        '<a href="/index.html">Portfolio</a>'
        '<span class="sep">/</span>'
        '<a href="../index.html">coding</a>'
        '<span class="sep">/</span>'
        "<strong>data_structure</strong>"
    )
    nav = (
        f'<a class="pill-link" href="../index.html">{bi("所有題目", "All Questions")}</a>'
        f'<a class="pill-link" href="../algo/index.html">{bi("演算法", "Algorithms")}</a>'
    )
    return build_reference_page(
        title="Data Structures",
        title_zh="資料結構 (Data Structures)",
        subtitle="Data structure packages under data_structure/, concepts, and matching coding questions.",
        subtitle_zh="data_structure/ 底下的資料結構套件, 核心概念與對應題目.",
        breadcrumb_html=breadcrumb,
        favicon_href="../../../assets/images/profile/shuk-profile.jpg",
        jump_links=[],
        sections_html=f'<div class="domain-grid">{"".join(cards)}</div>',
        extra_nav_html=nav,
    )


def build_data_structure_folder_index(name: str, records: list[dict]) -> str:
    info = DS_CATALOG[name]
    folder = info["folder"]
    folder_dir = CODING_ROOT / "data_structure" / folder
    matching = [q for q in records if name in q["ds"]]
    go_files = sorted(p for p in folder_dir.glob("*.go") if p.is_file()) if folder_dir.is_dir() else []

    jump_links = [("questions", bi(f"題目 ({len(matching)})", f"Questions ({len(matching)})"))]
    if go_files:
        jump_links.append(("go-impl", bi("Go 實作", "Go Implementations")))

    sections = [
        f'<section class="def-section" id="overview">'
        f'<div class="def-meta">'
        f'<div><strong>{bi("複雜度:", "Complexity:")}</strong> <code>{bi(info.get("complexity_zh", info["complexity"]), info["complexity"])}</code></div>'
        f'<div><strong>{bi("適用時機:", "When to use:")}</strong> {bi(info.get("when_zh", info["when"]), info["when"])}</div>'
        f"</div>"
        f"</section>"
        f'<section class="def-section" id="questions">'
        f'<h2>{bi("對應題目", "Questions")} <span class="badge badge-count">{len(matching)}</span></h2>'
        f"{render_question_table(matching, '../../')}"
        f"</section>"
    ]
    if go_files:
        sections.append(
            f'<section class="def-section" id="go-impl">'
            f'<h2>{bi("Go 參考實作", "Go Reference Implementations")} (<code>data_structure/{html.escape(folder)}</code>)</h2>'
            f'{render_go_tabs(go_files, prefix=f"ds-{folder}", heading="")}'
            f"</section>"
        )

    breadcrumb = (
        '<a href="/index.html">Portfolio</a>'
        '<span class="sep">/</span>'
        '<a href="../../index.html">coding</a>'
        '<span class="sep">/</span>'
        '<a href="../index.html">data_structure</a>'
        '<span class="sep">/</span>'
        f"<strong>{html.escape(folder)}</strong>"
    )
    nav = (
        f'<a class="pill-link" href="../../index.html">{bi("所有題目", "All Questions")}</a>'
        f'<a class="pill-link" href="../index.html">{bi("所有資料結構", "All Data Structures")}</a>'
        f'<a class="pill-link" href="../../algo/index.html">{bi("演算法", "Algorithms")}</a>'
    )
    return build_reference_page(
        title=name,
        title_zh=info.get("title_zh", name),
        subtitle=info["summary"],
        subtitle_zh=info.get("summary_zh", info["summary"]),
        breadcrumb_html=breadcrumb,
        favicon_href="../../../../assets/images/profile/shuk-profile.jpg",
        jump_links=jump_links,
        sections_html="".join(sections),
        extra_nav_html=nav,
    )


def build_algo_domain_index(domain: str, records: list[dict]) -> str:
    info = ALGO_DOMAIN_CATALOG[domain]
    domain_dir = CODING_ROOT / "algo" / domain
    algos = info["algos"]
    jump_links = [(a["slug"], bi(a.get("title_zh", name), name)) for name, a in algos.items()]
    jump_links.append(("go-impl", bi("Go 實作", "Go Implementations")))

    sections = []
    for name, ainfo in algos.items():
        slug = ainfo["slug"]
        matching = [q for q in records if name in q["algo"]]
        sections.append(
            f'<section class="def-section" id="{html.escape(slug)}">'
            f'<h2>{bi(ainfo.get("title_zh", name), name)} <span class="badge badge-count">{bi(f"{len(matching)} 題", f"{len(matching)} questions")}</span></h2>'
            f'<p>{bi(ainfo.get("summary_zh", ainfo["summary"]), ainfo["summary"])}</p>'
            f"{render_question_table(matching, '../../')}"
            f"</section>"
        )

    go_files = sorted(p for p in domain_dir.glob("*.go") if p.is_file())
    if go_files:
        sections.append(
            f'<section class="def-section" id="go-impl">'
            f'<h2>{bi("Go 參考實作", "Go Reference Implementations")} (<code>algo/{html.escape(domain)}</code>)</h2>'
            f'{render_go_tabs(go_files, prefix=f"algo-{domain}", heading="")}'
            f"</section>"
        )

    breadcrumb = (
        '<a href="/index.html">Portfolio</a>'
        '<span class="sep">/</span>'
        '<a href="../../index.html">coding</a>'
        '<span class="sep">/</span>'
        '<a href="../index.html">algo</a>'
        '<span class="sep">/</span>'
        f"<strong>{html.escape(domain)}</strong>"
    )
    nav = (
        f'<a class="pill-link" href="../../index.html">{bi("所有題目", "All Questions")}</a>'
        f'<a class="pill-link" href="../index.html">{bi("所有演算法", "All Algos")}</a>'
        f'<a class="pill-link" href="../../data_structure/index.html">{bi("資料結構", "Data Structures")}</a>'
    )
    return build_reference_page(
        title=info["title"],
        title_zh=info.get("title_zh", info["title"]),
        subtitle=f'{info["summary"]} Typical complexity: {info["complexity"]}.',
        subtitle_zh=f'{info.get("summary_zh", info["summary"])} 常見複雜度: {info.get("complexity_zh", info["complexity"])}.',
        breadcrumb_html=breadcrumb,
        favicon_href="../../../../assets/images/profile/shuk-profile.jpg",
        jump_links=jump_links,
        sections_html="".join(sections),
        extra_nav_html=nav,
    )


def build_algo_root_index(records: list[dict]) -> str:
    cards = []
    for domain, info in ALGO_DOMAIN_CATALOG.items():
        domain_algos = set(info["algos"].keys())
        q_count = sum(1 for q in records if any(a in domain_algos for a in q["algo"]))
        go_count = len(list((CODING_ROOT / "algo" / domain).glob("*.go")))
        cards.append(
            f'<a class="domain-card" href="{html.escape(domain)}/index.html">'
            f'<h3>{bi(info.get("title_zh", info["title"]), info["title"])}</h3>'
            f'<p>{bi(info.get("summary_zh", info["summary"]), info["summary"])}</p>'
            f'<div class="domain-meta">{bi(f"{q_count} 題 · {go_count} 個 Go 檔", f"{q_count} questions · {go_count} Go files")}</div>'
            f"</a>"
        )
    for name, ginfo in GENERAL_ALGOS.items():
        folder = ginfo["folder"]
        q_count = sum(1 for q in records if name in q["algo"])
        cards.append(
            f'<a class="domain-card" href="{html.escape(folder)}/index.html">'
            f'<h3>{bi(ginfo.get("title_zh", name), name)}</h3>'
            f'<p>{bi(ginfo.get("summary_zh", ginfo["summary"]), ginfo["summary"])}</p>'
            f'<div class="domain-meta">{bi(f"{q_count} 題", f"{q_count} questions")}</div>'
            f"</a>"
        )

    breadcrumb = (
        '<a href="/index.html">Portfolio</a>'
        '<span class="sep">/</span>'
        '<a href="../index.html">coding</a>'
        '<span class="sep">/</span>'
        "<strong>algo</strong>"
    )
    nav = (
        f'<a class="pill-link" href="../index.html">{bi("所有題目", "All Questions")}</a>'
        f'<a class="pill-link" href="../data_structure/index.html">{bi("資料結構", "Data Structures")}</a>'
    )
    return build_reference_page(
        title="Algorithms",
        title_zh="演算法 (Algorithms)",
        subtitle="Algorithm packages and problem-solving patterns under algo/, with matching coding questions.",
        subtitle_zh="algo/ 底下的演算法套件與解題模式, 並整理對應題目.",
        breadcrumb_html=breadcrumb,
        favicon_href="../../../assets/images/profile/shuk-profile.jpg",
        jump_links=[],
        sections_html=f'<div class="domain-grid">{"".join(cards)}</div>',
        extra_nav_html=nav,
    )


def build_general_algo_folder_index(name: str, records: list[dict]) -> str:
    ginfo = GENERAL_ALGOS[name]
    folder = ginfo["folder"]
    matching = [q for q in records if name in q["algo"]]
    sections = (
        f'<section class="def-section" id="questions">'
        f'<h2>{bi("對應題目", "Questions")} <span class="badge badge-count">{len(matching)}</span></h2>'
        f'{render_question_table(matching, "../../")}'
        f"</section>"
    )
    breadcrumb = (
        '<a href="/index.html">Portfolio</a>'
        '<span class="sep">/</span>'
        '<a href="../../index.html">coding</a>'
        '<span class="sep">/</span>'
        '<a href="../index.html">algo</a>'
        '<span class="sep">/</span>'
        f"<strong>{html.escape(folder)}</strong>"
    )
    nav = (
        f'<a class="pill-link" href="../../index.html">{bi("所有題目", "All Questions")}</a>'
        f'<a class="pill-link" href="../index.html">{bi("所有演算法", "All Algos")}</a>'
        f'<a class="pill-link" href="../../data_structure/index.html">{bi("資料結構", "Data Structures")}</a>'
    )
    return build_reference_page(
        title=name,
        title_zh=ginfo.get("title_zh", name),
        subtitle=ginfo["summary"],
        subtitle_zh=ginfo.get("summary_zh", ginfo["summary"]),
        breadcrumb_html=breadcrumb,
        favicon_href="../../../../assets/images/profile/shuk-profile.jpg",
        jump_links=[],
        sections_html=sections,
        extra_nav_html=nav,
    )


def main() -> None:
    count = 0
    records: list[dict] = []
    for lvl in LEVELS:
        lvl_dir = CODING_ROOT / lvl
        if not lvl_dir.is_dir():
            continue
        for qdir_str in sorted(glob.glob(str(lvl_dir / "*" / "*"))):
            qdir = Path(qdir_str)
            if not qdir.is_dir() or not (qdir / "index.html").is_file():
                continue
            rendered_html, parsed = build_html(qdir)
            (qdir / "index.html").write_text(rendered_html, encoding="utf-8")
            count += 1

            rel_parts = qdir.relative_to(CODING_ROOT).parts
            level, tag, question_slug = rel_parts
            fm = parsed["fm"]
            title = parsed["title"]
            ds_list, algo_list = classify_ds_algo(qdir, title, parsed["article_html"])

            companies: list[str] = []
            if fm.get("company"):
                companies.append(str(fm["company"]))
            elif tag not in ("leetcode", "hackerrank", "general"):
                companies.append(tag)

            records.append(
                {
                    "key": f"{level}/{tag}/{question_slug}",
                    "level": str(fm.get("level") or level).lower(),
                    "title": title,
                    "number": str(fm["number"]) if fm.get("number") else "",
                    "companies": companies,
                    "ds": ds_list,
                    "algo": algo_list,
                    "href": f"{level}/{tag}/{question_slug}/index.html",
                }
            )

    (CODING_ROOT / "index.html").write_text(build_root_index(records), encoding="utf-8")
    for lvl in LEVELS:
        lvl_dir = CODING_ROOT / lvl
        if lvl_dir.is_dir():
            (lvl_dir / "index.html").write_text(build_root_index(records, fixed_level=lvl), encoding="utf-8")

    (CODING_ROOT / "data_structure" / "index.html").write_text(
        build_data_structure_index(records), encoding="utf-8"
    )
    for name, info in DS_CATALOG.items():
        ds_folder_dir = CODING_ROOT / "data_structure" / info["folder"]
        ds_folder_dir.mkdir(parents=True, exist_ok=True)
        (ds_folder_dir / "index.html").write_text(
            build_data_structure_folder_index(name, records), encoding="utf-8"
        )
    (CODING_ROOT / "algo" / "index.html").write_text(
        build_algo_root_index(records), encoding="utf-8"
    )
    for domain in ALGO_DOMAIN_CATALOG:
        domain_dir = CODING_ROOT / "algo" / domain
        if domain_dir.is_dir():
            (domain_dir / "index.html").write_text(
                build_algo_domain_index(domain, records), encoding="utf-8"
            )
    for name, ginfo in GENERAL_ALGOS.items():
        g_dir = CODING_ROOT / "algo" / ginfo["folder"]
        g_dir.mkdir(parents=True, exist_ok=True)
        (g_dir / "index.html").write_text(
            build_general_algo_folder_index(name, records), encoding="utf-8"
        )

    from ai_index_builder import generate_ai_indexes

    ai_chapters, ai_questions = generate_ai_indexes()

    print(
        f"Generated {count} question pages + root/level indexes + data_structure/index.html + {len(ALGO_DOMAIN_CATALOG) + 1} algo pages + ai/index.html ({ai_chapters} chapters, {ai_questions} questions)."
    )


if __name__ == "__main__":
    main()
