#!/usr/bin/env python3
"""Generate pkg/resume/jd/index.html: JD library table with filters and status picker."""
import json
import re
from pathlib import Path

JD = Path(__file__).resolve().parent.parent / "jd"
ICON = {
    "not_applied": "⬜",
    "shortlisted": "⭐",
    "applied": "📤",
    "screening": "🔎",
    "interviewing": "🗣️",
    "offer": "🎉",
    "rejected": "❌",
    "withdrawn": "↩️",
    "closed": "🔒",
}
STATUS_LABEL = {
    "not_applied": "未投遞",
    "shortlisted": "候選",
    "applied": "已投遞",
    "screening": "履歷篩選",
    "interviewing": "面試中",
    "offer": "錄取",
    "rejected": "婉拒",
    "withdrawn": "撤回",
    "closed": "已關閉",
}


def front(p: Path) -> dict:
    m = re.match(r"---\n(.*?)\n---", p.read_text(encoding="utf-8"), re.S)
    d = {}
    for line in (m.group(1).splitlines() if m else []):
        k, _, v = line.partition(":")
        if v.strip():
            d[k.strip()] = v.strip().strip('"')
    return d


def level_of(d: dict) -> str:
    t = d["title"].lower()
    rt = d.get("role_type", "").lower()
    if rt == "staff_ic" or re.search(r"\b(staff|principal)\b", t):
        return "staff"
    if re.search(r"\b(senior|sr\.?)\b", t):
        return "senior"
    if rt in ("manager", "lead", "director", "architect", "program_manager", "strategy_lead") or re.search(
        r"\b(lead|manager|director|architect|head)\b", t
    ):
        return "lead"
    return "junior"


def loc_of(txt: str) -> str:
    m = re.search(r"\|\s*地點[^|]*\|\s*([^|\n]+)", txt)
    loc = m.group(1).strip() if m else ""
    if "新加坡" in loc or "singapore" in loc.lower():
        return "新加坡"
    if "台北" in loc or "taipei" in loc.lower() or "台灣" in loc or "新竹" in loc:
        return "台灣"
    if "remote" in loc.lower() or "遠端" in loc:
        return "遠端"
    if "東京" in loc or "tokyo" in loc.lower():
        return "東京"
    if "美國" in loc or "menlo park" in loc.lower():
        return "美國"
    return "其他"


def applied_via(d: dict, txt: str) -> str:
    if d.get("status") != "applied":
        return ""
    if d.get("applied_via"):
        return d["applied_via"]
    m_log = re.search(r"## 投遞紀錄.*?\Z", txt, re.S)
    scope = m_log.group(0) if m_log else txt
    if "內推" in scope or "referral" in scope.lower():
        return "內推"
    if "HH" in scope or "獵頭" in scope or "headhunter" in scope.lower():
        return "HH"
    if "LinkedIn" in scope and ("投遞" in scope or "applied" in scope.lower()):
        return "LinkedIn"
    return "公司網站"


def strip_md(s: str) -> str:
    s = re.sub(r"`([^`]+)`", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    return re.sub(r"\s+", " ", s).strip()


def extract_details(txt: str) -> tuple[list[str], str, list[str]]:
    # 簡介: > `結論`: ...
    desc = ""
    m_desc = re.search(r">\s*`結論`[：:]\s*([^\n]+)", txt)
    if m_desc:
        desc = strip_md(m_desc.group(1))
        if len(desc) > 120:
            desc = desc[:117] + "..."

    # 基本需求: 硬性要求 (Must-have) bullets, fallback to 最低年資 / 學歷
    reqs = []
    m_req = re.search(r"`硬性要求[^`]*`[^\n]*\n(.*?)(?:\n`|\n##|\Z)", txt, re.S)
    if m_req:
        for line in m_req.group(1).splitlines():
            line = line.strip()
            if line.startswith("- "):
                reqs.append(strip_md(line[2:])[:90])
                if len(reqs) >= 4:
                    break
    if not reqs:
        m_min = re.search(r"\|\s*最低年資[^|]*\|\s*([^|\n]+)", txt)
        if m_min:
            reqs.append("年資: " + strip_md(m_min.group(1)))
        m_edu = re.search(r"\|\s*學歷要求[^|]*\|\s*([^|\n]+)", txt)
        if m_edu:
            reqs.append("學歷: " + strip_md(m_edu.group(1)))

    # 缺口: 不符合的部分 bullets
    gaps = []
    m_gap = re.search(r">\s*`不符合的部分`[：:]\s*\n(.*?)(?:\n>\s*`|\n##|\Z)", txt, re.S)
    if m_gap:
        for line in m_gap.group(1).splitlines():
            line = re.sub(r"^>\s*", "", line).strip()
            if line.startswith("- "):
                item = strip_md(line[2:])
                head = item.split(":", 1)[0].split("：", 1)[0].strip()
                gaps.append(head[:60] if head else item[:60])
                if len(gaps) >= 3:
                    break

    return reqs, desc, gaps


groups = {}
for p in sorted(JD.rglob("*.md")):
    rel = p.relative_to(JD)
    if rel.name in ("README.md", "_coverage_notes.md"):
        continue
    d = front(p)
    if "company" not in d or "title" not in d:
        continue
    d["rel"] = rel.as_posix()
    d["archived"] = rel.parts[0] == "archived"
    txt = p.read_text(encoding="utf-8")
    d["loc"] = loc_of(txt)
    d["via"] = applied_via(d, txt)
    d["reqs"], d["desc"], d["gaps"] = extract_details(txt)
    d["extras"] = [
        f
        for f in sorted(p.parent.iterdir())
        if f.is_file()
        and f.suffix in (".pdf", ".html")
        and f.name != "index.html"
        and (f.name.startswith(p.stem) or f.name.lower().startswith("resume"))
    ]
    groups.setdefault(d["company"], []).append(d)


def score(d: dict) -> int:
    return int(d["score"]) if d.get("score", "").isdigit() else -1


jobs = []
for c, items in groups.items():
    for i in items:
        title = i["title"] + (" (" + i["department"] + ")" if i.get("department") else "")
        jobs.append(
            {
                "c": c,
                "t": title,
                "s": score(i),
                "st": ICON.get(i.get("status", ""), "·"),
                "via": i["via"],
                "a": i["archived"],
                "lv": level_of(i),
                "loc": i["loc"],
                "h": i["rel"],
                "dir": i["rel"].split("/")[1] if i["archived"] else i["rel"].split("/")[0],
                "pg": (i["rel"].split("/")[1] if i["archived"] else i["rel"].split("/")[0]) + "/index.html"
                if (JD / (i["rel"].split("/")[1] if i["archived"] else i["rel"].split("/")[0])).is_dir()
                else "archived/" + i["rel"].split("/")[1] + "/index.html",
                "u": i.get("url", ""),
                "rq": i["reqs"],
                "ds": i["desc"],
                "gp": i["gaps"],
                "x": [[f.relative_to(JD).as_posix(), f.suffix[1:].upper()] for f in i["extras"]],
            }
        )

DATA = json.dumps(jobs, ensure_ascii=False).replace("</", "<\\/")
STATUSES = json.dumps(ICON, ensure_ascii=False)
STATUS_LABELS = json.dumps(STATUS_LABEL, ensure_ascii=False)
total = len(jobs)

page = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="referrer" content="no-referrer" />
  <title>JD Library</title>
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
    }}

    * {{ box-sizing: border-box; }}

    body {{
      margin: 0;
      padding: 2rem 1.25rem 3rem;
      font-family: "Segoe UI", "PingFang TC", "Noto Sans TC", "Microsoft JhengHei", sans-serif;
      background: var(--bg);
      color: var(--ink);
      line-height: 1.5;
    }}

    main {{
      max-width: 1120px;
      margin: 0 auto;
      background: var(--card);
      border: 1px solid var(--line);
      border-radius: 12px;
      padding: 1.75rem 1.5rem 1.25rem;
      box-shadow: 0 8px 24px rgba(31, 41, 51, 0.05);
    }}

    h1 {{
      margin: 0 0 0.4rem;
      font-size: 1.45rem;
      font-weight: 650;
      letter-spacing: 0.01em;
    }}

    .meta {{
      margin: 0 0 1.1rem;
      color: var(--muted);
      font-size: 0.92rem;
    }}

    .meta p {{ margin: 0.2rem 0; }}

    .filters {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.75rem;
      align-items: center;
      margin: 0 0 1rem;
    }}

    .level-filter, .loc-filter, .st-filter {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.45rem;
    }}

    .level-filter button, .loc-filter button, .st-filter button {{
      padding: 0.35rem 0.8rem;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: var(--card);
      color: var(--ink);
      cursor: pointer;
      font: inherit;
      font-size: 0.85rem;
    }}

    .level-filter button.on, .loc-filter button.on, .st-filter button.on {{
      background: var(--ink);
      color: #ffffff;
      border-color: var(--ink);
    }}

    .co-select, .search {{
      padding: 0.38rem 0.7rem;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: var(--card);
      color: var(--ink);
      font: inherit;
      font-size: 0.85rem;
      outline: none;
    }}

    .search {{
      flex: 1;
      min-width: 180px;
    }}

    .co-select:focus, .search:focus {{
      border-color: var(--link);
    }}

    .table-wrap {{
      overflow-x: auto;
      border: 1px solid var(--line);
      border-radius: 8px;
    }}

    table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 0.92rem;
    }}

    th, td {{
      padding: 0.65rem 0.75rem;
      text-align: left;
      border-bottom: 1px solid var(--line);
      vertical-align: top;
    }}

    tbody tr:last-child td {{ border-bottom: none; }}

    th {{
      background: var(--header);
      font-weight: 650;
      white-space: nowrap;
      position: sticky;
      top: 0;
      cursor: pointer;
      user-select: none;
      z-index: 2;
    }}

    th:hover {{ background: #ebe7de; }}

    th .arrow {{
      display: inline-block;
      margin-left: 0.3rem;
      color: var(--muted);
      font-weight: 400;
    }}

    th[aria-sort="descending"] .arrow,
    th[aria-sort="ascending"] .arrow {{
      color: var(--accent);
    }}

    tbody tr:hover {{ background: #faf8f3; }}
    tbody tr.s-75 {{ background: #fef6dc; }}
    tbody tr.s-60 {{ background: #eaf4ec; }}
    tbody tr.s-low td {{ opacity: 0.7; }}
    tbody tr.arch {{ opacity: 0.55; }}

    td.score {{
      font-variant-numeric: tabular-nums;
      font-weight: 650;
      text-align: right;
      white-space: nowrap;
    }}

    th.score {{ text-align: right; }}

    td.co {{
      font-weight: 650;
      white-space: nowrap;
    }}

    td.st-cell {{
      white-space: nowrap;
      position: relative;
    }}

    .st {{
      cursor: pointer;
      display: inline-block;
      user-select: none;
    }}

    .st-menu {{
      position: absolute;
      left: 0.5rem;
      top: 2.1rem;
      z-index: 20;
      background: var(--card);
      border: 1px solid var(--line);
      border-radius: 6px;
      box-shadow: 0 8px 20px rgba(31, 41, 51, 0.14);
      padding: 0.25rem;
      display: flex;
      flex-direction: column;
      min-width: 140px;
    }}

    .st-menu button {{
      border: none;
      background: none;
      text-align: left;
      padding: 0.3rem 0.5rem;
      font: inherit;
      font-size: 0.8rem;
      color: var(--ink);
      cursor: pointer;
      border-radius: 4px;
      white-space: nowrap;
    }}

    .st-menu button:hover {{ background: var(--header); }}

    a {{
      color: var(--link);
      text-decoration: none;
    }}

    a:hover {{ color: var(--link-hover); text-decoration: underline; }}

    .title-cell {{ min-width: 15rem; }}
    td.req {{ min-width: 14rem; font-size: 0.85rem; }}
    td.req ul, td.gap ul {{ margin: 0; padding-left: 1.05rem; }}
    td.req li, td.gap li {{ margin: 0.1rem 0; }}
    td.desc {{ min-width: 13rem; font-size: 0.85rem; }}
    td.gap {{ min-width: 12rem; font-size: 0.85rem; color: var(--muted); }}

    .tag {{
      display: inline-block;
      margin-left: 0.4rem;
      font-size: 0.75rem;
      color: var(--muted);
      border: 1px solid var(--line);
      border-radius: 999px;
      padding: 0 0.45rem;
      line-height: 1.5;
      white-space: nowrap;
    }}

    .tag:hover {{
      color: var(--link);
      border-color: var(--link);
      text-decoration: none;
    }}

    footer {{
      margin-top: 1rem;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      gap: 0.75rem;
      color: var(--muted);
      font-size: 0.85rem;
    }}

    .footer-nav {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.85rem;
    }}

    .co-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(210px, 1fr));
      gap: 0.75rem;
    }}

    .co-card {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 0.75rem 0.95rem;
      border: 1px solid var(--line);
      border-radius: 8px;
      background: var(--card);
      color: var(--ink);
      font-weight: 650;
      text-decoration: none;
    }}

    .co-card:hover {{
      border-color: var(--link);
      color: var(--link);
      background: #faf8f3;
      text-decoration: none;
    }}

    .co-card.s-75 {{ background: #fef6dc; }}
    .co-card.s-60 {{ background: #eaf4ec; }}
    .co-card.s-low {{ opacity: 0.7; }}

    .co-card small {{
      color: var(--muted);
      font-weight: 400;
      font-size: 0.8rem;
    }}

    @media (max-width: 720px) {{
      body {{ padding: 1rem 0.6rem 2rem; }}
      main {{ padding: 1.15rem 0.7rem 1rem; }}
    }}
  </style>
</head>
<body>
  <main>
    <div style="display:flex;align-items:baseline;flex-wrap:wrap;gap:0.75rem;margin:0 0 0.4rem;">
      <h1 style="margin:0;">JD Library</h1>
      <div class="loc-filter view-tabs">
        <button type="button" data-view="jobs" class="on">職缺列表</button>
        <button type="button" data-view="companies">公司列表 ({len(groups)})</button>
      </div>
    </div>
    <div class="meta">
      <p id="summary">{total} 個職缺，橫跨 {len(groups)} 家公司。點欄位名稱可排序，點狀態圖示可切換投遞狀態。</p>
    </div>
    <div class="filters" id="job-filters">
      <div class="loc-filter">
        <button type="button" data-loc="all" class="on">全部地點</button>
        <button type="button" data-loc="新加坡">新加坡</button>
        <button type="button" data-loc="台灣">台灣</button>
        <button type="button" data-loc="other">其他</button>
      </div>
      <div class="level-filter">
        <button type="button" data-level="all" class="on">全部職級</button>
        <button type="button" data-level="staff">Staff</button>
        <button type="button" data-level="senior">Senior</button>
        <button type="button" data-level="junior">Junior</button>
      </div>
      <div class="st-filter">
        <button type="button" data-st="all" class="on">全部狀態</button>
        <button type="button" data-st="applied">已投遞</button>
        <button type="button" data-st="closed">已關閉</button>
        <button type="button" data-st="interviewing">面試中</button>
        <button type="button" data-st="result">面試結果</button>
      </div>
      <select class="co-select" id="co-filter">
        <option value="all">全部公司 ({len(groups)})</option>
      </select>
      <input class="search" id="q" placeholder="搜尋職稱 / 公司 / 狀態..." />
    </div>
    <div class="table-wrap" id="jobs-wrap">
      <table id="jobs">
        <thead>
          <tr>
            <th data-col="st" data-type="text" aria-sort="none">狀態 <span class="arrow">↕</span></th>
            <th data-col="t" data-type="text" aria-sort="none">職稱 <span class="arrow">↕</span></th>
            <th class="score" data-col="s" data-type="number" aria-sort="descending">分數 <span class="arrow">↓</span></th>
            <th data-col="rq" data-type="text" aria-sort="none">基本需求 <span class="arrow">↕</span></th>
            <th data-col="ds" data-type="text" aria-sort="none">簡介 <span class="arrow">↕</span></th>
            <th data-col="gp" data-type="text" aria-sort="none">缺口 <span class="arrow">↕</span></th>
          </tr>
        </thead>
        <tbody id="tbody"></tbody>
      </table>
    </div>
    <div class="co-grid" id="co-grid" style="display:none;"></div>
    <footer>
      <nav class="footer-nav">
        <a href="../index.html">Resume</a>
        <a href="../Resume.md">Resume.md</a>
        <a href="../assets/Resume-ShukLiu.pdf">PDF</a>
        <a href="../assets/Resume-ShukLiu-full.pdf">PDF (full)</a>
        <a href="README.md">Ranked table</a>
      </nav>
      <span>Shuk Liu &copy; 2026</span>
    </footer>
  </main>
  <script>
    (function () {{
      var DATA = {DATA};
      var STATUSES = {STATUSES};
      var STATUS_LABELS = {STATUS_LABELS};
      var ICON_TO_KEY = {{}};
      Object.keys(STATUSES).forEach(function (k) {{ ICON_TO_KEY[STATUSES[k]] = k; }});
      var SAVED = JSON.parse(localStorage.getItem("jd_status_overrides") || "{{}}");
      DATA.forEach(function (j) {{
        var sv = SAVED[j.h];
        if (typeof sv === "string" && STATUSES[sv]) {{ j.st = STATUSES[sv]; j.via = sv === "applied" ? (j.via || "公司網站") : ""; }}
        else if (sv && typeof sv === "object" && STATUSES[sv.st]) {{ j.st = STATUSES[sv.st]; j.via = sv.via || ""; }}
      }});

      var tbody = document.getElementById("tbody");
      var q = document.getElementById("q");
      var coSelect = document.getElementById("co-filter");
      var summary = document.getElementById("summary");
      var headers = document.querySelectorAll("#jobs thead th");

      var coGrid = document.getElementById("co-grid");
      var jobFilters = document.getElementById("job-filters");
      var jobsWrap = document.getElementById("jobs-wrap");
      var activeView = "jobs";
      var activeLoc = "all";
      var activeLevel = "all";
      var activeSt = "all";
      var activeCo = "all";
      var sortCol = "s";
      var sortDesc = true;
      var openMenu = null;

      var coCounts = {{}};
      var coPages = {{}};
      var coMax = {{}};
      DATA.forEach(function (j) {{
        coCounts[j.c] = (coCounts[j.c] || 0) + 1;
        coPages[j.c] = j.pg;
        if (coMax[j.c] === undefined || j.s > coMax[j.c]) coMax[j.c] = j.s;
      }});
      Object.keys(coCounts).sort(function (a, b) {{ return a.localeCompare(b); }}).forEach(function (c) {{
        var opt = document.createElement("option");
        opt.value = c;
        opt.textContent = c + " (" + coCounts[c] + ")";
        coSelect.appendChild(opt);
      }});
      coGrid.innerHTML = Object.keys(coCounts).sort(function (a, b) {{ return a.localeCompare(b); }}).map(function (c) {{
        var ms = coMax[c];
        var cls = ms >= 75 ? " s-75" : (ms >= 60 ? " s-60" : (ms >= 0 && ms <= 30 ? " s-low" : ""));
        return '<a class="co-card' + cls + '" href="' + esc(coPages[c]) + '"><span>' + esc(c) + '</span><small>' + coCounts[c] + ' 筆 · 最高 ' + (ms >= 0 ? ms : "-") + '</small></a>';
      }}).join("");

      document.querySelectorAll(".view-tabs button").forEach(function (btn) {{
        btn.addEventListener("click", function () {{
          activeView = btn.getAttribute("data-view");
          document.querySelectorAll(".view-tabs button").forEach(function (b) {{
            b.classList.toggle("on", b === btn);
          }});
          var isJobs = activeView === "jobs";
          jobFilters.style.display = isJobs ? "" : "none";
          jobsWrap.style.display = isJobs ? "" : "none";
          coGrid.style.display = isJobs ? "none" : "";
        }});
      }});

      function esc(x) {{
        var d = document.createElement("div");
        d.textContent = x;
        return d.innerHTML;
      }}

      function closeMenu() {{
        if (openMenu) {{
          openMenu.remove();
          openMenu = null;
        }}
      }}

      function render() {{
        var kw = q.value.trim().toLowerCase();
        var rows = DATA.filter(function (j) {{
          if (activeLoc === "other" && (j.loc === "新加坡" || j.loc === "台灣")) return false;
          if (activeLoc !== "all" && activeLoc !== "other" && j.loc !== activeLoc) return false;
          if (activeLevel !== "all" && j.lv !== activeLevel) return false;
          if (activeSt !== "all") {{
            var sk = ICON_TO_KEY[j.st] || "";
            if (activeSt === "applied" && sk !== "applied") return false;
            if (activeSt === "closed" && sk !== "closed") return false;
            if (activeSt === "interviewing" && sk !== "screening" && sk !== "interviewing") return false;
            if (activeSt === "result" && sk !== "offer" && sk !== "rejected" && sk !== "withdrawn") return false;
          }}
          if (activeCo !== "all" && j.c !== activeCo) return false;
          if (kw && (j.c + " " + j.t + " " + j.loc + " " + j.st).toLowerCase().indexOf(kw) < 0) return false;
          return true;
        }});

        rows.sort(function (a, b) {{
          if (a.a !== b.a) return a.a - b.a;
          var va = a[sortCol], vb = b[sortCol];
          if (typeof va === "number" && typeof vb === "number") {{
            return sortDesc ? vb - va : va - vb;
          }}
          var sa = String(va), sb = String(vb);
          var cmp = sa.localeCompare(sb);
          return sortDesc ? -cmp : cmp;
        }});

        tbody.innerHTML = rows.map(function (j) {{
          var sk = ICON_TO_KEY[j.st] || "unknown";
          var ex = j.x.map(function (f) {{
            return '<a class="tag" href="' + esc(f[0]) + '">' + esc(f[1]) + '</a>';
          }}).join("");
          var u = (j.u && j.u !== "null") ? '<a class="tag" href="' + esc(j.u) + '" target="_blank" rel="noopener noreferrer">原文</a>' : "";
          var archTag = j.a ? '<span class="tag">archived</span>' : "";
          var scCls = j.s >= 75 ? " s-75" : (j.s >= 60 ? " s-60" : (j.s >= 0 && j.s <= 30 ? " s-low" : ""));
          var reqHtml = j.rq.length ? "<ul>" + j.rq.map(function (r) {{ return "<li>" + esc(r) + "</li>"; }}).join("") + "</ul>" : "-";
          var gapHtml = j.gp.length ? "<ul>" + j.gp.map(function (g) {{ return "<li>" + esc(g) + "</li>"; }}).join("") + "</ul>" : "-";
          var viaTag = (sk === "applied") ? '<span class="tag" style="margin-left:0.25rem;">' + esc(j.via || "公司網站") + '</span>' : "";
          return '<tr class="' + (j.a ? "arch" : "") + scCls + '">' +
            '<td class="st-cell"><span class="st" data-h="' + esc(j.h) + '" title="' + esc((STATUS_LABELS[sk] || sk) + (j.via ? " · " + j.via : "")) + '">' + j.st + '</span>' + viaTag + '</td>' +
            '<td class="title-cell"><a class="tag" style="margin-left:0;margin-right:.35rem;font-weight:650;" href="' + esc(j.pg) + '">' + esc(j.c) + '</a><a href="' + esc(j.h) + '">' + esc(j.t) + '</a> <span class="tag">' + esc(j.loc) + '</span>' + archTag + u + ex + '</td>' +
            '<td class="score">' + (j.s >= 0 ? j.s : "-") + '</td>' +
            '<td class="req">' + reqHtml + '</td>' +
            '<td class="desc">' + esc(j.ds || "-") + '</td>' +
            '<td class="gap">' + gapHtml + '</td>' +
            '</tr>';
        }}).join("");

        summary.textContent = "顯示 " + rows.length + " / " + DATA.length + " 個職缺。點欄位名稱可排序，點狀態圖示可切換投遞狀態。";
      }}

      document.querySelectorAll(".loc-filter button").forEach(function (btn) {{
        btn.addEventListener("click", function () {{
          activeLoc = btn.getAttribute("data-loc");
          document.querySelectorAll(".loc-filter button").forEach(function (b) {{
            b.classList.toggle("on", b === btn);
          }});
          render();
        }});
      }});

      document.querySelectorAll(".level-filter button").forEach(function (btn) {{
        btn.addEventListener("click", function () {{
          activeLevel = btn.getAttribute("data-level");
          document.querySelectorAll(".level-filter button").forEach(function (b) {{
            b.classList.toggle("on", b === btn);
          }});
          render();
        }});
      }});

      document.querySelectorAll(".st-filter button").forEach(function (btn) {{
        btn.addEventListener("click", function () {{
          activeSt = btn.getAttribute("data-st");
          document.querySelectorAll(".st-filter button").forEach(function (b) {{
            b.classList.toggle("on", b === btn);
          }});
          render();
        }});
      }});

      coSelect.addEventListener("change", function () {{
        activeCo = coSelect.value;
        render();
      }});

      q.addEventListener("input", render);

      headers.forEach(function (th) {{
        th.addEventListener("click", function () {{
          var col = th.getAttribute("data-col");
          var current = th.getAttribute("aria-sort");
          sortDesc = current !== "descending";
          sortCol = col;
          headers.forEach(function (other) {{
            other.setAttribute("aria-sort", "none");
            other.querySelector(".arrow").textContent = "↕";
          }});
          th.setAttribute("aria-sort", sortDesc ? "descending" : "ascending");
          th.querySelector(".arrow").textContent = sortDesc ? "↓" : "↑";
          render();
        }});
      }});

      tbody.addEventListener("click", function (ev) {{
        var st = ev.target.closest(".st");
        if (!st) return;
        ev.stopPropagation();
        var h = st.getAttribute("data-h");
        if (openMenu && openMenu.parentNode === st.parentNode) {{
          closeMenu();
          return;
        }}
        closeMenu();
        var m = document.createElement("div");
        m.className = "st-menu";
        var opts = [
          ["not_applied", "⬜ 未投遞", ""],
          ["shortlisted", "⭐ 候選", ""],
          ["applied", "📤 已投遞 · 公司網站", "公司網站"],
          ["applied", "📤 已投遞 · 內推", "內推"],
          ["applied", "📤 已投遞 · HH", "HH"],
          ["applied", "📤 已投遞 · LinkedIn", "LinkedIn"],
          ["screening", "🔎 履歷篩選", ""],
          ["interviewing", "🗣️ 面試中", ""],
          ["offer", "🎉 錄取", ""],
          ["rejected", "❌ 婉拒", ""],
          ["withdrawn", "↩️ 撤回", ""],
          ["closed", "🔒 已關閉", ""]
        ];
        opts.forEach(function (o) {{
          var b = document.createElement("button");
          b.type = "button";
          b.textContent = o[1];
          b.onclick = function (e) {{
            e.stopPropagation();
            var job = DATA.find(function (j) {{ return j.h === h; }});
            if (job) {{
              job.st = STATUSES[o[0]];
              job.via = o[2];
              SAVED[h] = {{st: o[0], via: o[2]}};
              localStorage.setItem("jd_status_overrides", JSON.stringify(SAVED));
            }}
            closeMenu();
            render();
          }};
          m.appendChild(b);
        }});
        st.parentNode.appendChild(m);
        openMenu = m;
      }});

      document.addEventListener("click", closeMenu);
      render();
    }})();
  </script>
</body>
</html>
"""

(JD / "index.html").write_text(page, encoding="utf-8")

CUSTOM_COMPANY_PAGES = {"airwallex", "google"}
created_co = 0
all_dirs = sorted(set(j["dir"] for j in jobs))
for d_name in all_dirs:
    if d_name in CUSTOM_COMPANY_PAGES:
        continue
    is_arch_only = not (JD / d_name).is_dir()
    co_dir = (JD / "archived" / d_name) if is_arch_only else (JD / d_name)
    if not co_dir.is_dir():
        continue
    up_prefix = "../../" if is_arch_only else "../"
    co_jobs = [j for j in jobs if j["dir"] == d_name]
    if not co_jobs:
        continue
    co_name = co_jobs[0]["c"]
    co_data = json.dumps(co_jobs, ensure_ascii=False).replace("</", "<\\/")
    co_page = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="referrer" content="no-referrer" />
  <title>{co_name} - JD Library</title>
  <style>
    :root {{ --bg:#f7f6f2;--card:#ffffff;--ink:#1f2933;--muted:#5c6b76;--line:#e6e2d8;--header:#f3f1eb;--link:#1a5f8a;--link-hover:#0f3f5c;--accent:#c45c26; }}
    * {{ box-sizing: border-box; }}
    body {{ margin:0;padding:2rem 1.25rem 3rem;font-family:"Segoe UI","PingFang TC","Noto Sans TC","Microsoft JhengHei",sans-serif;background:var(--bg);color:var(--ink);line-height:1.5; }}
    main {{ max-width:1080px;margin:0 auto;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:1.75rem 1.5rem 1.25rem;box-shadow:0 8px 24px rgba(31,41,51,0.05); }}
    h1 {{ margin:0 0 0.4rem;font-size:1.45rem;font-weight:650; }}
    .meta {{ margin:0 0 1.1rem;color:var(--muted);font-size:0.92rem;display:flex;justify-content:space-between;flex-wrap:wrap;gap:.5rem; }}
    .filters {{ display:flex;flex-wrap:wrap;gap:0.75rem;align-items:center;margin:0 0 1rem; }}
    .level-filter,.loc-filter,.st-filter {{ display:flex;flex-wrap:wrap;gap:0.45rem; }}
    .level-filter button,.loc-filter button,.st-filter button {{ padding:0.35rem 0.8rem;border:1px solid var(--line);border-radius:6px;background:var(--card);color:var(--ink);cursor:pointer;font:inherit;font-size:0.85rem; }}
    .level-filter button.on,.loc-filter button.on,.st-filter button.on {{ background:var(--ink);color:#fff;border-color:var(--ink); }}
    .search {{ flex:1;min-width:180px;padding:0.38rem 0.7rem;border:1px solid var(--line);border-radius:6px;background:var(--card);color:var(--ink);font:inherit;font-size:0.85rem;outline:none; }}
    .search:focus {{ border-color:var(--link); }}
    .table-wrap {{ overflow-x:auto;border:1px solid var(--line);border-radius:8px; }}
    table {{ width:100%;border-collapse:collapse;font-size:0.92rem; }}
    th,td {{ padding:0.65rem 0.75rem;text-align:left;border-bottom:1px solid var(--line);vertical-align:top; }}
    tbody tr:last-child td {{ border-bottom:none; }}
    th {{ background:var(--header);font-weight:650;white-space:nowrap;position:sticky;top:0;cursor:pointer;user-select:none;z-index:2; }}
    th:hover {{ background:#ebe7de; }}
    th .arrow {{ display:inline-block;margin-left:0.3rem;color:var(--muted);font-weight:400; }}
    th[aria-sort="descending"] .arrow,th[aria-sort="ascending"] .arrow {{ color:var(--accent); }}
    tbody tr:hover {{ background:#faf8f3; }}
    tbody tr.s-75 {{ background:#fef6dc; }}
    tbody tr.s-60 {{ background:#eaf4ec; }}
    tbody tr.s-low td {{ opacity:0.7; }}
    tbody tr.arch {{ opacity:0.55; }}
    td.score {{ font-variant-numeric:tabular-nums;font-weight:650;text-align:right;white-space:nowrap; }}
    th.score {{ text-align:right; }}
    td.st-cell {{ white-space:nowrap;position:relative; }}
    .st {{ cursor:pointer;display:inline-block;user-select:none; }}
    .st-menu {{ position:absolute;left:0.5rem;top:2.1rem;z-index:20;background:var(--card);border:1px solid var(--line);border-radius:6px;box-shadow:0 8px 20px rgba(31,41,51,0.14);padding:0.25rem;display:flex;flex-direction:column;min-width:140px; }}
    .st-menu button {{ border:none;background:none;text-align:left;padding:0.3rem 0.5rem;font:inherit;font-size:0.8rem;color:var(--ink);cursor:pointer;border-radius:4px;white-space:nowrap; }}
    .st-menu button:hover {{ background:var(--header); }}
    a {{ color:var(--link);text-decoration:none; }}
    a:hover {{ color:var(--link-hover);text-decoration:underline; }}
    .title-cell {{ min-width:15rem; }}
    td.req {{ min-width:14rem;font-size:0.85rem; }}
    td.req ul,td.gap ul {{ margin:0;padding-left:1.05rem; }}
    td.req li,td.gap li {{ margin:0.1rem 0; }}
    td.desc {{ min-width:13rem;font-size:0.85rem; }}
    td.gap {{ min-width:12rem;font-size:0.85rem;color:var(--muted); }}
    .tag {{ display:inline-block;margin-left:0.4rem;font-size:0.75rem;color:var(--muted);border:1px solid var(--line);border-radius:999px;padding:0 0.45rem;line-height:1.5;white-space:nowrap; }}
    .tag:hover {{ color:var(--link);border-color:var(--link);text-decoration:none; }}
    footer {{ margin-top:1rem;color:var(--muted);font-size:0.85rem; }}
    @media (max-width:720px) {{ body {{ padding:1rem 0.6rem 2rem; }} main {{ padding:1.15rem 0.7rem 1rem; }} }}
  </style>
</head>
<body>
  <main>
    <div style="display:flex;align-items:baseline;flex-wrap:wrap;gap:0.75rem;margin:0 0 0.4rem;">
      <h1 style="margin:0;">{co_name} 職缺評分表</h1>
      <a href="{up_prefix}index.html" style="font-size:0.9rem;">← 回到 JD Library</a>
    </div>
    <div class="meta">
      <span id="summary">共 {len(co_jobs)} 個職缺</span>
    </div>
    <div class="filters" style="margin-bottom:0.75rem;">
      <div class="loc-filter view-tabs">
        <button type="button" data-view="jobs" class="on">職缺列表</button>
        <button type="button" data-view="companies">公司列表 ({len(groups)})</button>
      </div>
    </div>
    <div class="filters" id="job-filters">
      <div class="loc-filter">
        <button type="button" data-loc="all" class="on">全部地點</button>
        <button type="button" data-loc="新加坡">新加坡</button>
        <button type="button" data-loc="台灣">台灣</button>
        <button type="button" data-loc="other">其他</button>
      </div>
      <div class="level-filter">
        <button type="button" data-level="all" class="on">全部職級</button>
        <button type="button" data-level="staff">Staff</button>
        <button type="button" data-level="senior">Senior</button>
        <button type="button" data-level="junior">Junior</button>
      </div>
      <div class="st-filter">
        <button type="button" data-st="all" class="on">全部狀態</button>
        <button type="button" data-st="applied">已投遞</button>
        <button type="button" data-st="closed">已關閉</button>
        <button type="button" data-st="interviewing">面試中</button>
        <button type="button" data-st="result">面試結果</button>
      </div>
      <input class="search" id="q" placeholder="搜尋職稱 / 狀態..." />
    </div>
    <div class="table-wrap" id="jobs-wrap">
      <table id="jobs">
        <thead>
          <tr>
            <th data-col="st" data-type="text" aria-sort="none">狀態 <span class="arrow">↕</span></th>
            <th data-col="t" data-type="text" aria-sort="none">職稱 <span class="arrow">↕</span></th>
            <th class="score" data-col="s" data-type="number" aria-sort="descending">分數 <span class="arrow">↓</span></th>
            <th data-col="rq" data-type="text" aria-sort="none">基本需求 <span class="arrow">↕</span></th>
            <th data-col="ds" data-type="text" aria-sort="none">簡介 <span class="arrow">↕</span></th>
            <th data-col="gp" data-type="text" aria-sort="none">缺口 <span class="arrow">↕</span></th>
          </tr>
        </thead>
        <tbody id="tbody"></tbody>
      </table>
    </div>
    <div class="co-grid" id="co-grid" style="display:none;"></div>
    <footer>點欄位名稱可重新排序，點狀態圖示可切換投遞狀態。</footer>
  </main>
  <script>
    (function () {{
      var DATA = {co_data};
      var STATUSES = {STATUSES};
      var STATUS_LABELS = {STATUS_LABELS};
      var ICON_TO_KEY = {{}};
      Object.keys(STATUSES).forEach(function (k) {{ ICON_TO_KEY[STATUSES[k]] = k; }});
      var SAVED = JSON.parse(localStorage.getItem("jd_status_overrides") || "{{}}");
      DATA.forEach(function (j) {{
        var sv = SAVED[j.h];
        if (typeof sv === "string" && STATUSES[sv]) {{ j.st = STATUSES[sv]; j.via = sv === "applied" ? (j.via || "公司網站") : ""; }}
        else if (sv && typeof sv === "object" && STATUSES[sv.st]) {{ j.st = STATUSES[sv.st]; j.via = sv.via || ""; }}
      }});
      var tbody = document.getElementById("tbody");
      var q = document.getElementById("q");
      var summary = document.getElementById("summary");
      var headers = document.querySelectorAll("#jobs thead th");
      var activeLoc = "all", activeLevel = "all", activeSt = "all", sortCol = "s", sortDesc = true, openMenu = null;
      function esc(x) {{ var d = document.createElement("div"); d.textContent = x; return d.innerHTML; }}
      function relPath(p) {{
        if ("{up_prefix}" === "../../") return p.indexOf("archived/{d_name}/") === 0 ? p.slice({len("archived/") + len(d_name) + 1}) : "../../" + p;
        return p.indexOf("{d_name}/") === 0 ? p.slice({len(d_name) + 1}) : "../" + p;
      }}
      function closeMenu() {{ if (openMenu) {{ openMenu.remove(); openMenu = null; }} }}
      function render() {{
        var kw = q.value.trim().toLowerCase();
        var rows = DATA.filter(function (j) {{
          if (activeLoc === "other" && (j.loc === "新加坡" || j.loc === "台灣")) return false;
          if (activeLoc !== "all" && activeLoc !== "other" && j.loc !== activeLoc) return false;
          if (activeLevel !== "all" && j.lv !== activeLevel) return false;
          if (activeSt !== "all") {{
            var sk = ICON_TO_KEY[j.st] || "";
            if (activeSt === "applied" && sk !== "applied") return false;
            if (activeSt === "closed" && sk !== "closed") return false;
            if (activeSt === "interviewing" && sk !== "screening" && sk !== "interviewing") return false;
            if (activeSt === "result" && sk !== "offer" && sk !== "rejected" && sk !== "withdrawn") return false;
          }}
          if (kw && (j.t + " " + j.loc + " " + j.st).toLowerCase().indexOf(kw) < 0) return false;
          return true;
        }});
        rows.sort(function (a, b) {{
          if (a.a !== b.a) return a.a - b.a;
          var va = a[sortCol], vb = b[sortCol];
          if (typeof va === "number" && typeof vb === "number") return sortDesc ? vb - va : va - vb;
          var cmp = String(va).localeCompare(String(vb));
          return sortDesc ? -cmp : cmp;
        }});
        tbody.innerHTML = rows.map(function (j) {{
          var sk = ICON_TO_KEY[j.st] || "unknown";
          var ex = j.x.map(function (f) {{ return '<a class="tag" href="' + esc(relPath(f[0])) + '">' + esc(f[1]) + '</a>'; }}).join("");
          var u = (j.u && j.u !== "null") ? '<a class="tag" href="' + esc(j.u) + '" target="_blank" rel="noopener noreferrer">原文</a>' : "";
          var archTag = j.a ? '<span class="tag">archived</span>' : "";
          var scCls = j.s >= 75 ? " s-75" : (j.s >= 60 ? " s-60" : (j.s >= 0 && j.s <= 30 ? " s-low" : ""));
          var reqHtml = j.rq.length ? "<ul>" + j.rq.map(function (r) {{ return "<li>" + esc(r) + "</li>"; }}).join("") + "</ul>" : "-";
          var gapHtml = j.gp.length ? "<ul>" + j.gp.map(function (g) {{ return "<li>" + esc(g) + "</li>"; }}).join("") + "</ul>" : "-";
          var viaTag = (sk === "applied") ? '<span class="tag" style="margin-left:0.25rem;">' + esc(j.via || "公司網站") + '</span>' : "";
          return '<tr class="' + (j.a ? "arch" : "") + scCls + '">' +
            '<td class="st-cell"><span class="st" data-h="' + esc(j.h) + '" title="' + esc((STATUS_LABELS[sk] || sk) + (j.via ? " · " + j.via : "")) + '">' + j.st + '</span>' + viaTag + '</td>' +
            '<td class="title-cell"><a href="' + esc(relPath(j.h)) + '">' + esc(j.t) + '</a> <span class="tag">' + esc(j.loc) + '</span>' + archTag + u + ex + '</td>' +
            '<td class="score">' + (j.s >= 0 ? j.s : "-") + '</td>' +
            '<td class="req">' + reqHtml + '</td>' +
            '<td class="desc">' + esc(j.ds || "-") + '</td>' +
            '<td class="gap">' + gapHtml + '</td>' +
            '</tr>';
        }}).join("");
        summary.textContent = "顯示 " + rows.length + " / " + DATA.length + " 個職缺";
      }}
      document.querySelectorAll(".loc-filter button").forEach(function (btn) {{
        btn.addEventListener("click", function () {{
          activeLoc = btn.getAttribute("data-loc");
          document.querySelectorAll(".loc-filter button").forEach(function (b) {{ b.classList.toggle("on", b === btn); }});
          render();
        }});
      }});
      document.querySelectorAll(".level-filter button").forEach(function (btn) {{
        btn.addEventListener("click", function () {{
          activeLevel = btn.getAttribute("data-level");
          document.querySelectorAll(".level-filter button").forEach(function (b) {{ b.classList.toggle("on", b === btn); }});
          render();
        }});
      }});
      document.querySelectorAll(".st-filter button").forEach(function (btn) {{
        btn.addEventListener("click", function () {{
          activeSt = btn.getAttribute("data-st");
          document.querySelectorAll(".st-filter button").forEach(function (b) {{ b.classList.toggle("on", b === btn); }});
          render();
        }});
      }});
      q.addEventListener("input", render);
      headers.forEach(function (th) {{
        th.addEventListener("click", function () {{
          sortCol = th.getAttribute("data-col");
          sortDesc = th.getAttribute("aria-sort") !== "descending";
          headers.forEach(function (o) {{ o.setAttribute("aria-sort", "none"); o.querySelector(".arrow").textContent = "↕"; }});
          th.setAttribute("aria-sort", sortDesc ? "descending" : "ascending");
          th.querySelector(".arrow").textContent = sortDesc ? "↓" : "↑";
          render();
        }});
      }});
      tbody.addEventListener("click", function (ev) {{
        var st = ev.target.closest(".st");
        if (!st) return;
        ev.stopPropagation();
        var h = st.getAttribute("data-h");
        if (openMenu && openMenu.parentNode === st.parentNode) {{ closeMenu(); return; }}
        closeMenu();
        var m = document.createElement("div");
        m.className = "st-menu";
        var opts = [
          ["not_applied", "⬜ 未投遞", ""],
          ["shortlisted", "⭐ 候選", ""],
          ["applied", "📤 已投遞 · 公司網站", "公司網站"],
          ["applied", "📤 已投遞 · 內推", "內推"],
          ["applied", "📤 已投遞 · HH", "HH"],
          ["applied", "📤 已投遞 · LinkedIn", "LinkedIn"],
          ["screening", "🔎 履歷篩選", ""],
          ["interviewing", "🗣️ 面試中", ""],
          ["offer", "🎉 錄取", ""],
          ["rejected", "❌ 婉拒", ""],
          ["withdrawn", "↩️ 撤回", ""],
          ["closed", "🔒 已關閉", ""]
        ];
        opts.forEach(function (o) {{
          var b = document.createElement("button");
          b.type = "button";
          b.textContent = o[1];
          b.onclick = function (e) {{
            e.stopPropagation();
            var job = DATA.find(function (j) {{ return j.h === h; }});
            if (job) {{ job.st = STATUSES[o[0]]; job.via = o[2]; SAVED[h] = {{st: o[0], via: o[2]}}; localStorage.setItem("jd_status_overrides", JSON.stringify(SAVED)); }}
            closeMenu();
            render();
          }};
          m.appendChild(b);
        }});
        st.parentNode.appendChild(m);
        openMenu = m;
      }});
      document.addEventListener("click", closeMenu);
      render();
    }})();
  </script>
</body>
</html>
"""
    (co_dir / "index.html").write_text(co_page, encoding="utf-8")
    created_co += 1

print(total, len(groups), f"company_pages={created_co}")
