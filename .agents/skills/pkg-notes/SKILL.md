---
name: notes
description: >
    Use when organizing, indexing, or finding personal notes, tech evaluations,
    reading briefs, or lists under pkg/notes/, and when the user shares a link,
    article, post, video, GitHub project, tool, service, agent skill, or
    curated list and wants it briefed, summarized, evaluated, or noted down
    under pkg/notes/ (or pkg/notes/tech/ for tech-related topics). Triggers on:
    "pkg/notes", "notes index", "整理筆記目錄", "筆記分類", "更新 notes index",
    "note this down", "brief this", "external brief", "summarize this link",
    "evaluate this repo", "記錄這個", "整理成筆記", "寫成筆記",
    "研究一下這個 skill", "外部工具筆記".
effort: high
context: fork
---

# Notes (`pkg/notes/`)

> **共用規範**：所有 `pkg/*/` 頁面的靜態 HTML、CSS tokens、圖片政策、索引同步與逐行雙語切換格式，一律參照 [pkg/SKILL.md](../pkg/SKILL.md)。

個人閱讀筆記、技術摘要、外部工具評估與片單分類歸檔。

## 位置與概覽 (Where to Find)

- 根目錄：`/Users/shuk/projects/product/bizshuk.github.io/pkg/notes/`
- 總覽頁：[pkg/notes/index.html](../../../pkg/notes/index.html)
- 分類索引：[pkg/notes/index.html](../../../pkg/notes/index.html) · [pkg/notes/tech/index.html](../../../pkg/notes/tech/index.html)

## 資料夾與檔案格式 (Folder & File Format)

```tree
pkg/notes/
├── index.html                 # 筆記總覽與篩選首頁
├── movies/                    # 非技術類筆記 / 片單 (<entity>.html)
└── tech/                      # 技術類筆記
    ├── index.html             # 技術分類與 sub-category 索引
    └── <category>/[<sub-category>/]<entity>.html
```

- **檔名與格式**：單檔靜態 HTML (`.html`)，繁體中文 + English terminology，半形標點；專案／工具用 `<repo-name>.html`，文章／清單用 `<Title（Author）>.html` 或 `<entity>.html`。

## 建立與更新流程 (Create / Update)

1. 確認目標屬於 `pkg/notes/tech/<category>/`（技術）或 `pkg/notes/<category>/`（非技術）；先查重避免重複建檔。
2. 新建 category 或 sub-category（同 category 達 2 份以上同領域筆記）時，同步更新 `pkg/notes/tech/index.html` 或 `pkg/notes/index.html`（若在 `anti-slop/` 另同步 `pkg/notes/tech/anti-slop/index.html`）。
3. 新增、搬移或更新筆記後，同步更新 [pkg/notes/index.html](../../../pkg/notes/index.html) 使其總覽與連結保持最新。

## 外部實體摘要 (External Brief)

目標實體: $ARGUMENTS

把外部實體 (link / article / post / project / skill / list) 研究或摘要後寫入 `/Users/shuk/projects/product/bizshuk.github.io/pkg/notes/`.

- 技術相關 (`tech`): `/Users/shuk/projects/product/bizshuk.github.io/pkg/notes/tech/<category>/[<sub-category>/]<entity>.html`
- 非技術 (`non-tech`): `/Users/shuk/projects/product/bizshuk.github.io/pkg/notes/<category>/[<sub-category>/]<entity>.html`

核心原則: 依實體類型選擇「深度評估 (Evaluation Brief)」或「閱讀摘要 (Reading Brief)」; 每個判斷都要有`證據`才下結論, 結論放最前面.
本 skill 在 subagent 中執行, 看不到主對話; 所需資訊只來自上方目標實體與自行取證.

### 流程 (Workflow)

1. 辨識實體與分流:
    - 類型: 評估型 (`project` / `tool` / `service` / `app` / `skill`) 或 閱讀型 (`article` / `post` / `gist` / `video` / `list`).
    - 領域: 技術相關 (軟體工程, AI/LLM, Agent skills/memory, 開發工具, CLI, Web/rendering, 自架服務, 技術文章與論文) -> 寫入 `pkg/notes/tech/`; 非技術 (電影, 書籍, 生活, 一般閱讀與清單) -> 寫入 `pkg/notes/`.
    - 記下正式名稱與唯一來源 URL 或本機路徑.
2. 決定 category, sub-category 與檔名:
    - 先 `ls /Users/shuk/projects/product/bizshuk.github.io/pkg/notes/tech/` 或 `ls /Users/shuk/projects/product/bizshuk.github.io/pkg/notes/` 沿用既有 category (技術類既有 `anti-slop`, `app`, `claude-code`, `llm`, `memory`, `service`, `skill`, `tool`, `usage`, `video`, `web`; 非技術類既有 `movies`).
    - 既有 category 都不合適才新建 kebab-case 目錄, 並在對應索引 (`pkg/notes/tech/index.html` 或 `pkg/notes/index.html`) 的 `cat-meta` 新增一筆.
    - 對照 `pkg/notes/tech/index.html` 的 sub-category 列 (`anti-slop/coding/`, `anti-slop/design/`, `anti-slop/writing/`, `memory/session/`, `service/generative-media/`, `service/workspace/`, `skill/animation/`, `skill/google-workspace/`, `web/water/`): 屬於某 sub-category 領域就放進該子目錄; 只有一份筆記的領域留在 category 根層.
    - 放進 `anti-slop/` 的筆記, 同步在 `pkg/notes/tech/anti-slop/index.html` 的工具對照表補一列, 標出 `AI output` / `Human output` 是否適用與依據.
    - 同 category 內有 2 份以上筆記共享更窄的領域 -> 新建 kebab-case sub-category, 把它們一起搬入, 修正搬移檔與其他筆記指向它們的相對連結 (`.html`), 並在對應 `index.html` 補上 `<category>/<sub-category>/` 一列.
    - 檔名: 專案 / 工具 / skill 用 `<repo-name>.html` (保留原始大小寫); 文章 / 貼文 / 清單可用 `<標題（作者或來源）>.html` 或 `<entity>.html`. 先執行 `find /Users/shuk/projects/product/bizshuk.github.io/pkg/notes -iname '*<entity>*'` 查重; 同名或同來源筆記已存在時直接更新該檔, 不另建.
3. 蒐集基本 metadata 與原始內容 (見下方取證方式).
4. 撰寫 HTML 筆記:
    - **評估型 (`Evaluation Brief`)**: 從視角表挑 3-5 個`對使用者決策最有影響`的視角 -> 每個視角深挖證據 (原始碼 `path:line`, 文件段落, API 數值, 實測輸出) -> 先寫完各視角與明細再回頭寫結論先行的 `摘要`.
    - **閱讀型 (`Reading Brief`)**: 整理 `Brief` (顯示於 `.summary-box`)、`Metadata` (折疊於 `<details class="meta-details">`)、`Keypoints` (結構化重點條列) 與 `References` (完整連結清單); 若為純片單/書單等清單型內容, 可精簡為標題 + 說明 + 項目清單.
    - 產出格式一律為**獨立單檔 `.html`** (沿用 `pkg/notes/` 既有暖紙色系與結構, 見下方 HTML 頁面規範): 含 `<meta name="referrer" content="no-referrer" />`, topbar 麵包屑與返回 `index.html` 連結, 語意化 HTML (`h1`/`h2`/`h3`, `table`, `pre code`, `ul`/`ol`, `blockquote`), 以及對應相對路徑的 favicon (`assets/images/profile/shuk-profile.jpg`).
5. 若同 category 或 sub-category 已有同類筆記, 在相關參考互相以相對 `.html` 連結指向彼此, 並在摘要點出與它們的差異.
6. 同步更新 `pkg/notes/index.html` 的 `<script id="notes-data" type="application/json">` (新增或更新該筆條目的 `path`, `title`, `summary`, `url`, `category`, `subcat`, `created`)，依 `created` 由新到舊排序，且不在 `index.html` 頁面上顯示日期。
7. 若使用者明確要求同步 Apple Notes (iCloud), 再呼叫 `apple-notes` skill (`notes` CLI) 寫入對應資料夾; 預設只落檔至 `pkg/notes/`.
8. 回報給主對話: 筆記的絕對路徑 (`.html`), 摘要段落原文, 選用的模式與視角, 以及標為 `推論` / `未知` 的項目.

### 取證方式 (Evidence Sources)

| 實體 | 取得 metadata | 深挖證據 |
| --- | --- | --- |
| GitHub project | `gh api repos/<owner>/<repo>` (stars, license, pushed_at, language), `gh api repos/<owner>/<repo>/releases/latest` | `git clone --depth 1` 到 `/tmp/` 或 scratchpad 的獨立空目錄, 只讀不執行; 引用 `path:line` |
| Web link / article / post | WebFetch, `web-fetch` agent 或 `markitdown` | 引用原文段落與 URL anchor; 遇 paywall 或登入防爬無法抓全文時, 改依官方文件或公開一手資料補齊並明確標注限制 |
| Agent skill | 讀 `SKILL.md` frontmatter 與附帶 scripts | 檢查觸發詞, 需要的 tool / 權限, scripts 實際做什麼 |

數值一律附取得日期與方法, 例如 `1286 stars (2026-11-20 via GitHub API)`.
沒有直接證據的判斷標成 `推論`; 查不到就寫 `未知`.

### 視角表 (Perspective Menu — 評估型適用)

依領域挑選, 可自訂, 但每個視角必須能被證據驗證:

| 領域 | 候選視角 |
| --- | --- |
| Agent memory / RAG | 檢索品質, Token 成本, 隱私與資料外流, 整合方式 (hooks / MCP), 維運負擔 |
| Agent skill / plugin | 觸發準確度, 安全邊界 (權限, 外部呼叫), 相依套件, 跨 Agent 可攜性, 維護活躍度 |
| CLI / dev tool | 安裝與相依, 輸出品質, 效能, 可腳本化, 維護活躍度 |
| Web / rendering | 效能與規模, 視覺品質, 瀏覽器相容性, 架構可擴充性, 授權 |
| Self-hosted service | 部署成本, 資料主權, API 完整度, 安全性, 社群與維護 |
| Desktop app | 隱私 (本機 vs 雲端), 平台支援, 整合 (API / MCP), 資源用量, 授權與費用 |
| Usage / cost tracking | 資料來源正確性, 支援的 Agent, 呈現方式, 隱私 |

### 筆記模板與 HTML 規範 (Note Templates & HTML Spec)

產出的 `.html` 檔案採 `pkg/notes/` 統一暖紙排版規範:

- `<html lang="zh-Hant">`, `<meta charset="UTF-8" />`, `<meta name="viewport" content="width=device-width, initial-scale=1.0" />`, `<meta name="referrer" content="no-referrer" />`.
- CSS tokens 與 `pkg/notes/index.html` 一致 (`--bg: #f7f6f2`, `--card: #ffffff`, `--ink: #1f2933`, `--muted: #5c6b76`, `--line: #e6e2d8`, `--header: #f3f1eb`, `--link: #1a5f8a`, `--accent: #c45c26`, `--code-bg: #f3f1eb`), 字體載入 `Montserrat`, `Noto Sans TC`, `Noto Serif TC`, `JetBrains Mono`.
- `.topbar` 包含麵包屑 (`Notes / <top> / <cat> / [<subcat> /] <entity>`) 與導覽按鈕 (`返回 Notes 總覽` 連到 `<rel>/index.html`, 若有來源 URL 附 `來源 ↗`). `<footer>` 第一個 `<span>` 附上 `· created time: YYYY-MM-DD` (依檔案建立日).
- `<article class="note-content">` 內依下述兩種模板結構撰寫語意化 HTML (`<h1>`, `<h2>`, `<h3>`, `<table>`, `<ul>`, `<pre><code>` 等), `<` / `>` 等佔位符必須轉義為 `&lt;` / `&gt;`.

- **Brief 與 Metadata 分離 (硬性規範)**:
  - `Brief` 一律直接顯示於 `<div class="summary-box">`, 不得與 metadata 混在同一張表格或清單.
  - `Metadata` (Source, URL, Local Audio, Media ID, Author, License, Stats, Type, Noted 等) 一律包在預設折疊的 `<details class="meta-details"><summary>Metadata</summary>...</details>` (不加 `open`).
  - 樣式由 `assets/css/notes-tech.css` (技術 / 一般筆記), `notes-book.css` (書單筆記), `notes-movie.css` (電影筆記) 提供, 頁面不重複宣告整組 `:root` 與 `.meta-details` CSS.

#### 模板 A: 評估型 (Evaluation Brief) 內容結構

```html
<h1>&lt;Entity Name&gt;</h1>

<div class="summary-box">
  <p><strong>Brief</strong>: &lt;一句話定位: 它為誰解決什麼問題&gt;</p>
</div>

<details class="meta-details">
  <summary>Metadata</summary>
  <div class="table-wrap">
    <table>
      <thead><tr><th>欄位</th><th>值</th></tr></thead>
      <tbody>
        <tr><td>Source</td><td>&lt;URL 或本機路徑&gt;</td></tr>
        <tr><td>Type</td><td><code>project</code> / <code>link</code> / <code>skill</code></td></tr>
        <tr><td>Author / License</td><td>&lt;作者&gt; / &lt;License, 無則寫 未知&gt;</td></tr>
        <tr><td>Stats</td><td>&lt;stars, forks, last commit, latest release&gt; (&lt;YYYY-MM-DD&gt; via &lt;方法&gt;)</td></tr>
        <tr><td>Noted</td><td>&lt;YYYY-MM-DD&gt;</td></tr>
      </tbody>
    </table>
  </div>
</details>
```

```text
## 摘要 (Summary)
<3-5 行結論先行: 它是什麼, 最大優勢, 最大限制, 適用 / 不適用情境, 建議 `採用` / `觀望` / `不採用` 並附一句理由>

## 它是什麼 (What is it)
<解決的問題, 核心機制或架構, 使用方式; 架構用表格或步驟清單>

## 視角評估 (Perspectives)
| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
### <視角 1..N> (共 3-5 節)
- 證據: <`path:line`, 文件 URL, 數值與取得方式>
- 優勢 / 劣勢 / 結論

## 細節 (Details)
<安裝指令, 設定, 規模數字, 本機現況 (是否已安裝, 版本), 注意事項>

## 相關參考 (References)
- <同 category 的相關筆記, 相對 .html 連結>
- <官方文件, demo, 技術文章, issue>
```

#### 模板 B: 閱讀型 (Reading Brief) 內容結構

適用於文章, 部落格, 社群貼文, 單檔程式碼範例或影片摘要:

```html
<h1>&lt;Title（作者 / 來源）&gt;</h1>

<h2>Brief</h2>
<div class="summary-box">
  <p>&lt;2-4 行說清楚文章背景, 核心主張與適用讀者; 若遇 paywall/防爬改用公開官方文件還原, 需在此註明&gt;</p>
</div>

<details class="meta-details">
  <summary>Metadata</summary>
  <div class="table-wrap">
    <table>
      <thead><tr><th>欄位</th><th>值</th></tr></thead>
      <tbody>
        <tr><td>作者 / 來源</td><td>&lt;作者或來源平台&gt;</td></tr>
        <tr><td>Source URL</td><td>&lt;完整連結&gt;</td></tr>
        <tr><td>Type</td><td><code>reading brief</code></td></tr>
        <tr><td>Noted</td><td>&lt;YYYY-MM-DD&gt;</td></tr>
      </tbody>
    </table>
  </div>
</details>
```

```text
## Keypoints
- <重點主題 1>: <具體重點與機制說明>
- <重點主題 2>:
  - <子項目 1>
  - <子項目 2>

## References
- <標題與來源說明> (<完整 URL>)
```

### 撰寫規則 (Writing Rules)

- 繁體中文 + English terminology, 一律半形標點; 強調用 `<code>` (inline code).
- 評估型的摘要只放結論, 證據放視角小節; 視角表的每個格子都要能在對應小節找到依據.
- 優勢與劣勢都要寫; 某視角找不到劣勢時, 寫出查過哪些來源.
- 數字從原始碼常數或 API 算出時註明「未實測」.

### 常見錯誤 (Common Mistakes)

| 錯誤 | 修正 |
| --- | --- |
| 技術類筆記直接放在 `pkg/notes/` 根層 | 技術類一律放進 `pkg/notes/tech/<category>/` |
| 寫成 `.md` 而非 `.html` | 一律產出單檔 `.html` 並同步更新 `pkg/notes/index.html` |
| 照抄 README 的行銷敘述當優勢 | 回到原始碼或實測找證據, 否則標 `推論` |
| Stats 沒寫日期 | 補上取得日期與方法 |
| 視角太泛 (例如「品質」) | 換成可驗證的具體視角 (例如「檢索命中率」「每幀 draw call」) |
| 在 repo 內 clone 或執行下載的程式 | clone 到 `/tmp/` 或 scratchpad 的獨立空目錄, 只讀 |
| 新建 category 卻沒更新索引 | 在 `pkg/notes/tech/index.html` 或 `pkg/notes/index.html` 補一筆 |
