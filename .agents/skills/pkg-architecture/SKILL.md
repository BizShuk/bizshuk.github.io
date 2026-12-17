---
name: architecture
description: >
    Use when creating, updating, or finding interactive system architecture
    diagrams, viewers, and standalone analysis/explainer HTML pages (from user
    input or codebase analysis) under pkg/architecture/ and keeping
    pkg/architecture/index.html in sync. For generating validated interactive
    architecture diagrams, code-backed architecture analysis, or one-page
    Explainer HTML files, delegate to the archify skill. Triggers on:
    "pkg/architecture", "architecture viewer", "architecture diagram",
    "explainer html", "系統架構圖", "架構圖檢視器", "架構分析頁", "更新架構圖".
---

# Architecture (`pkg/architecture/`)

> **共用規範**：所有 `pkg/*/` 頁面的靜態 HTML、CSS tokens、圖片政策、索引同步與逐行雙語切換格式，一律參照 [pkg/SKILL.md](../pkg/SKILL.md)。

管理系統架構圖, 互動式 SVG / HTML 檢視器, 以及由輸入需求或分析產出的獨立 HTML 頁面 (`Explainer` / 分析報告).

## 位置與概覽 (Where to Find)

- 根目錄：`/Users/shuk/projects/product/bizshuk.github.io/pkg/architecture/`
- 總覽頁：[pkg/architecture/index.html](../../../pkg/architecture/index.html)

## 資料夾與檔案格式 (Folder & File Format)

```tree
pkg/architecture/
├── index.html                                    # 架構圖與分析頁總覽索引
├── <topic>_architecture_viewer.html              # 獨立互動式 HTML + inline SVG 檢視器 (或 archify 架構圖 HTML)
└── <topic>.html                                  # 依輸入需求或分析產出的獨立 HTML (如 archify Explainer / 系統分析 / 比較報告)
```

- **收錄類型**：
  1. **互動式架構圖**：系統架構, 時序, 流程, 資料流, ERD, 狀態機等圖表檢視器.
  2. **輸入 / 分析 HTML 頁**：即使沒有獨立架構圖, 只要是由使用者輸入, 程式碼分析, 架構診斷, 方案比較或 review 產出的單頁 HTML (`Explainer` / 分析報告), 同樣歸檔於 `pkg/architecture/`.
- **檔名慣例**：架構圖檢視器用 `<topic>_architecture_viewer.html`; 通用圖表或分析/Explainer 頁用 `<topic>.html` (小寫底線或 kebab-case).
- **檔案格式**：單檔自足 HTML5 (含 `<meta name="referrer" content="no-referrer" />`, 離線可讀, 無 build step); 架構圖保留縮放/互動控制, inline SVG 與匯出功能.

## 關聯專用 Skill (Associated Special Skill)

- 繪製新的互動式系統架構圖, 時序/流程/資料流/ERD 圖, 執行程式碼庫架構診斷 (`Code Analysis`), 或依輸入/分析結果產出單頁離線 `Explainer` HTML 時, **直接交給 `archify` skill** (已安裝於 `.agents/skills/archify/`), 並將最終產出的 `.html` 放入 `pkg/architecture/`.

## 建立與更新流程 (Create / Update)

1. 確認既有檔案：`ls pkg/architecture/`, 若為既有主題則直接更新原檔.
2. 新建或重構時依產物類型交給 `archify` skill:
   - 架構/流程/時序等圖表 → `archify` native diagram.
   - 依輸入需求, 診斷, 比較或分析整理的說明頁 → `archify` one-page `Explainer` (或獨立自足 HTML).
   - 兩者產出皆直接歸檔至 `pkg/architecture/<topic>.html` (或 `<topic>_architecture_viewer.html`).
3. 若為手動編輯既有檢視器, 確保 SVG `viewBox` 完整, 文字不重疊, 且縮放／Reset／匯出功能正常.
4. 同步更新 [pkg/architecture/index.html](../../../pkg/architecture/index.html)：在 `.doc-grid` 新增或更新 `<article class="doc-card">`, 並更新 `.badge` 與 `<footer>` 計數.
