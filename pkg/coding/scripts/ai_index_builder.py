#!/usr/bin/env python3
"""Generate self-contained index.html for pkg/career-roadmap/ai/docs/ and each of its 13 chapters."""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

from generate_question_index import (
    PYGMENTS_CSS,
    extract_title,
    parse_frontmatter,
    render_markdown_with_assets,
)

CODING_ROOT = Path(__file__).resolve().parent.parent
AI_ROOT = CODING_ROOT.parent / "career-roadmap" / "ai" / "docs"

CHAPTER_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+\.md)\)")
TOPIC_TABLE_ROW_RE = re.compile(
    r"^\|\s*(\d+)\s*\|\s*\[([^\]]+)\]\(([^)]+)/README\.md\)\s*\|\s*([^|]+)\|"
)


def parse_ai_readme_summaries(readme_path: Path) -> dict[str, str]:
    """Extract per-topic Chinese summaries from pkg/ai/README.md."""
    summaries: dict[str, str] = {}
    if not readme_path.is_file():
        return summaries
    in_zh_section = False
    for line in readme_path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## 主題中文說明"):
            in_zh_section = True
            continue
        if in_zh_section and line.startswith("## "):
            break
        if in_zh_section:
            m = TOPIC_TABLE_ROW_RE.match(line.strip())
            if m:
                slug = m.group(3).strip()
                summaries[slug] = m.group(4).strip()
    return summaries


def load_chapter_questions(chapter_dir: Path) -> list[dict]:
    """Load all question markdown files in a chapter, ordered by chapter README.md."""
    readme_order: list[str] = []
    readme_path = chapter_dir / "README.md"
    if readme_path.is_file():
        for line in readme_path.read_text(encoding="utf-8").splitlines():
            if line.startswith("| ["):
                m = CHAPTER_LINK_RE.search(line)
                if m:
                    readme_order.append(m.group(2).strip())

    order_map = {fname: idx for idx, fname in enumerate(readme_order)}
    md_files = [
        p for p in chapter_dir.glob("*.md") if p.is_file() and p.name != "README.md"
    ]
    md_files.sort(key=lambda p: (order_map.get(p.name, 10**9), p.name))

    questions: list[dict] = []
    for p in md_files:
        raw = p.read_text(encoding="utf-8")
        fm, body = parse_frontmatter(raw)
        h1_title, body_no_h1 = extract_title(body, p.stem)
        title = str(fm.get("title") or h1_title).strip()
        asked_at = [str(c) for c in (fm.get("asked_at") or []) if c]
        has_answer = "## Answer" in body_no_h1
        rendered_html, _, has_math = render_markdown_with_assets(body_no_h1)
        qid = str(fm.get("id") or f"{chapter_dir.name}-{p.stem}")
        questions.append(
            {
                "id": qid,
                "filename": p.name,
                "title": title,
                "asked_at": asked_at,
                "has_answer": has_answer,
                "has_math": has_math,
                "rendered_html": rendered_html,
            }
        )
    return questions


def _chapter_sort_key(chapter_dir: Path) -> tuple[int, str]:
    prefix = chapter_dir.name.split(".", 1)[0]
    return (int(prefix) if prefix.isdigit() else 999, chapter_dir.name)


def _format_chapter_title(chapter_dir: Path) -> tuple[str, str]:
    """Return (number_str, human_title) from chapter README or directory name."""
    num = chapter_dir.name.split(".", 1)[0]
    readme_path = chapter_dir / "README.md"
    if readme_path.is_file():
        _, body = parse_frontmatter(readme_path.read_text(encoding="utf-8"))
        title, _ = extract_title(body, chapter_dir.name)
        return num, title
    slug_part = chapter_dir.name.split(".", 1)[-1]
    return num, slug_part.replace("-", " ").title()


COMMON_CSS = f"""    :root {{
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
      font-family: "Montserrat", "Noto Sans TC", "PingFang TC", "Segoe UI", sans-serif;
      background: var(--bg);
      color: var(--ink);
      line-height: 1.8;
    }}
    h1, h2, h3, h4 {{ font-family: "Noto Serif TC", "Noto Sans TC", serif; }}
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
    .breadcrumb {{ display: flex; flex-wrap: wrap; align-items: center; gap: 0.4rem; font-size: 0.88rem; font-weight: 500; }}
    .breadcrumb span.sep {{ color: #b0b8c0; }}
    .breadcrumb strong {{ color: var(--ink); font-weight: 600; }}
    .nav-links {{ display: flex; gap: 0.55rem; flex-wrap: wrap; }}
    .pill-link {{
      padding: 0.25rem 0.65rem;
      border: 1px solid var(--line);
      border-radius: 999px;
      background: #faf8f3;
      font-size: 0.82rem;
    }}
    .pill-link:hover {{ background: var(--header); text-decoration: none; }}
    h1 {{ margin: 0 0 0.35rem; font-size: 1.55rem; font-weight: 700; }}
    .subtitle {{ margin: 0 0 1.25rem; color: var(--ink); font-size: 0.93rem; }}
    .tag-pill {{
      display: inline-block;
      font-size: 0.72rem;
      padding: 0.1rem 0.45rem;
      border-radius: 6px;
      background: #f3f1eb;
      color: var(--ink);
    }}
    .badge {{
      display: inline-block;
      font-size: 0.72rem;
      font-weight: 600;
      padding: 0.12rem 0.5rem;
      border-radius: 999px;
      border: 1px solid var(--line);
      white-space: nowrap;
    }}
    .badge-ok {{ background: var(--ok-bg); color: var(--ok); border-color: #c5e3cd; }}
    .badge-count {{ background: #eef4f8; color: var(--link); border-color: #cde0ec; }}
    {PYGMENTS_CSS}
    @media (max-width: 640px) {{
      body {{ padding: 0; }}
      main {{ border: 0; border-radius: 0; box-shadow: none; padding: 1rem 0.85rem 2.25rem; }}
    }}"""


def build_ai_root_index(chapters_data: list[dict]) -> str:
    total_q = sum(len(c["questions"]) for c in chapters_data)
    total_ans = sum(
        sum(1 for q in c["questions"] if q["has_answer"]) for c in chapters_data
    )
    company_counts: dict[str, int] = {}
    for c in chapters_data:
        for q in c["questions"]:
            for comp in q["asked_at"]:
                company_counts[comp] = company_counts.get(comp, 0) + 1

    cards = []
    for c in chapters_data:
        q_count = len(c["questions"])
        ans_count = sum(1 for q in c["questions"] if q["has_answer"])
        comp_count = len({comp for q in c["questions"] for comp in q["asked_at"]})
        meta = f"{q_count} questions · {ans_count} answered · {comp_count} companies"
        summary = c["summary"] or "AI engineering interview questions."
        cards.append(
            f'<a class="domain-card" href="{html.escape(c["slug"])}/index.html">'
            f'<h3>{html.escape(c["num"])}. {html.escape(c["title"])}</h3>'
            f'<p>{html.escape(summary)}</p>'
            f'<div class="domain-meta">{html.escape(meta)}</div>'
            f"</a>"
        )

    company_pills = "".join(
        f'<span class="tag-pill">{html.escape(comp)} <strong>({cnt})</strong></span>'
        for comp, cnt in sorted(company_counts.items(), key=lambda x: (-x[1], x[0]))
    )

    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="referrer" content="no-referrer" />
  <title>AI Engineering Interview Questions — Career Roadmap</title>
  <link rel="icon" type="image/jpeg" href="../../../../assets/images/profile/shuk-profile.jpg" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&family=Montserrat:wght@400;500;600;700&family=Noto+Sans+TC:wght@400;500;700&family=Noto+Serif+TC:wght@600;700&display=swap" rel="stylesheet" />
  <style>
{COMMON_CSS}
    .domain-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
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
    .domain-card p {{ margin: 0 0 0.45rem; font-size: 0.84rem; color: var(--ink); }}
    .domain-meta {{ font-size: 0.76rem; font-family: "JetBrains Mono", monospace; color: var(--ink); }}
    .company-section {{
      padding-top: 1.1rem;
      border-top: 1px solid var(--line);
    }}
    .company-section h2 {{ margin: 0 0 0.65rem; font-size: 1.1rem; font-weight: 700; }}
    .company-pills {{ display: flex; flex-wrap: wrap; gap: 0.4rem; }}
  </style>
</head>
<body>
  <main>
    <header class="topbar">
      <nav class="breadcrumb" aria-label="Breadcrumb">
        <a href="../../../../index.html">Portfolio</a>
        <span class="sep">/</span>
        <a href="../../index.html">career-roadmap</a>
        <span class="sep">/</span>
        <a href="../index.html">ai</a>
        <span class="sep">/</span>
        <strong>docs</strong>
      </nav>
      <div class="nav-links">
        <a class="pill-link" href="../index.html">← AI Career Roadmap</a>
        <a class="pill-link" href="../../../coding/index.html">All Coding</a>
        <a class="pill-link" href="../../../coding/data_structure/index.html">Data Structures</a>
        <a class="pill-link" href="../../../coding/algo/index.html">Algorithms</a>
      </div>
    </header>
    <h1>AI Engineering Interview Questions</h1>
    <p class="subtitle">{total_q} questions ({total_ans} with answers) across {len(chapters_data)} chapters — mirror of pallavi-shekhar/ai-engineering-interview-questions-company-wise.</p>
    <div class="domain-grid">{"".join(cards)}</div>
    <section class="company-section">
      <h2>Companies Covered <span class="badge badge-count">{len(company_counts)}</span></h2>
      <div class="company-pills">{company_pills}</div>
    </section>
  </main>
</body>
</html>
"""


def build_chapter_index(
    chapter: dict,
    prev_chapter: dict | None,
    next_chapter: dict | None,
) -> str:
    questions = chapter["questions"]
    has_math = any(q["has_math"] for q in questions)
    companies = sorted({c for q in questions for c in q["asked_at"]})

    katex_head = ""
    katex_script = ""
    if has_math:
        katex_head = (
            '  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" crossorigin="anonymous" />\n'
        )
        katex_script = """
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js" crossorigin="anonymous"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js" crossorigin="anonymous"
    onload="renderMathInElement(document.body, {delimiters:[{left:'$$',right:'$$',display:true},{left:'$',right:'$',display:false}]});"></script>"""

    nav_links = ['<a class="pill-link" href="../index.html">All AI Topics</a>']
    if prev_chapter:
        nav_links.append(
            f'<a class="pill-link" href="../{html.escape(prev_chapter["slug"])}/index.html">← Ch. {html.escape(prev_chapter["num"])}</a>'
        )
    if next_chapter:
        nav_links.append(
            f'<a class="pill-link" href="../{html.escape(next_chapter["slug"])}/index.html">Ch. {html.escape(next_chapter["num"])} →</a>'
        )
    nav_links.append('<a class="pill-link" href="../../index.html">AI Roadmap</a>')
    nav_links.append('<a class="pill-link" href="../../../../coding/index.html">All Coding</a>')

    company_options = "".join(
        f'<option value="{html.escape(c)}">{html.escape(c)}</option>' for c in companies
    )

    items_html = []
    for idx, q in enumerate(questions, 1):
        comp_attr = html.escape(",".join(q["asked_at"]))
        comp_pills = "".join(
            f'<span class="tag-pill">{html.escape(c)}</span>' for c in q["asked_at"]
        )
        ans_badge = '<span class="badge badge-ok">Answer</span>' if q["has_answer"] else ""
        items_html.append(
            f'<article class="q-item" data-qkey="{html.escape(q["id"])}" data-companies="{comp_attr}" data-answered="{"1" if q["has_answer"] else "0"}" data-title="{html.escape(q["title"].lower())}">'
            f'<div class="q-item-head">'
            f'<button type="button" class="q-status-btn" data-qkey="{html.escape(q["id"])}" aria-label="Status: empty"></button>'
            f'<details class="q-details">'
            f'<summary class="q-summary">'
            f'<span class="q-idx">{idx}.</span>'
            f'<span class="q-title">{html.escape(q["title"])}</span>'
            f'<span class="q-meta-inline">{ans_badge}{comp_pills}</span>'
            f"</summary>"
            f'<div class="q-body">'
            f'{q["rendered_html"]}'
            f'<div class="q-raw-link"><a href="{html.escape(Path(q["filename"]).with_suffix(".html").as_posix())}">Doc ({html.escape(q["filename"])})</a></div>'
            f"</div>"
            f"</details>"
            f"</div>"
            f"</article>"
        )

    subtitle = (
        f'{chapter["summary"]} · {len(questions)} questions'
        if chapter["summary"]
        else f'{len(questions)} questions'
    )

    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="referrer" content="no-referrer" />
  <title>{html.escape(chapter["num"])}. {html.escape(chapter["title"])} — AI Interview Questions</title>
  <link rel="icon" type="image/jpeg" href="../../../../../assets/images/profile/shuk-profile.jpg" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&family=Montserrat:wght@400;500;600;700&family=Noto+Sans+TC:wght@400;500;700&family=Noto+Serif+TC:wght@600;700&display=swap" rel="stylesheet" />
{katex_head}  <style>
{COMMON_CSS}
    .filters {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.6rem;
      align-items: center;
      margin-bottom: 1.1rem;
      padding-bottom: 1rem;
      border-bottom: 1px solid var(--line);
    }}
    .search-input, .filter-select {{
      padding: 0.36rem 0.65rem;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: var(--card);
      color: var(--ink);
      font: inherit;
      font-size: 0.83rem;
    }}
    .search-input {{ flex: 1 1 220px; min-width: 180px; }}
    .btn-lite {{
      padding: 0.36rem 0.72rem;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: #faf8f3;
      color: var(--ink);
      cursor: pointer;
      font: inherit;
      font-size: 0.82rem;
      font-weight: 500;
    }}
    .btn-lite:hover {{ background: var(--header); }}
    .count {{ font-size: 0.84rem; color: var(--muted); margin-left: auto; }}
    .q-list {{ display: flex; flex-direction: column; gap: 0.55rem; }}
    .q-item {{
      border: 1px solid var(--line);
      border-radius: 10px;
      background: #faf8f3;
      padding: 0.65rem 0.85rem;
    }}
    .q-item-head {{
      display: flex;
      align-items: flex-start;
      gap: 0.65rem;
    }}
    .q-status-btn {{
      flex: 0 0 auto;
      margin-top: 0.15rem;
      width: 1.45rem;
      height: 1.45rem;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      border-radius: 6px;
      border: 1.5px solid var(--line);
      background: #ffffff;
      cursor: pointer;
      font-size: 0.82rem;
      line-height: 1;
      padding: 0;
      color: transparent;
      user-select: none;
    }}
    .q-status-btn[data-status="checked"] {{
      background: var(--ok-bg);
      border-color: #9fd3b0;
      color: var(--ok);
    }}
    .q-status-btn[data-status="classic"] {{
      background: var(--warn-bg);
      border-color: #e6c365;
      color: var(--warn);
    }}
    .q-details {{ flex: 1 1 auto; min-width: 0; }}
    .q-summary {{
      cursor: pointer;
      list-style: none;
      display: flex;
      flex-wrap: wrap;
      align-items: baseline;
      gap: 0.4rem;
      font-size: 0.93rem;
    }}
    .q-summary::-webkit-details-marker {{ display: none; }}
    .q-idx {{
      font-family: "JetBrains Mono", monospace;
      font-size: 0.78rem;
      color: var(--muted);
    }}
    .q-title {{ font-weight: 600; color: var(--ink); }}
    .q-details[open] .q-title {{ color: var(--link); }}
    .q-meta-inline {{
      display: inline-flex;
      flex-wrap: wrap;
      gap: 0.3rem;
      margin-left: auto;
    }}
    .q-body {{
      margin-top: 0.75rem;
      padding: 0.85rem 1rem;
      background: #ffffff;
      border: 1px solid var(--line);
      border-radius: 8px;
      font-size: 0.88rem;
      overflow-x: auto;
    }}
    .q-body h2 {{ font-size: 1rem; margin: 0.85rem 0 0.35rem; }}
    .q-body h2:first-child {{ margin-top: 0; }}
    .q-body pre {{
      padding: 0.75rem 0.9rem;
      background: #faf8f3;
      border: 1px solid var(--line);
      border-radius: 6px;
      overflow-x: auto;
      font-family: "JetBrains Mono", monospace;
      font-size: 0.81rem;
    }}
    .q-body code {{
      font-family: "JetBrains Mono", monospace;
      font-size: 0.84em;
    }}
    .q-raw-link {{
      margin-top: 0.75rem;
      padding-top: 0.55rem;
      border-top: 1px solid var(--line);
      font-size: 0.78rem;
      font-family: "JetBrains Mono", monospace;
    }}
  </style>
</head>
<body>
  <main>
    <header class="topbar">
      <nav class="breadcrumb" aria-label="Breadcrumb">
        <a href="../../../../../index.html">Portfolio</a>
        <span class="sep">/</span>
        <a href="../../../index.html">career-roadmap</a>
        <span class="sep">/</span>
        <a href="../../index.html">ai</a>
        <span class="sep">/</span>
        <a href="../index.html">docs</a>
        <span class="sep">/</span>
        <strong>{html.escape(chapter["slug"])}</strong>
      </nav>
      <div class="nav-links">{"".join(nav_links)}</div>
    </header>
    <h1>{html.escape(chapter["num"])}. {html.escape(chapter["title"])}</h1>
    <p class="subtitle">{html.escape(subtitle)}</p>

    <div class="filters">
      <input type="search" class="search-input" id="search-input" placeholder="Search questions..." aria-label="Search questions" />
      <select class="filter-select" id="company-filter" aria-label="Filter by company">
        <option value="all">All companies</option>
        {company_options}
      </select>
      <select class="filter-select" id="status-filter" aria-label="Filter by status">
        <option value="all">All status</option>
        <option value="answered">Has Answer</option>
        <option value="empty">Empty</option>
        <option value="checked">Checked</option>
        <option value="classic">Classic</option>
      </select>
      <button type="button" class="btn-lite" id="toggle-all-btn">Expand All</button>
      <button type="button" class="btn-lite" id="reset-btn">Reset</button>
      <span class="count" id="count"></span>
    </div>

    <div class="q-list" id="q-list">
      {"".join(items_html)}
    </div>
  </main>

  <script>
    (function() {{
      const STATUS_ORDER = ['empty', 'checked', 'classic'];
      const STATUS_ICON = {{ empty: '', checked: '✓', classic: '★' }};
      function getStatus(key) {{
        try {{
          const v = localStorage.getItem('coding-ai-status:' + key);
          return STATUS_ORDER.includes(v) ? v : 'empty';
        }} catch (_) {{ return 'empty'; }}
      }}
      function setStatus(key, val) {{
        try {{
          if (val === 'empty') localStorage.removeItem('coding-ai-status:' + key);
          else localStorage.setItem('coding-ai-status:' + key, val);
        }} catch (_) {{}}
      }}
      function paintBtn(btn, st) {{
        btn.dataset.status = st;
        btn.textContent = STATUS_ICON[st];
        btn.title = 'Status: ' + st + ' (click to cycle)';
        btn.setAttribute('aria-label', 'Status: ' + st);
      }}

      const items = Array.from(document.querySelectorAll('.q-item'));
      const searchEl = document.getElementById('search-input');
      const compEl = document.getElementById('company-filter');
      const statusEl = document.getElementById('status-filter');
      const countEl = document.getElementById('count');
      const toggleBtn = document.getElementById('toggle-all-btn');
      const resetBtn = document.getElementById('reset-btn');
      let expandedAll = false;

      document.querySelectorAll('.q-status-btn[data-qkey]').forEach((btn) => {{
        paintBtn(btn, getStatus(btn.dataset.qkey));
        btn.addEventListener('click', () => {{
          const key = btn.dataset.qkey;
          const next = STATUS_ORDER[(STATUS_ORDER.indexOf(getStatus(key)) + 1) % STATUS_ORDER.length];
          setStatus(key, next);
          paintBtn(btn, next);
          if (statusEl.value !== 'all' && statusEl.value !== 'answered') applyFilters();
        }});
      }});

      function applyFilters() {{
        const q = searchEl.value.trim().toLowerCase();
        const comp = compEl.value;
        const st = statusEl.value;
        let visible = 0;
        items.forEach((item) => {{
          const title = item.dataset.title || '';
          const comps = item.dataset.companies ? item.dataset.companies.split(',') : [];
          const answered = item.dataset.answered === '1';
          const itemStatus = getStatus(item.dataset.qkey);
          let show = true;
          if (q && !title.includes(q)) show = false;
          if (show && comp !== 'all' && !comps.includes(comp)) show = false;
          if (show && st === 'answered' && !answered) show = false;
          if (show && (st === 'empty' || st === 'checked' || st === 'classic') && itemStatus !== st) show = false;
          item.style.display = show ? '' : 'none';
          if (show) visible++;
        }});
        countEl.textContent = `Showing ${{visible}} of ${{items.length}}`;
      }}

      searchEl.addEventListener('input', applyFilters);
      compEl.addEventListener('change', applyFilters);
      statusEl.addEventListener('change', applyFilters);
      toggleBtn.addEventListener('click', () => {{
        expandedAll = !expandedAll;
        items.forEach((item) => {{
          if (item.style.display !== 'none') {{
            const det = item.querySelector('.q-details');
            if (det) det.open = expandedAll;
          }}
        }});
        toggleBtn.textContent = expandedAll ? 'Collapse All' : 'Expand All';
      }});
      resetBtn.addEventListener('click', () => {{
        searchEl.value = '';
        compEl.value = 'all';
        statusEl.value = 'all';
        applyFilters();
      }});

      applyFilters();
    }})();
  </script>{katex_script}
</body>
</html>
"""


def generate_ai_indexes() -> tuple[int, int]:
    """Generate pkg/ai/index.html and all chapter index.html files.

    Returns (chapter_count, total_questions).
    """
    summaries = parse_ai_readme_summaries(AI_ROOT / "README.md")
    chapter_dirs = sorted(
        [d for d in AI_ROOT.iterdir() if d.is_dir() and d.name[0].isdigit()],
        key=_chapter_sort_key,
    )

    chapters_data: list[dict] = []
    for cdir in chapter_dirs:
        num, title = _format_chapter_title(cdir)
        questions = load_chapter_questions(cdir)
        chapters_data.append(
            {
                "dir": cdir,
                "slug": cdir.name,
                "num": num,
                "title": title,
                "summary": summaries.get(cdir.name, ""),
                "questions": questions,
            }
        )

    (AI_ROOT / "index.html").write_text(
        build_ai_root_index(chapters_data), encoding="utf-8"
    )

    for idx, ch in enumerate(chapters_data):
        prev_ch = chapters_data[idx - 1] if idx > 0 else None
        next_ch = chapters_data[idx + 1] if idx + 1 < len(chapters_data) else None
        (ch["dir"] / "index.html").write_text(
            build_chapter_index(ch, prev_ch, next_ch), encoding="utf-8"
        )

    total_q = sum(len(c["questions"]) for c in chapters_data)
    return len(chapters_data), total_q


if __name__ == "__main__":
    ch_count, q_count = generate_ai_indexes()
    print(f"Generated pkg/career-roadmap/ai/docs/index.html + {ch_count} chapter index.html files ({q_count} questions).")
