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
    d["loc"] = loc_of(p.read_text(encoding="utf-8"))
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
                "a": i["archived"],
                "lv": level_of(i),
                "loc": i["loc"],
                "h": i["rel"],
                "u": i.get("url", ""),
                "x": [[f.relative_to(JD).as_posix(), f.suffix[1:].upper()] for f in i["extras"]],
            }
        )

DATA = json.dumps(jobs, ensure_ascii=False).replace("</", "<\\/")
STATUSES = json.dumps(ICON, ensure_ascii=False)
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

    .level-filter, .loc-filter {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.45rem;
    }}

    .level-filter button, .loc-filter button {{
      padding: 0.35rem 0.8rem;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: var(--card);
      color: var(--ink);
      cursor: pointer;
      font: inherit;
      font-size: 0.85rem;
    }}

    .level-filter button.on, .loc-filter button.on {{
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

    .title-cell {{ min-width: 18rem; }}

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

    @media (max-width: 720px) {{
      body {{ padding: 1rem 0.6rem 2rem; }}
      main {{ padding: 1.15rem 0.7rem 1rem; }}
    }}
  </style>
</head>
<body>
  <main>
    <h1>JD Library</h1>
    <div class="meta">
      <p id="summary">{total} 個職缺，橫跨 {len(groups)} 家公司。點欄位名稱可排序，點狀態圖示可切換投遞狀態。</p>
    </div>
    <div class="filters">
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
      <select class="co-select" id="co-filter">
        <option value="all">全部公司 ({len(groups)})</option>
      </select>
      <input class="search" id="q" placeholder="搜尋職稱 / 公司 / 狀態..." />
    </div>
    <div class="table-wrap">
      <table id="jobs">
        <thead>
          <tr>
            <th data-col="st" data-type="text" aria-sort="none">狀態 <span class="arrow">↕</span></th>
            <th class="score" data-col="s" data-type="number" aria-sort="descending">分數 <span class="arrow">↓</span></th>
            <th data-col="c" data-type="text" aria-sort="none">公司 <span class="arrow">↕</span></th>
            <th data-col="loc" data-type="text" aria-sort="none">地點 <span class="arrow">↕</span></th>
            <th data-col="t" data-type="text" aria-sort="none">職稱 <span class="arrow">↕</span></th>
          </tr>
        </thead>
        <tbody id="tbody"></tbody>
      </table>
    </div>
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
      var ICON_TO_KEY = {{}};
      Object.keys(STATUSES).forEach(function (k) {{ ICON_TO_KEY[STATUSES[k]] = k; }});
      var SAVED = JSON.parse(localStorage.getItem("jd_status_overrides") || "{{}}");
      DATA.forEach(function (j) {{
        if (SAVED[j.h] && STATUSES[SAVED[j.h]]) j.st = STATUSES[SAVED[j.h]];
      }});

      var tbody = document.getElementById("tbody");
      var q = document.getElementById("q");
      var coSelect = document.getElementById("co-filter");
      var summary = document.getElementById("summary");
      var headers = document.querySelectorAll("#jobs thead th");

      var activeLoc = "all";
      var activeLevel = "all";
      var activeCo = "all";
      var sortCol = "s";
      var sortDesc = true;
      var openMenu = null;

      var coCounts = {{}};
      DATA.forEach(function (j) {{ coCounts[j.c] = (coCounts[j.c] || 0) + 1; }});
      Object.keys(coCounts).sort(function (a, b) {{ return a.localeCompare(b); }}).forEach(function (c) {{
        var opt = document.createElement("option");
        opt.value = c;
        opt.textContent = c + " (" + coCounts[c] + ")";
        coSelect.appendChild(opt);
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
          return '<tr class="' + (j.a ? "arch" : "") + '">' +
            '<td class="st-cell"><span class="st" data-h="' + esc(j.h) + '" title="' + esc(sk) + ' (click to update)">' + j.st + '</span></td>' +
            '<td class="score">' + (j.s >= 0 ? j.s : "-") + '</td>' +
            '<td class="co">' + esc(j.c) + '</td>' +
            '<td style="white-space:nowrap;">' + esc(j.loc) + '</td>' +
            '<td class="title-cell"><a href="' + esc(j.h) + '">' + esc(j.t) + '</a>' + archTag + u + ex + '</td>' +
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
        Object.keys(STATUSES).forEach(function (k) {{
          var b = document.createElement("button");
          b.type = "button";
          b.textContent = STATUSES[k] + " " + k;
          b.onclick = function (e) {{
            e.stopPropagation();
            var job = DATA.find(function (j) {{ return j.h === h; }});
            if (job) {{
              job.st = STATUSES[k];
              SAVED[h] = k;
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
print(total, len(groups))
