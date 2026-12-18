---
name: articles
description: Use ONLY when creating, updating, or indexing an article inside pkg/articles/ — triggers on any write into pkg/articles/ or requests to archive an article into pkg/articles/. Do NOT use for pkg/resume/, pkg/career-roadmap/, pkg/coding/, or general writing outside pkg/articles/.
metadata:
  source: https://github.com/BizShuk/bizshuk.github.io
---

# Articles (`pkg/articles/`)

> **共用規範**：所有 `pkg/*/` 頁面的靜態 HTML、CSS tokens、圖片政策、索引同步與逐行雙語切換格式，一律參照 [pkg/SKILL.md](../pkg/SKILL.md)。

## Overview

`pkg/articles/` 收錄來自多元視角（行為心理學、系統思維、工程架構、商業與決策等）的深度長文。每篇文章皆為獨立靜態 HTML 閱讀頁，預設以**繁體中文**呈現標題、摘要、完整內容與參考來源，並同步登錄於 [pkg/articles/index.html](../../../pkg/articles/index.html)。

## Scope Guard (僅限 `pkg/articles/`)

- **僅在寫入 `pkg/articles/` 時使用**（新增文章、更新既有文章、維護 `pkg/articles/index.html`）。
- **不適用**：`pkg/resume/jd/`（屬 `job-analyze`）、`pkg/career-roadmap/`、`pkg/coding/`（屬 `pkg-coding`）、或任何非 `pkg/articles/` 目錄的文件撰寫。
- 動手前先確認目標路徑位於 `pkg/articles/`；不可在 repo 其他目錄套用本格式。

## File & Naming Contract

| 檔案 | 路徑 | 說明 |
| --- | --- | --- |
| 文章頁 | `pkg/articles/<kebab-case-slug>.html` | 獨立 HTML5 + inline CSS/JS，無 build step |
| 列表索引 | `pkg/articles/index.html` | 每次新增或修改文章時必須同步更新卡片 |
| 範本 | [references/article-template.html](references/article-template.html) | 標準版面、CSS tokens 與語系切換結構 |

## Non-Negotiables

1. **HTML by default**：禁止只輸出 `.md` 作為文章主體；每個條目必須是可直接於 `file://` 與 GitHub Pages 開啟的靜態 `.html`，且含 `<meta name="referrer" content="no-referrer" />`。
2. **Chinese by default**：`<body class="lang-zh">` 搭配 CSS `body.lang-zh [data-lang="en"] { display: none; }`，確保即使無 JS 執行，標題、摘要與全文預設皆顯示繁體中文（繁體中文 + 關鍵 English terminology）。
3. **不捏造與不刪減**：先取得原始文章全文（URL 抓取失敗時依序改用 API / 瀏覽器截圖，仍失敗則向使用者確認原文）；`Content` 必須完整忠實翻譯原文段落、清單編號（保留跨題引用的 `start="..."`）、引言與原圖，不得用摘要冒充全文，也不得杜撰參考連結。
4. **必須包含原始來源**：`References` 區塊必須明確列出原始文章的作者、標題、發布日期與原始 URL（標註 `PRIMARY`），以及文內實際連結的延伸閱讀與引用學者／模型。
5. **列表同步**：每篇新文章都必須在 `pkg/articles/index.html` 加入對應的 `<article class="article-card">`，且 `data-type` 與 `data-perspectives` 必須與文章頁一致。

## Article Type & Perspective Tags

每篇文章必須同時標註**文章類型**（1 個，體裁分類）與**視角標籤**（2–4 個，領域切角）：

| 文章類型 (`data-type`) | 英文對應 | 適用內容 |
| --- | --- | --- |
| `深度長文` | `Long-form Essay` | 跨領域長篇論述、系統性思想文章 |
| `實戰指南` | `Playbook` | 操作協議、步驟清單、方法論手冊 |
| `論文拆解` | `Paper Breakdown` | 學術論文或技術白皮書精讀解析 |
| `系統架構` | `Architecture` | 系統設計剖析、分散式與工程架構分析 |
| `訪談紀實` | `Interview` | Podcast、訪談或對談逐字精華整理 |
| `觀點評論` | `Opinion` | 時事評論、產業觀察或批判性短評 |

## Required Page Sections (依序不可缺漏)

參考基準範例：[how-to-fix-your-entire-life-in-1-day.html](../../../pkg/articles/how-to-fix-your-entire-life-in-1-day.html)。

| 順序 | 區塊 / Selector | 預設語言 | 必要內容 |
| --- | --- | --- | --- |
| 1 | `.topbar` | 中文 | 返回 `index.html`、`../../index.html`、原始來源外連、語系切換鈕（`繁體中文 (預設)` / `Original EN` / `雙語對照`） |
| 2 | `.article-header` | 繁體中文 | **文章類型標籤**（`.tag.type-tag`）、視角標籤（`.perspectives`）、`<h1>` 中文標題（附 `.orig-title` 原文標題）、`.meta-bar`（文章類型、作者、原文發布日、預設語系） |
| 3 | `.cover-figure` | — | 原文封面圖（若原文無封面圖可省略），加 `referrerpolicy="no-referrer"` |
| 4 | `#summary.summary-box` | 繁體中文 | `.summary-lead` 核心命題（1–2 句）＋ `.summary-grid` 兩欄（核心洞察 / 結構與框架速覽） |
| 5 | `.toc` | 繁體中文 | 跳轉各章節 `#sec-1`..`#sec-N` 與 `#references` 的目錄清單 |
| 6 | `#content.article-content` | 繁體中文 | 原文完整譯文（含 `<h2>`、`<blockquote>` + `<cite>`、`<ol>`/`<ul>`、`.article-figure`、`<hr class="section-break">`） |
| 7 | `#references.references-box` | 繁體中文 + 原文出處 | 1) 原始來源（`PRIMARY`） 2) 作者文內連結之延伸閱讀 3) 文內引用學者、著作與模型 |
| 8 | `footer` | 繁體中文 | 標註收錄於 `pkg/articles/`、`created time: YYYY-MM-DD`（依檔案建立日）並附返回 `index.html` 連結 |

## Bilingual Switch Spec

- 若原文為外文（如英文），每個對應區塊內同時放置 `<span data-lang="zh">...</span>` 與 `<span data-lang="en">...</span>`（區塊級容器使用 `<div>`），由 `body.lang-zh` / `body.lang-en` / `body.lang-both` 控制顯示。
- 若原文即為繁體中文，保留 `body.lang-zh` 結構與必要中文區塊，移除切換鈕或僅保留中文顯示，不要多此一舉機器翻回英文。

## Workflow

1. **確認路徑與取得原文**：確認目標為 `pkg/articles/<slug>.html`；抓取原始來源全文、作者、發布日、文內連結與媒體圖片（X 貼文可先透過 `api.fxtwitter.com/<user>/status/<id>` 取得完整結構化 `article` JSON）。
2. **選定文章類型與視角標籤**：從上表擇一設定 `文章類型`（如 `深度長文`），並歸納 2–4 個視角標籤（第一個為主視角 `.tag.accent`，其餘 `.tag`），撰寫繁體中文 `Summary`（核心命題、三大洞察、結構速覽）。
3. **產出文章 HTML**：以 [references/article-template.html](references/article-template.html) 為骨架填入所有區塊，確保所有原文段落與清單編號完整對應、外部連結皆設 `target="_blank" rel="noopener noreferrer"`、圖片設 `referrerpolicy="no-referrer"`。
4. **同步更新 `pkg/articles/index.html`**：在 `#article-list` 新增或更新 `<article class="article-card" data-created="YYYY-MM-DD">`，依建立日期由新到舊排序（`.card-meta` 不顯示日期），並正確填寫 `data-type`、`data-perspectives` 與 `data-search`。`index.html` 會自動依所有卡片生成類型與視角篩選膠囊。
5. **驗證交付**：執行 HTML 標籤成對檢查、相對路徑檢查（`../../assets/images/profile/shuk-profile.jpg`、`index.html`、`<slug>.html`）、inline JS 語法檢查（`node --check`），以及確認 `body` 預設具備 `lang-zh` 與 `#summary` / `#content` / `#references` 皆存在。

## Index Card Snippet (`pkg/articles/index.html`)

```html
<article class="article-card"
  data-created="YYYY-MM-DD"
  data-type="深度長文"
  data-perspectives="主視角,次視角1,次視角2"
  data-search="深度長文 中文標題 english title author @handle 關鍵字">
  <div class="card-top">
    <div class="badges">
      <span class="badge type-badge">深度長文</span>
      <span class="badge primary">主視角</span>
      <span class="badge">次視角1</span>
      <span class="badge">次視角2</span>
    </div>
    <span class="card-meta">Author (@handle)</span>
  </div>
  <h2 class="card-title">
    <a class="card-link" href="<slug>.html">中文標題</a>
  </h2>
  <p class="card-orig">Original English Title</p>
  <p class="card-summary">兩到三句繁體中文核心摘要。</p>
  <div class="card-actions">
    <a class="btn" href="<slug>.html">閱讀全文（繁體中文）→</a>
    <a class="btn btn-outline" href="<original_url>" target="_blank" rel="noopener noreferrer">原始來源</a>
  </div>
</article>
```

## Common Mistakes

| 錯誤 | 修正 |
| --- | --- |
| 只放英文原文或把中文藏在按鈕後面 | `body` 必須預設 `class="lang-zh"`，無 JS 也要預設看到繁體中文 |
| `Content` 只寫重點整理而不是完整譯文 | 重點整理放 `#summary`；`#content` 必須完整忠實翻譯原文 |
| 漏掉 `References` 裡的原始來源 URL | 每個條目都必須有 `PRIMARY` 原始來源連結 |
| 新增文章後忘記更新 `pkg/articles/index.html` | 同步新增 `.article-card` 並對齊 `data-perspectives` |
| 在 `pkg/articles/` 以外目錄套用此模板 | 本 skill 僅限寫入 `pkg/articles/` 時觸發與使用 |
