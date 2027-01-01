---
name: pkg
description: Use when creating, updating, or reviewing any static HTML page under pkg/*/, defining shared HTML5/CSS conventions or visual style (color tokens, text color, fonts, headings, callout boxes, border radius), local assets, index syncing, or line-by-line bilingual switching (data-lang / lang-both).
---

# Shared `pkg/*/` Format Contract

所有 `pkg/<domain>/` 子目錄共用的靜態頁面規範。各領域的 `pkg-<domain>` skill 只寫領域專屬規則，通用結構與雙語切換一律依本文件。

## 1. 靜態 HTML 與樣式規範 (HTML & CSS Contract)

- **純靜態頁面**：HTML5 + 共用樣式表 + inline JS，無前端框架與 bundler，可直接以 `file://` 與 GitHub Pages 開啟。
- **必要 `<head>` 標籤**：
  - `<meta name="viewport" content="width=device-width, initial-scale=1.0" />`
  - `<meta name="referrer" content="no-referrer" />`
- **共用樣式表 (Shared Stylesheets)**：頁面樣式一律重用 [assets/css/](../../../assets/css/)，以相對路徑 `<link rel="stylesheet" href="<../ 數量>assets/css/<file>.css" />` 引入，放在 Google Fonts 連結之後；`:root` 色票由樣式表宣告，頁面不再重複。依頁面類型挑選：

    | 樣式表 | 適用頁面 |
    | --- | --- |
    | `article.css` | 一般文章 / 文件頁 (預設)：`pkg/resume/` (含 JD 檔), `pkg/projects/`, `pkg/articles/`, `pkg/playground/` 等 |
    | `jd-company.css` | `pkg/resume/jd/<company>/index.html` 職缺評分表 |
    | `career-ai-chapter.css` | `pkg/career-roadmap/ai/docs/<chapter>/index.html` |
    | `coding-index.css` / `coding-question.css` / `coding-reference.css` | `pkg/coding/` 難度索引 / 題目頁 / 資料結構與參考頁 |
    | `notes-book.css` / `notes-movie.css` / `notes-tech.css` | `pkg/notes/` 書 / 電影 / 技術筆記 |
    | `notes-ml.css` | 疊加用：`pkg/notes/tech/ml/` 演算法筆記，與 `notes-tech.css` 並用 |
    | `skincare.css` | `pkg/skincare/` |
    | `conversation-episode.css` | 疊加用：`pkg/conversation/topics/` 單集頁，與 `article.css` 並用 |
    | `blog-post.css` | 疊加用：`pkg/blog/posts/` 單篇文章頁，與 `article.css`、`lang-switch.css` 並用 |
    | `golang-syntax.css` | 疊加用：含 Go 程式碼高亮 (`.highlight`, `.go-hl`) 的頁面，與主樣式表並用 |

  - **新增頁面**：先找同類型既有頁面沿用其樣式表；沒有對應類型時用 `article.css`。
  - **頁面專屬樣式**：只在樣式表沒有涵蓋時，於頁面 `<style>` 補最小差異，首行以 `/* pkg/<domain>/<file>.html - <purpose> */` 標註歸屬；不得在頁面內重新宣告整組 `:root` 色票或複製樣式表內容。
  - **同類頁面 3 頁以上共用的新樣式**：加進對應樣式表或新增 `assets/css/<domain>-<type>.css` (首行 `/* assets/css/<file>.css - <purpose> */`)，不在各頁複製。
  - **禁止**在 CSS `/* ... */` 註解中寫入星號萬用字元路徑（如 `pkg/*/*`），其中的 `*/` 會提早閉合註解並導致後續整段 `:root` 色票被瀏覽器丟棄。
- **鎖定淺色模式**：非豁免頁面的 `color-scheme: light;` 由共用樣式表宣告 (樣式表缺少時補進樣式表，而非各頁)；若頁面由外部生成器產出且內建深色主題開關，必須覆寫 `[data-theme=dark]`、`@media (prefers-color-scheme: dark)` 並將初始主題鎖為 `light`，避免系統深色模式套用黑底配深色 `--ink` 文字。
- **共用腳本 (Shared Scripts)**：跨頁共用行為放在 [assets/js/](../../../assets/js/)，以相對路徑 `<script src="<../ 數量>assets/js/<file>.js" defer></script>` 引入，不在各頁複製 inline 邏輯。

    | 腳本 | 適用情境 |
    | --- | --- |
    | `textarea-tab.js` | 含 `<textarea>` 的頁面：按 `Tab` 插入 4 個空白、`Shift+Tab` 反向退縮最多 4 個空白 (支援單行與多行選取，並觸發 `input` 事件；略過 `readonly` / `disabled` 與已有 `preventDefault()` 的頁面專屬處理) |

- **外部連結**：一律加上 `target="_blank" rel="noopener noreferrer"`。
- **Brief 與 Metadata 分離規範**：頁面同時包含 `Brief`（摘要／定位）與 `Metadata`（來源、作者、授權、統計數據、收錄日期、Media ID 等後設資訊）時，必須將兩者拆開：
  - `Brief` 預設直接顯示於 `.summary-box`（見 [summary-box.md](references/callout/summary-box.md)），不放進 metadata 表格或清單。
  - `Metadata` 預設折疊於 `<details class="meta-details"><summary>Metadata</summary>...</details>`（不加 `open` 屬性），內部可承載 `table`、`ul` 或 `p`（既有以 `<details class="frontmatter">` 折疊 YAML/key-value 的頁面如 `pkg/career-roadmap/ai/docs/` 維持相同原則）。
  - 樣式定義於共用樣式表（如 `notes-tech.css`、`notes-book.css`、`notes-movie.css`），新增領域需要時補進對應共用樣式表，不在各頁重複複製。

### 1.1 樣式參考 (Style References)

新增、修改或審查樣式時，依類別讀取 `references/<category>/<item>.md`；這些規格落地在 `assets/css/` 樣式表，修改共用樣式時改樣式表本身：

| 類別 | 檔案 | 內容 |
| --- | --- | --- |
| `color` | [tokens.md](references/color/tokens.md) | `:root` 標準色票、區塊底色、禁用變體 |
| `color` | [text.md](references/color/text.md) | 內容文字 `--ink` 與後設資訊 `--muted` 的分界 |
| `typography` | [fonts.md](references/typography/fonts.md) | Google Fonts 標準連結與各字型用途 |
| `typography` | [body.md](references/typography/body.md) | `body` 字族、行高、`code` |
| `typography` | [headings.md](references/typography/headings.md) | 標題襯線體、`h2` 底線 |
| `callout` | [summary-box.md](references/callout/summary-box.md) | 頁首摘要 / 口訣 / 步驟卡 |
| `callout` | [kpi-card.md](references/callout/kpi-card.md) | 量化指標卡 |
| `callout` | [note.md](references/callout/note.md) | 注記 `blockquote` / `.callout` |
| `callout` | [quote.md](references/callout/quote.md) | 他人原文引用 |
| `callout` | [action-box.md](references/callout/action-box.md) | 行動建議 / 結論 / 練習 |
| `radius` | [scale.md](references/radius/scale.md) | 圓角階層 |
| `header` | [breadcrumb-tags.md](references/header/breadcrumb-tags.md) | breadcrumb 結構, 樣式, 右側連結規則, 標題上方多色 tag |

- **Class 命名**：區塊框只用 `callout/` 內的標準名稱，不自創同義類別。
- **豁免（特殊頁面不對齊）**：`pkg/copyright/`（各 App 品牌色）、`pkg/surf/`（深色雜誌風）、`pkg/architecture/*_viewer.html`（深色圖表檢視器）、`pkg/shuks/`（根網域頁）、`pkg/resume/templates/` 與 cover letter（列印用）；`.prompt-block` / `.prompt-code` 等程式碼型區塊視同 `pre`。
- **頁面結構**（nav / footer）依頁面功能決定；有 breadcrumb 的頁面依 [breadcrumb-tags.md](references/header/breadcrumb-tags.md)。

### 1.2 生成式頁面與內嵌 SVG 圖表對齊 (Generator & Embedded SVG Tokens)

當頁面包含 `Archify` 等生成器產出之內嵌 SVG 圖表（如 `.diagram-preview`）時，必須以高權重選擇器（如 `html body .board .diagram-preview.diagram-preview[class]`）覆寫生成器預設暗色變數，將圖表 token 映射回本規範淺色色票：

| 圖表 / 生成器 Token | 對應 `pkg` 淺色值 | 用途 |
| --- | --- | --- |
| `--bg` / `--mask` | `#faf8f3` | 圖表畫布與邊線標籤遮罩底色 |
| `--panel` / `--panel-border` | `var(--card)` / `var(--line)` | 節點卡片底色與外框 |
| `--lane-fill` / `--lane-stroke` | `var(--header)` / `#d6d0c4` | 階段泳道底色與分隔線 |
| `--text` / `--text-muted` / `--edge-label` | `var(--ink)` | 節點主標、副標與流向標籤（高對比深色） |
| `--text-dim` / `--text-faint` / `--arrow` | `var(--muted)` | 次要標籤與一般箭頭線 |
| `--arrow-emphasis` / `--arrow-security` | `var(--accent)` | 主路徑與瓶頸警告流向 |
| `--arrow-dashed` / `--cloud-stroke` | `var(--link)` | 循環/輔助流向與系統節點描邊 |

- 同時將生成器內建 `<script>` 預設主題由 `auto` 鎖定為 `light`（或於載入時強制設為 `light`），避免 `.diagram-preview` 被掛上 `data-theme="dark"` 而套用內嵌暗色 `<style>`。

## 2. 命名、圖片與索引同步 (Naming, Assets & Index Sync)

- **檔名慣例**：小寫 `kebab-case`（領域另有慣例者除外，如 `pkg/coding/` 的 `snake_case` 或 `pkg/architecture/` 的 `<topic>_architecture_viewer.html`）。
- **圖片政策**：一律存放於本地 `assets/images/` 或領域 `assets/` 目錄，禁止熱連結第三方圖床；若必須引用外部圖片，須加上 `referrerpolicy="no-referrer"`。
- **索引同步**：每個 `pkg/<domain>/` 以 `index.html` 作為入口；新增、刪除或更名子頁面時，必須同步更新該目錄 `index.html` 的卡片、連結與計數，並保留返回上層與 `Portfolio`（`../../index.html` 或 `../../../index.html`）的導覽連結。

## 3. 逐行雙語切換規範 (Line-by-Line Bilingual Contract)

適用於提供中英雙語切換的頁面（如 `pkg/articles/`、`pkg/projects/`）：

- **預設語系**：`<body>` 預設帶 `class="lang-zh"`（中文為主，如 `pkg/articles/`）或 `class="lang-en"`（英文為主，如 `pkg/projects/`），確保無 JS 時仍可正常閱讀主語系。
- **CSS 開關規則**（以主要語系 `primary` 與次要語系 `secondary` 區分；以下以 `en` 為主、`zh` 為輔為例，若 `zh` 為主則對調 `en`/`zh`）：

    ```css
    body.lang-zh [data-lang="en"] {
        display: none;
    }
    body.lang-en [data-lang="zh"] {
        display: none;
    }
    body.lang-both [data-lang="en"] {
        display: block;
    }
    body.lang-both [data-lang="zh"] {
        display: block;
        margin-top: 0.25rem;
        padding-left: 0.75rem;
        border-left: 2px solid var(--line);
        color: var(--muted);
        font-size: 0.92em;
    }
    body.lang-both h1 [data-lang="zh"],
    body.lang-both h2 [data-lang="zh"],
    body.lang-both h3 [data-lang="zh"] {
        font-size: 0.78em;
        font-weight: 500;
    }
    ```

- **HTML 逐行配對**：
  - 每個標題（`h1`–`h3`）、段落（`<p>`）、清單項目（`<li>`）、表格儲存格（`<th>`/`<td>`）與引言內，成對放置 `<span data-lang="en">...</span>` 與 `<span data-lang="zh">...</span>`。
  - **禁止**將整篇內文拆成兩大塊 `<div data-lang="en">` 與 `<div data-lang="zh">`（僅結構不同的摘要區如 `#summary` 例外）。
    - 語言中立區塊（`<pre><code>`、`<figure>`、純數字或代碼儲存格）保持單一共享元素，不重複撰寫。
- **切換按鈕**：`.lang-switch` 內放 `data-set-lang="en|zh|both"` 按鈕，點擊時切換 `document.body` 的 `lang-*` class 與按鈕 `.active`。

## 4. 頁面完成狀態 / 已讀標記規範 (Page Done / Read State)

當 `pkg/<domain>/index.html` 需要記錄子頁面或項目的完成／已讀狀態時（如 `pkg/articles/index.html`）：

- **儲存機制（`localStorage`，不用 Cookie）**：全站靜態頁面不使用 `document.cookie`（`file://` 與純靜態託管環境對 cookie 支援不一致且無後端需求）；一律以 `localStorage` 儲存 JSON map `{ "<item-href>": true }`，key 採領域命名（如 `articles-read`）。
- **卡片標記**：每張卡片內放 `<label class="read-toggle"><input type="checkbox" aria-label="已讀: ..." /> 已讀</label>`（寫在 HTML 原始碼中，並以 `!!saved[id] || box.defaultChecked` 初始化），勾選時在卡片上切換 `.is-read` class（如降低透明度與標色 `--ok`）。
- **工具列過濾**：工具列提供 `已讀` 過濾勾選框（`<label class="read-toggle">已讀 <input id="filter-read" type="checkbox" /></label>`），勾選後僅顯示 `.is-read` 項目並即時更新篇數。

## 5. 交付前驗證 (Verification)

1. 確認 HTML 標籤成對、無殘留未封閉元素，且不含 `<meta name="referrer" content="no-referrer">` 遺漏。
2. 確認 `assets/css/` 樣式表的相對路徑可解析：`test -f "$(dirname <file>)/<href>"`。
3. 若含 inline `<script>`，執行 `node -e 'const fs=require("fs"); new Function(fs.readFileSync("<file>","utf8").match(/<script>([\s\S]*)<\/script>/)[1])'` 確認語法無誤。
4. 瀏覽器開啟確認圖片 / SVG 載入、導覽連結可達，雙語頁需確認 `en` / `zh` / `both` 三模式顯示正常。
