#!/usr/bin/env python3
"""Generate self-contained index.html for each question under pkg/coding/<level>/<tag>/<question>/."""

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
from sig_parser import extract_signatures

CODING_ROOT = Path(__file__).resolve().parent.parent
LEVELS = ("easy", "medium", "hard")

MERMAID_RE = re.compile(r"```mermaid\s*\n(.*?)```", re.DOTALL)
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
          <strong>Function Signature &amp; Parameters</strong>
          {func_select}
        </div>
        <div class="lang-pills" id="lang-pills">
          <button type="button" class="lang-pill on" data-lang="go">Go</button>
          <button type="button" class="lang-pill" data-lang="python">Python</button>
          <button type="button" class="lang-pill" data-lang="js">JS</button>
          <button type="button" class="lang-pill" data-lang="java">Java</button>
        </div>
      </div>
      <div class="sig-box">
        <pre class="sig-code" id="sig-preview"></pre>
        <button type="button" class="copy-btn" id="copy-sig-btn">Copy</button>
      </div>
      <div class="param-grid" id="param-inputs"></div>
      <div class="call-box">
        <span class="call-label">Call</span>
        <code class="call-preview" id="call-preview"></code>
        <button type="button" class="copy-btn" id="copy-call-btn">Copy</button>
      </div>
    </section>"""

    sigs_json = json.dumps(sigs, ensure_ascii=False)
    studio_js = f"""
  <script>
    (function() {{
      const SIGS = {sigs_json};
      let lang = 'go';
      let funcIdx = 0;
      const paramValues = {{}};

      const langPills = document.getElementById('lang-pills');
      const funcSel = document.getElementById('sig-func-select');
      const sigPreview = document.getElementById('sig-preview');
      const paramInputs = document.getElementById('param-inputs');
      const callPreview = document.getElementById('call-preview');
      const copySigBtn = document.getElementById('copy-sig-btn');
      const copyCallBtn = document.getElementById('copy-call-btn');

      function toSnake(s) {{
        return s.replace(/([a-z0-9])([A-Z])/g, '$1_$2').toLowerCase();
      }}
      function toCamel(s) {{
        return s ? s[0].toLowerCase() + s.slice(1) : s;
      }}
      function typeForLang(p) {{
        if (lang === 'go') return p.goType;
        if (lang === 'python') return p.pyType;
        if (lang === 'js') return p.jsType;
        return p.javaType;
      }}
      function paramNameForLang(p) {{
        if (lang === 'python') return toSnake(p.name);
        if (lang === 'js' || lang === 'java') return toCamel(p.name);
        return p.name;
      }}
      function funcNameForLang(sig) {{
        if (lang === 'python') return sig.pyName;
        if (lang === 'js') return sig.jsName;
        if (lang === 'java') return sig.javaName;
        return sig.name;
      }}

      function updateCallPreview() {{
        const sig = SIGS[funcIdx];
        const fname = funcNameForLang(sig);
        const args = sig.params.map((p, i) => {{
          const key = funcIdx + ':' + i;
          const raw = (paramValues[key] ?? '').trim();
          const val = raw || p.placeholder;
          if (lang === 'python') return `${{paramNameForLang(p)}}=${{val}}`;
          return val;
        }});
        callPreview.textContent = `${{fname}}(${{args.join(', ')}})`;
      }}

      function renderStudio() {{
        const sig = SIGS[funcIdx];
        sigPreview.textContent = sig.signatures[lang] || sig.signatures.go;

        if (!sig.params.length) {{
          paramInputs.innerHTML = '<span class="muted-note">No parameters</span>';
        }} else {{
          paramInputs.innerHTML = sig.params.map((p, i) => {{
            const key = funcIdx + ':' + i;
            const curVal = (paramValues[key] ?? '')
              .replace(/&/g, '&amp;')
              .replace(/</g, '&lt;')
              .replace(/>/g, '&gt;');
            return `<label class="param-field">
              <span class="param-meta"><strong>${{paramNameForLang(p)}}</strong><code>${{typeForLang(p)}}</code></span>
              <textarea rows="2" data-pidx="${{i}}" placeholder="${{p.placeholder.replace(/"/g, '&quot;')}}">${{curVal}}</textarea>
            </label>`;
          }}).join('');

          paramInputs.querySelectorAll('textarea[data-pidx]').forEach((inp) => {{
            inp.addEventListener('input', () => {{
              paramValues[funcIdx + ':' + inp.dataset.pidx] = inp.value;
              updateCallPreview();
            }});
          }});
        }}
        updateCallPreview();
      }}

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

      function wireCopy(btn, getText) {{
        btn.addEventListener('click', async () => {{
          try {{
            await navigator.clipboard.writeText(getText());
            const orig = btn.textContent;
            btn.textContent = 'Copied!';
            setTimeout(() => {{ btn.textContent = orig; }}, 1400);
          }} catch (_) {{}}
        }});
      }}
      wireCopy(copySigBtn, () => sigPreview.textContent);
      wireCopy(copyCallBtn, () => callPreview.textContent);

      renderStudio();
    }})();
  </script>"""
    return studio_html, studio_js


def build_html(qdir: Path) -> str:
    rel_parts = qdir.relative_to(CODING_ROOT).parts  # (level, tag, question)
    level, tag, question_slug = rel_parts

    readme_text = (qdir / "README.md").read_text(encoding="utf-8")
    fm, body = parse_frontmatter(readme_text)
    title, body_no_h1 = extract_title(body, question_slug)
    rendered_md, has_mermaid, has_math = render_markdown_with_assets(body_no_h1)
    sigs = extract_signatures(body)
    sig_studio_html, sig_studio_js = render_sig_studio(sigs)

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

    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="referrer" content="no-referrer" />
  <title>{html.escape(title)} — Coding Practice</title>
  <link rel="icon" type="image/jpeg" href="../../../../assets/images/profile/shuk-profile.jpg" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet" />
{katex_head}  <style>
    :root {{
      --bg: #f7f6f2;
      --card: #ffffff;
      --ink: #1f2933;
      --muted: #5c6b76;
      --line: #e6e2d8;
      --header: #f3f1eb;
      --link: #1a5f8a;
      --link-hover: #0f3f5c;
      --accent: #c45c26;
      --accent-bg: #fdf1eb;
      --ok: #256d4f;
      --ok-bg: #eaf4ec;
      --warn: #8a5a00;
      --warn-bg: #fef6dc;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      padding: 1.75rem 1.25rem 3.5rem;
      font-family: "Montserrat", "Segoe UI", "PingFang TC", "Noto Sans TC", sans-serif;
      background: var(--bg);
      color: var(--ink);
      line-height: 1.65;
    }}
    main {{
      max-width: 1020px;
      margin: 0 auto;
      background: var(--card);
      border: 1px solid var(--line);
      border-radius: 14px;
      padding: 1.75rem 2rem 2.25rem;
      box-shadow: 0 8px 24px rgba(31, 41, 51, 0.05);
    }}
    a {{ color: var(--link); text-decoration: none; }}
    a:hover {{ color: var(--link-hover); text-decoration: underline; }}
    .topbar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 0.75rem;
      padding-bottom: 0.9rem;
      border-bottom: 1px solid var(--line);
      margin-bottom: 1.25rem;
      font-size: 0.85rem;
      color: var(--muted);
    }}
    .breadcrumb {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 0.4rem;
    }}
    .breadcrumb span.sep {{ color: #b0b8c0; }}
    .nav-links {{
      display: flex;
      gap: 0.6rem;
      flex-wrap: wrap;
    }}
    .pill-link {{
      padding: 0.25rem 0.65rem;
      border: 1px solid var(--line);
      border-radius: 999px;
      background: #faf8f3;
    }}
    .pill-link:hover {{ background: var(--header); text-decoration: none; }}
    h1 {{
      margin: 0 0 0.65rem;
      font-size: 1.65rem;
      font-weight: 700;
      line-height: 1.25;
    }}
    .badges {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.45rem;
      margin-bottom: 1rem;
    }}
    .badge {{
      display: inline-block;
      font-size: 0.75rem;
      font-weight: 600;
      padding: 0.18rem 0.6rem;
      border-radius: 999px;
      border: 1px solid var(--line);
      background: #faf8f3;
      color: var(--ink);
    }}
    .badge-easy {{ background: var(--ok-bg); color: var(--ok); border-color: #c5e3cd; }}
    .badge-medium {{ background: var(--warn-bg); color: var(--warn); border-color: #f2dfa3; }}
    .badge-hard {{ background: var(--accent-bg); color: var(--accent); border-color: #f3cbb8; }}
    .badge-num {{ background: #eef4f8; color: var(--link); border-color: #cde0ec; }}
    .badge-company {{ background: #f3f1eb; color: #3d4852; }}
    .complexity-bar {{
      display: flex;
      flex-wrap: wrap;
      gap: 1rem;
      padding: 0.75rem 1rem;
      background: #faf8f3;
      border: 1px solid var(--line);
      border-radius: 10px;
      margin-bottom: 1.5rem;
      font-size: 0.88rem;
    }}
    .cx-item {{ display: flex; align-items: center; gap: 0.45rem; flex-wrap: wrap; }}
    .cx-label {{ font-weight: 600; color: var(--muted); }}
    article h2 {{
      margin: 1.75rem 0 0.65rem;
      font-size: 1.2rem;
      font-weight: 700;
      padding-bottom: 0.3rem;
      border-bottom: 1px solid var(--line);
    }}
    article h3 {{
      margin: 1.25rem 0 0.5rem;
      font-size: 1.03rem;
      font-weight: 600;
    }}
    article p {{ margin: 0.65rem 0; }}
    article ul, article ol {{ padding-left: 1.4rem; margin: 0.5rem 0; }}
    article li {{ margin: 0.3rem 0; }}
    code {{
      font-family: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 0.84em;
      background: #f1efe9;
      padding: 0.1rem 0.35rem;
      border-radius: 4px;
      color: #20303c;
    }}
    pre {{
      font-family: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 0.84rem;
      line-height: 1.55;
      overflow-x: auto;
      padding: 0.9rem 1rem;
      border-radius: 8px;
      border: 1px solid var(--line);
      background: #faf8f3;
      margin: 0.75rem 0;
    }}
    pre code {{ background: none; padding: 0; font-size: inherit; color: inherit; }}
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 0.9rem 0;
      font-size: 0.9rem;
      display: block;
      overflow-x: auto;
    }}
    th, td {{
      border: 1px solid var(--line);
      padding: 0.55rem 0.75rem;
      text-align: left;
      vertical-align: top;
    }}
    th {{ background: var(--header); font-weight: 600; }}
    blockquote {{
      margin: 0.85rem 0;
      padding: 0.5rem 1rem;
      border-left: 3px solid var(--accent);
      background: #faf8f3;
      color: #3a4650;
    }}
    .mermaid-wrap {{
      margin: 1rem 0;
      padding: 0.75rem;
      border: 1px solid var(--line);
      border-radius: 10px;
      background: #ffffff;
      overflow-x: auto;
    }}
    .mermaid-wrap pre.mermaid {{
      border: none;
      background: transparent;
      margin: 0;
      padding: 0;
      text-align: center;
    }}
    .source-section {{
      margin-top: 2.25rem;
      padding-top: 1.25rem;
      border-top: 2px solid var(--line);
    }}
    .source-section h2 {{
      margin: 0 0 0.85rem;
      font-size: 1.2rem;
      font-weight: 700;
    }}
    .code-tabs {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.4rem;
      margin-bottom: 0.65rem;
    }}
    .code-tab {{
      font-family: "JetBrains Mono", monospace;
      font-size: 0.8rem;
      padding: 0.35rem 0.75rem;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: #faf8f3;
      color: var(--ink);
      cursor: pointer;
    }}
    .code-tab.active {{
      background: var(--ink);
      color: #ffffff;
      border-color: var(--ink);
    }}
    .code-panel {{
      display: none;
      border: 1px solid var(--line);
      border-radius: 10px;
      overflow: hidden;
    }}
    .code-panel.active {{ display: block; }}
    .code-toolbar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 0.45rem 0.85rem;
      background: var(--header);
      border-bottom: 1px solid var(--line);
      font-family: "JetBrains Mono", monospace;
      font-size: 0.78rem;
      color: var(--muted);
    }}
    .copy-btn {{
      font-family: inherit;
      font-size: 0.75rem;
      padding: 0.2rem 0.6rem;
      border: 1px solid var(--line);
      border-radius: 5px;
      background: #ffffff;
      color: var(--ink);
      cursor: pointer;
    }}
    .copy-btn:hover {{ background: #faf8f3; }}
    .code-body .highlight {{ margin: 0; }}
    .code-body pre {{
      margin: 0;
      border: none;
      border-radius: 0;
      background: #faf8f3;
    }}
    .sig-studio {{
      margin: 0 0 1.5rem;
      padding: 1rem 1.1rem;
      background: #faf8f3;
      border: 1px solid var(--line);
      border-radius: 10px;
    }}
    .sig-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 0.6rem;
      margin-bottom: 0.75rem;
    }}
    .sig-title-row {{
      display: flex;
      align-items: center;
      gap: 0.6rem;
      flex-wrap: wrap;
      font-size: 0.92rem;
    }}
    .sig-func-select {{
      padding: 0.25rem 0.55rem;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: #ffffff;
      color: var(--ink);
      font-family: "JetBrains Mono", monospace;
      font-size: 0.8rem;
    }}
    .lang-pills {{ display: flex; gap: 0.35rem; flex-wrap: wrap; }}
    .lang-pill {{
      padding: 0.26rem 0.68rem;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: #ffffff;
      color: var(--ink);
      cursor: pointer;
      font: inherit;
      font-size: 0.8rem;
      font-weight: 500;
    }}
    .lang-pill.on {{
      background: var(--ink);
      color: #ffffff;
      border-color: var(--ink);
    }}
    .sig-box {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 0.6rem;
      padding: 0.55rem 0.75rem;
      background: #ffffff;
      border: 1px solid var(--line);
      border-radius: 8px;
      margin-bottom: 0.75rem;
    }}
    .sig-code {{
      margin: 0;
      padding: 0;
      border: none;
      background: transparent;
      font-size: 0.84rem;
      flex: 1;
      overflow-x: auto;
    }}
    .param-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
      gap: 0.65rem;
      margin-bottom: 0.75rem;
    }}
    .param-field {{
      display: flex;
      flex-direction: column;
      gap: 0.3rem;
      font-size: 0.82rem;
    }}
    .param-meta {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 0.4rem;
    }}
    .param-field textarea {{
      padding: 0.4rem 0.6rem;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: #ffffff;
      color: var(--ink);
      font-family: "JetBrains Mono", monospace;
      font-size: 0.82rem;
      line-height: 1.45;
      resize: vertical;
      min-height: 2.6rem;
      outline: none;
    }}
    .param-field textarea:focus {{ border-color: var(--link); }}
    .call-box {{
      display: flex;
      align-items: center;
      gap: 0.6rem;
      padding: 0.45rem 0.75rem;
      background: #ffffff;
      border: 1px solid var(--line);
      border-radius: 8px;
      flex-wrap: wrap;
    }}
    .call-label {{
      font-size: 0.76rem;
      font-weight: 600;
      color: var(--muted);
      text-transform: uppercase;
    }}
    .call-preview {{
      flex: 1;
      background: transparent;
      padding: 0;
      font-size: 0.83rem;
      white-space: pre-wrap;
      word-break: break-word;
      overflow-x: auto;
    }}
    .muted-note {{ color: var(--muted); font-size: 0.82rem; }}
    {PYGMENTS_CSS}
    @media (max-width: 640px) {{
      body {{ padding: 0.75rem 0.6rem 2rem; }}
      main {{ padding: 1.15rem 1rem 1.5rem; }}
      h1 {{ font-size: 1.35rem; }}
    }}
  </style>
</head>
<body>
  <main>
    <header class="topbar">
      <nav class="breadcrumb" aria-label="Breadcrumb">
        <a href="../../../../index.html">Portfolio</a>
        <span class="sep">/</span>
        <a href="../../../index.html">coding</a>
        <span class="sep">/</span>
        <a href="../../index.html">{html.escape(level)}</a>
        <span class="sep">/</span>
        <span>{html.escape(tag)}</span>
        <span class="sep">/</span>
        <strong>{html.escape(question_slug)}</strong>
      </nav>
      <div class="nav-links">
        <a class="pill-link" href="README.md">README.md</a>
        <a class="pill-link" href="../../../../index.html">Home</a>
      </div>
    </header>

    <h1>{html.escape(title)}</h1>
    <div class="badges">{badges_html}</div>
    {complexity_html}
    {sig_studio_html}

    <article id="readme-content">
      {rendered_md}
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
</body>
</html>
"""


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


def _extract_focus_text(qdir: Path, body: str) -> str:
    """Use title, Data Structures, Solving Direction, Sub-problems, and Go code for classification."""
    sections = []
    # Strip Related Problems so cross-links don't pollute tags
    trimmed = re.split(r"^##\s+Related\s+Problems\b", body, flags=re.MULTILINE)[0]
    sections.append(trimmed)
    for gf in qdir.glob("*.go"):
        sections.append(gf.read_text(encoding="utf-8"))
    return (qdir.name + "\n" + "\n".join(sections)).lower()


def classify_ds_algo(qdir: Path, body: str) -> tuple[list[str], list[str]]:
    text = _extract_focus_text(qdir, body)
    ds_list = [name for name, pat in DS_RULES if re.search(pat, text)]
    algo_list = [name for name, pat in ALGO_RULES if re.search(pat, text)]
    if not ds_list:
        ds_list = ["Array / Slice"]
    if not algo_list:
        algo_list = ["Linear Scan"]
    return ds_list, algo_list


def build_root_index(records: list[dict], fixed_level: str | None = None) -> str:
    if fixed_level:
        filtered_records = [
            {**r, "href": r["href"].split("/", 1)[1]}
            for r in records
            if r["level"] == fixed_level
        ]
        page_title = f"Coding Questions ({fixed_level.title()}) — Shuk Liu"
        heading = f"Coding Questions — {fixed_level.title()}"
        favicon_href = "../../../assets/images/profile/shuk-profile.jpg"
        level_nav_html = (
            '<div class="level-filter">'
            '<a class="level-link" href="../index.html">All</a>'
            + "".join(
                f'<a class="level-link{" on" if lvl == fixed_level else ""}" href="../{lvl}/index.html">{lvl.title()}</a>'
                for lvl in LEVELS
            )
            + "</div>"
        )
    else:
        filtered_records = records
        page_title = "Coding Questions — Shuk Liu"
        heading = "Coding Questions"
        favicon_href = "../../assets/images/profile/shuk-profile.jpg"
        level_nav_html = (
            '<div class="level-filter" id="level-filter">'
            '<button type="button" class="on" data-level="all">All</button>'
            '<button type="button" data-level="easy">Easy</button>'
            '<button type="button" data-level="medium">Medium</button>'
            '<button type="button" data-level="hard">Hard</button>'
            "</div>"
        )

    data_json = json.dumps(filtered_records, ensure_ascii=False)
    base_prefix = "../" if fixed_level else ""
    ds_hrefs_json = json.dumps({k: get_ds_href(k, base_prefix) for k in DS_CATALOG if k != "Range & Probabilistic"}, ensure_ascii=False)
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
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <style>
    :root {{
      --bg: #f7f6f2;
      --card: #ffffff;
      --ink: #1f2933;
      --muted: #5c6b76;
      --line: #e6e2d8;
      --header: #f3f1eb;
      --link: #1a5f8a;
      --link-hover: #0f3f5c;
      --accent: #c45c26;
      --accent-bg: #fdf1eb;
      --ok: #256d4f;
      --ok-bg: #eaf4ec;
      --warn: #8a5a00;
      --warn-bg: #fef6dc;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      padding: 1.75rem 1.25rem 3rem;
      font-family: "Montserrat", "Segoe UI", "PingFang TC", "Noto Sans TC", sans-serif;
      background: var(--bg);
      color: var(--ink);
      line-height: 1.5;
    }}
    main {{
      max-width: 1180px;
      margin: 0 auto;
      background: var(--card);
      border: 1px solid var(--line);
      border-radius: 14px;
      padding: 1.5rem 1.75rem 1.75rem;
      box-shadow: 0 8px 24px rgba(31, 41, 51, 0.05);
    }}
    a {{ color: var(--link); text-decoration: none; }}
    a:hover {{ color: var(--link-hover); text-decoration: underline; }}
    .topbar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 0.75rem;
      margin-bottom: 1rem;
    }}
    h1 {{ margin: 0; font-size: 1.45rem; font-weight: 700; }}
    .count {{ font-size: 0.88rem; color: var(--muted); }}
    .filters {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.65rem;
      align-items: center;
      margin-bottom: 1rem;
      padding-bottom: 1rem;
      border-bottom: 1px solid var(--line);
    }}
    .level-filter {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.35rem;
    }}
    .level-filter button, .level-filter a.level-link {{
      padding: 0.36rem 0.78rem;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: var(--card);
      color: var(--ink);
      cursor: pointer;
      font: inherit;
      font-size: 0.83rem;
      font-weight: 500;
      text-decoration: none;
    }}
    .level-filter button.on, .level-filter a.level-link.on {{
      background: var(--ink);
      color: #ffffff;
      border-color: var(--ink);
    }}
    .filter-select {{
      padding: 0.38rem 0.68rem;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: var(--card);
      color: var(--ink);
      font: inherit;
      font-size: 0.83rem;
      outline: none;
    }}
    .reset-btn {{
      padding: 0.36rem 0.75rem;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: #faf8f3;
      color: var(--muted);
      cursor: pointer;
      font: inherit;
      font-size: 0.82rem;
    }}
    .reset-btn:hover {{ color: var(--ink); background: var(--header); }}
    .table-wrap {{ overflow-x: auto; }}
    table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 0.88rem;
    }}
    th, td {{
      padding: 0.6rem 0.75rem;
      border-bottom: 1px solid var(--line);
      text-align: left;
      vertical-align: middle;
    }}
    th {{
      background: var(--header);
      font-weight: 600;
      font-size: 0.8rem;
      text-transform: uppercase;
      letter-spacing: 0.03em;
      color: var(--muted);
    }}
    tbody tr:hover {{ background: #faf8f3; }}
    .badge {{
      display: inline-block;
      font-size: 0.73rem;
      font-weight: 600;
      padding: 0.14rem 0.55rem;
      border-radius: 999px;
      border: 1px solid var(--line);
      white-space: nowrap;
    }}
    .badge-easy {{ background: var(--ok-bg); color: var(--ok); border-color: #c5e3cd; }}
    .badge-medium {{ background: var(--warn-bg); color: var(--warn); border-color: #f2dfa3; }}
    .badge-hard {{ background: var(--accent-bg); color: var(--accent); border-color: #f3cbb8; }}
    .q-title {{ font-weight: 600; }}
    .q-num {{
      margin-left: 0.4rem;
      font-family: "JetBrains Mono", monospace;
      font-size: 0.75rem;
      color: var(--muted);
    }}
    .tag-list {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.3rem;
    }}
    .tag-pill {{
      display: inline-block;
      font-size: 0.73rem;
      padding: 0.12rem 0.48rem;
      border-radius: 5px;
      background: #f3f1eb;
      color: var(--ink);
      white-space: nowrap;
    }}
    .tag-ds {{ background: #eef4f8; color: var(--link); }}
    .tag-algo {{ background: #f3f1eb; color: #3d4852; }}
    .empty {{
      text-align: center;
      padding: 2rem 1rem;
      color: var(--muted);
    }}
    @media (max-width: 640px) {{
      body {{ padding: 0.75rem 0.6rem 2rem; }}
      main {{ padding: 1rem; }}
    }}
  </style>
</head>
<body>
  <main>
    <div class="topbar">
      <h1>{html.escape(heading)}</h1>
      <span class="count" id="count"></span>
    </div>

    <div class="filters">
      {level_nav_html}
      <select class="filter-select" id="company-filter" aria-label="Filter by company">
        <option value="all">All companies</option>
      </select>
      <select class="filter-select" id="ds-filter" aria-label="Filter by data structure">
        <option value="all">All data structures</option>
      </select>
      <select class="filter-select" id="algo-filter" aria-label="Filter by algorithm">
        <option value="all">All algorithms</option>
      </select>
      <button type="button" class="reset-btn" id="reset-btn">Reset</button>
    </div>

    <div class="table-wrap">
      <table>
        <thead>
          <tr>
            <th>Level</th>
            <th>Question</th>
            <th>Companies</th>
            <th>DS / Algo</th>
          </tr>
        </thead>
        <tbody id="tbody"></tbody>
      </table>
    </div>
  </main>

  <script>
    const QUESTIONS = {data_json};
    const DS_HREFS = {ds_hrefs_json};
    const ALGO_HREFS = {algo_hrefs_json};

    const state = {{
      level: 'all',
      company: 'all',
      ds: 'all',
      algo: 'all',
    }};

    const levelFilter = document.getElementById('level-filter');
    const companySel = document.getElementById('company-filter');
    const dsSel = document.getElementById('ds-filter');
    const algoSel = document.getElementById('algo-filter');
    const resetBtn = document.getElementById('reset-btn');
    const tbody = document.getElementById('tbody');
    const countEl = document.getElementById('count');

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
      const filtered = QUESTIONS.filter((q) => {{
        if (state.level !== 'all' && q.level !== state.level) return false;
        if (state.company !== 'all' && !q.companies.includes(state.company)) return false;
        if (state.ds !== 'all' && !q.ds.includes(state.ds)) return false;
        if (state.algo !== 'all' && !q.algo.includes(state.algo)) return false;
        return true;
      }});

      countEl.textContent = `Showing ${{filtered.length}} / ${{QUESTIONS.length}}`;

      if (filtered.length === 0) {{
        tbody.innerHTML = '<tr><td colspan="4" class="empty">No matching questions.</td></tr>';
        return;
      }}

      tbody.innerHTML = filtered.map((q) => {{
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

    companySel.addEventListener('change', () => {{ state.company = companySel.value; render(); }});
    dsSel.addEventListener('change', () => {{ state.ds = dsSel.value; render(); }});
    algoSel.addEventListener('change', () => {{ state.algo = algoSel.value; render(); }});

    resetBtn.addEventListener('click', () => {{
      state.level = 'all';
      state.company = 'all';
      state.ds = 'all';
      state.algo = 'all';
      if (levelFilter) {{
        levelFilter.querySelectorAll('button').forEach((b) => b.classList.toggle('on', b.dataset.level === 'all'));
      }}
      companySel.value = 'all';
      dsSel.value = 'all';
      algoSel.value = 'all';
      render();
    }});

    render();
  </script>
</body>
</html>
"""


def render_question_table(questions: list[dict], href_prefix: str) -> str:
    if not questions:
        return '<p class="muted-note">No tagged questions in this category yet.</p>'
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
            f"<tr>"
            f'<td><span class="badge badge-{lvl}">{lvl.upper()}</span></td>'
            f'<td><a class="q-title" href="{html.escape(href_prefix + q["href"])}">{html.escape(q["title"])}</a>{num}</td>'
            f'<td><div class="tag-list">{comp}</div></td>'
            f"</tr>"
        )
    return (
        '<div class="table-wrap"><table>'
        "<thead><tr><th>Level</th><th>Question</th><th>Companies</th></tr></thead>"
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
) -> str:
    jumps = "".join(
        f'<a class="pill-link" href="#{html.escape(slug)}">{html.escape(label)}</a>'
        for slug, label in jump_links
    )
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="referrer" content="no-referrer" />
  <title>{html.escape(title)} — Coding Practice</title>
  <link rel="icon" type="image/jpeg" href="{favicon_href}" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <style>
    :root {{
      --bg: #f7f6f2;
      --card: #ffffff;
      --ink: #1f2933;
      --muted: #5c6b76;
      --line: #e6e2d8;
      --header: #f3f1eb;
      --link: #1a5f8a;
      --link-hover: #0f3f5c;
      --accent: #c45c26;
      --accent-bg: #fdf1eb;
      --ok: #256d4f;
      --ok-bg: #eaf4ec;
      --warn: #8a5a00;
      --warn-bg: #fef6dc;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      padding: 1.75rem 1.25rem 3.5rem;
      font-family: "Montserrat", "Segoe UI", "PingFang TC", "Noto Sans TC", sans-serif;
      background: var(--bg);
      color: var(--ink);
      line-height: 1.65;
    }}
    main {{
      max-width: 1100px;
      margin: 0 auto;
      background: var(--card);
      border: 1px solid var(--line);
      border-radius: 14px;
      padding: 1.75rem 2rem 2.25rem;
      box-shadow: 0 8px 24px rgba(31, 41, 51, 0.05);
    }}
    a {{ color: var(--link); text-decoration: none; }}
    a:hover {{ color: var(--link-hover); text-decoration: underline; }}
    .topbar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 0.75rem;
      padding-bottom: 0.9rem;
      border-bottom: 1px solid var(--line);
      margin-bottom: 1.25rem;
      font-size: 0.85rem;
      color: var(--muted);
    }}
    .breadcrumb {{ display: flex; flex-wrap: wrap; align-items: center; gap: 0.4rem; }}
    .breadcrumb span.sep {{ color: #b0b8c0; }}
    .nav-links {{ display: flex; gap: 0.55rem; flex-wrap: wrap; }}
    .pill-link {{
      padding: 0.25rem 0.65rem;
      border: 1px solid var(--line);
      border-radius: 999px;
      background: #faf8f3;
      font-size: 0.82rem;
    }}
    .pill-link:hover {{ background: var(--header); text-decoration: none; }}
    h1 {{ margin: 0 0 0.35rem; font-size: 1.6rem; font-weight: 700; }}
    .subtitle {{ margin: 0 0 1rem; color: var(--muted); font-size: 0.93rem; }}
    .jump-bar {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.4rem;
      margin-bottom: 1.5rem;
      padding-bottom: 1rem;
      border-bottom: 1px solid var(--line);
    }}
    .domain-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
      gap: 0.85rem;
      margin-bottom: 1.75rem;
    }}
    .domain-card {{
      display: block;
      padding: 1rem 1.1rem;
      border: 1px solid var(--line);
      border-radius: 10px;
      background: #faf8f3;
      color: var(--ink);
    }}
    .domain-card:hover {{
      border-color: var(--link);
      background: #ffffff;
      text-decoration: none;
    }}
    .domain-card h3 {{ margin: 0 0 0.3rem; font-size: 1.02rem; color: var(--link); }}
    .domain-card p {{ margin: 0 0 0.45rem; font-size: 0.84rem; color: var(--muted); }}
    .domain-meta {{ font-size: 0.76rem; font-family: "JetBrains Mono", monospace; color: var(--ink); }}
    .def-section {{
      padding: 1.25rem 0 1.5rem;
      border-bottom: 1px solid var(--line);
      scroll-margin-top: 1rem;
    }}
    .def-section:last-of-type {{ border-bottom: none; }}
    .def-section h2 {{
      margin: 0 0 0.45rem;
      font-size: 1.25rem;
      font-weight: 700;
      display: flex;
      align-items: center;
      gap: 0.6rem;
      flex-wrap: wrap;
    }}
    .def-meta {{
      margin: 0.5rem 0 0.9rem;
      padding: 0.65rem 0.9rem;
      background: #faf8f3;
      border: 1px solid var(--line);
      border-radius: 8px;
      font-size: 0.86rem;
    }}
    .def-meta div {{ margin: 0.2rem 0; }}
    .muted-note {{ color: var(--muted); font-size: 0.86rem; }}
    .table-wrap {{ overflow-x: auto; margin-top: 0.75rem; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 0.86rem; }}
    th, td {{ padding: 0.5rem 0.7rem; border-bottom: 1px solid var(--line); text-align: left; vertical-align: middle; }}
    th {{ background: var(--header); font-weight: 600; font-size: 0.78rem; text-transform: uppercase; color: var(--muted); }}
    tbody tr:hover {{ background: #faf8f3; }}
    .badge {{
      display: inline-block;
      font-size: 0.72rem;
      font-weight: 600;
      padding: 0.12rem 0.5rem;
      border-radius: 999px;
      border: 1px solid var(--line);
      white-space: nowrap;
    }}
    .badge-easy {{ background: var(--ok-bg); color: var(--ok); border-color: #c5e3cd; }}
    .badge-medium {{ background: var(--warn-bg); color: var(--warn); border-color: #f2dfa3; }}
    .badge-hard {{ background: var(--accent-bg); color: var(--accent); border-color: #f3cbb8; }}
    .badge-count {{ background: #eef4f8; color: var(--link); border-color: #cde0ec; }}
    .q-title {{ font-weight: 600; }}
    .q-num {{ margin-left: 0.4rem; font-family: "JetBrains Mono", monospace; font-size: 0.75rem; color: var(--muted); }}
    .tag-list {{ display: flex; flex-wrap: wrap; gap: 0.3rem; }}
    .tag-pill {{
      display: inline-block;
      font-size: 0.72rem;
      padding: 0.1rem 0.45rem;
      border-radius: 5px;
      background: #f3f1eb;
      color: var(--ink);
    }}
    .source-section {{ margin-top: 1rem; }}
    .code-tabs {{ display: flex; flex-wrap: wrap; gap: 0.4rem; margin-bottom: 0.5rem; }}
    .code-tab {{
      font-family: "JetBrains Mono", monospace;
      font-size: 0.78rem;
      padding: 0.3rem 0.65rem;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: #faf8f3;
      color: var(--ink);
      cursor: pointer;
    }}
    .code-tab.active {{ background: var(--ink); color: #ffffff; border-color: var(--ink); }}
    .code-panel {{ display: none; border: 1px solid var(--line); border-radius: 8px; overflow: hidden; }}
    .code-panel.active {{ display: block; }}
    .code-toolbar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 0.4rem 0.8rem;
      background: var(--header);
      border-bottom: 1px solid var(--line);
      font-family: "JetBrains Mono", monospace;
      font-size: 0.76rem;
      color: var(--muted);
    }}
    .copy-btn {{
      font-family: inherit;
      font-size: 0.74rem;
      padding: 0.18rem 0.55rem;
      border: 1px solid var(--line);
      border-radius: 5px;
      background: #ffffff;
      color: var(--ink);
      cursor: pointer;
    }}
    .code-body pre {{
      margin: 0;
      padding: 0.85rem 1rem;
      overflow-x: auto;
      font-family: "JetBrains Mono", monospace;
      font-size: 0.82rem;
      line-height: 1.5;
      background: #faf8f3;
    }}
    {PYGMENTS_CSS}
    @media (max-width: 640px) {{
      body {{ padding: 0.75rem 0.6rem 2rem; }}
      main {{ padding: 1.15rem 1rem 1.5rem; }}
    }}
  </style>
</head>
<body>
  <main>
    <header class="topbar">
      <nav class="breadcrumb" aria-label="Breadcrumb">{breadcrumb_html}</nav>
      <div class="nav-links">{extra_nav_html}</div>
    </header>
    <h1>{html.escape(title)}</h1>
    <p class="subtitle">{html.escape(subtitle)}</p>
    <div class="jump-bar">{jumps}</div>
    {sections_html}
  </main>
  {CODE_TAB_JS}
</body>
</html>
"""


def build_data_structure_index(records: list[dict]) -> str:
    ds_dir = CODING_ROOT / "pkg" / "data_structure"
    jump_links = [(info["slug"], name) for name, info in DS_CATALOG.items()]
    sections = []

    for name, info in DS_CATALOG.items():
        slug = info["slug"]
        matching = [q for q in records if name in q["ds"]]
        go_paths = [ds_dir / fname for fname in info["files"] if (ds_dir / fname).is_file()]
        go_html = render_go_tabs(go_paths, prefix=f"ds-{slug}", heading="") if go_paths else ""
        q_html = render_question_table(matching, "../../") if name != "Range & Probabilistic" else ""
        count_badge = f'<span class="badge badge-count">{len(matching)} questions</span>' if name != "Range & Probabilistic" else ""

        sections.append(
            f'<section class="def-section" id="{html.escape(slug)}">'
            f"<h2>{html.escape(name)} {count_badge}</h2>"
            f'<p>{html.escape(info["summary"])}</p>'
            f'<div class="def-meta">'
            f'<div><strong>Complexity:</strong> <code>{html.escape(info["complexity"])}</code></div>'
            f'<div><strong>When to use:</strong> {html.escape(info["when"])}</div>'
            f"</div>"
            f"{go_html}"
            f"{q_html}"
            f"</section>"
        )

    breadcrumb = (
        '<a href="../../../../index.html">Portfolio</a>'
        '<span class="sep">/</span>'
        '<a href="../../index.html">coding</a>'
        '<span class="sep">/</span>'
        "<strong>data_structure</strong>"
    )
    nav = '<a class="pill-link" href="../../index.html">All Questions</a><a class="pill-link" href="../algo/index.html">Algorithms</a>'
    return build_reference_page(
        title="Data Structures",
        subtitle="Core data structures, Go reference implementations in pkg/data_structure, and matching coding questions.",
        breadcrumb_html=breadcrumb,
        favicon_href="../../../../assets/images/profile/shuk-profile.jpg",
        jump_links=jump_links,
        sections_html="".join(sections),
        extra_nav_html=nav,
    )


def build_algo_domain_index(domain: str, records: list[dict]) -> str:
    info = ALGO_DOMAIN_CATALOG[domain]
    domain_dir = CODING_ROOT / "pkg" / "algo" / domain
    algos = info["algos"]
    jump_links = [(a["slug"], name) for name, a in algos.items()]
    jump_links.append(("go-impl", "Go Implementations"))

    sections = []
    for name, ainfo in algos.items():
        slug = ainfo["slug"]
        matching = [q for q in records if name in q["algo"]]
        sections.append(
            f'<section class="def-section" id="{html.escape(slug)}">'
            f'<h2>{html.escape(name)} <span class="badge badge-count">{len(matching)} questions</span></h2>'
            f'<p>{html.escape(ainfo["summary"])}</p>'
            f"{render_question_table(matching, '../../../')}"
            f"</section>"
        )

    go_files = sorted(p for p in domain_dir.glob("*.go") if p.is_file())
    if go_files:
        sections.append(
            f'<section class="def-section" id="go-impl">'
            f'<h2>Go Reference Implementations (<code>pkg/algo/{html.escape(domain)}</code>)</h2>'
            f'{render_go_tabs(go_files, prefix=f"algo-{domain}", heading="")}'
            f"</section>"
        )

    breadcrumb = (
        '<a href="../../../../../index.html">Portfolio</a>'
        '<span class="sep">/</span>'
        '<a href="../../../index.html">coding</a>'
        '<span class="sep">/</span>'
        '<a href="../index.html">algo</a>'
        '<span class="sep">/</span>'
        f"<strong>{html.escape(domain)}</strong>"
    )
    nav = '<a class="pill-link" href="../../../index.html">All Questions</a><a class="pill-link" href="../index.html">All Algos</a><a class="pill-link" href="../../data_structure/index.html">Data Structures</a>'
    return build_reference_page(
        title=info["title"],
        subtitle=f'{info["summary"]} Typical complexity: {info["complexity"]}.',
        breadcrumb_html=breadcrumb,
        favicon_href="../../../../../assets/images/profile/shuk-profile.jpg",
        jump_links=jump_links,
        sections_html="".join(sections),
        extra_nav_html=nav,
    )


def build_algo_root_index(records: list[dict]) -> str:
    cards = []
    for domain, info in ALGO_DOMAIN_CATALOG.items():
        domain_algos = set(info["algos"].keys())
        q_count = sum(1 for q in records if any(a in domain_algos for a in q["algo"]))
        go_count = len(list((CODING_ROOT / "pkg" / "algo" / domain).glob("*.go")))
        cards.append(
            f'<a class="domain-card" href="{html.escape(domain)}/index.html">'
            f'<h3>{html.escape(info["title"])}</h3>'
            f'<p>{html.escape(info["summary"])}</p>'
            f'<div class="domain-meta">{q_count} questions · {go_count} Go files</div>'
            f"</a>"
        )

    jump_links = [(info["slug"], name) for name, info in GENERAL_ALGOS.items()]
    sections = [f'<div class="domain-grid">{"".join(cards)}</div>']
    for name, ginfo in GENERAL_ALGOS.items():
        slug = ginfo["slug"]
        matching = [q for q in records if name in q["algo"]]
        sections.append(
            f'<section class="def-section" id="{html.escape(slug)}">'
            f'<h2>{html.escape(name)} <span class="badge badge-count">{len(matching)} questions</span></h2>'
            f'<p>{html.escape(ginfo["summary"])}</p>'
            f"{render_question_table(matching, '../../')}"
            f"</section>"
        )

    breadcrumb = (
        '<a href="../../../../index.html">Portfolio</a>'
        '<span class="sep">/</span>'
        '<a href="../../index.html">coding</a>'
        '<span class="sep">/</span>'
        "<strong>algo</strong>"
    )
    nav = '<a class="pill-link" href="../../index.html">All Questions</a><a class="pill-link" href="../data_structure/index.html">Data Structures</a>'
    return build_reference_page(
        title="Algorithms",
        subtitle="Algorithm packages under pkg/algo, general problem-solving patterns, and matching coding questions.",
        breadcrumb_html=breadcrumb,
        favicon_href="../../../../assets/images/profile/shuk-profile.jpg",
        jump_links=jump_links,
        sections_html="".join(sections),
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
            if not qdir.is_dir() or not (qdir / "README.md").is_file():
                continue
            out_path = qdir / "index.html"
            out_path.write_text(build_html(qdir), encoding="utf-8")
            count += 1

            rel_parts = qdir.relative_to(CODING_ROOT).parts
            level, tag, question_slug = rel_parts
            readme_text = (qdir / "README.md").read_text(encoding="utf-8")
            fm, body = parse_frontmatter(readme_text)
            title, _ = extract_title(body, question_slug)
            ds_list, algo_list = classify_ds_algo(qdir, body)

            companies: list[str] = []
            if fm.get("company"):
                companies.append(str(fm["company"]))
            elif tag not in ("leetcode", "hackerrank", "general"):
                companies.append(tag)

            records.append(
                {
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

    (CODING_ROOT / "pkg" / "data_structure" / "index.html").write_text(
        build_data_structure_index(records), encoding="utf-8"
    )
    (CODING_ROOT / "pkg" / "algo" / "index.html").write_text(
        build_algo_root_index(records), encoding="utf-8"
    )
    for domain in ALGO_DOMAIN_CATALOG:
        domain_dir = CODING_ROOT / "pkg" / "algo" / domain
        if domain_dir.is_dir():
            (domain_dir / "index.html").write_text(
                build_algo_domain_index(domain, records), encoding="utf-8"
            )

    print(
        f"Generated {count} question pages + root/level indexes + data_structure/index.html + {len(ALGO_DOMAIN_CATALOG) + 1} algo pages."
    )


if __name__ == "__main__":
    main()
