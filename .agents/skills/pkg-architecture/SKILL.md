---
name: architecture
description: >
    Use when creating, updating, or finding interactive system architecture
    diagrams and viewers under pkg/architecture/. Triggers on:
    "pkg/architecture", "architecture viewer", "architecture diagram",
    "系統架構圖", "架構圖檢視器", "更新架構圖".
---

# Architecture (`pkg/architecture/`)

管理系統架構圖與互動式 SVG / HTML 檢視器。

## 位置與概覽 (Where to Find)

- 根目錄：`/Users/shuk/projects/product/bizshuk.github.io/pkg/architecture/`
- 總覽頁：[pkg/architecture/index.html](../../../pkg/architecture/index.html)

## 資料夾與檔案格式 (Folder & File Format)

```tree
pkg/architecture/
├── index.html                                    # 架構圖總覽索引頁
└── <system>_architecture_viewer.html             # 獨立互動式 HTML + inline SVG 檢視器
```

- **檔名慣例**：`<topic>_architecture_viewer.html`（小寫底線連接，或 kebab-case `.html`）。
- **檔案格式**：單檔自足 HTML5（含 `<meta name="referrer" content="no-referrer" />`、縮放/拖曳控制列、inline `<svg>` 與 `.SVG` 匯出按鈕），無 build step。

## 建立與更新流程 (Create / Update)

1. 確認既有檔案：`ls pkg/architecture/`，若為既有主題則直接更新原檔。
2. 建立或更新 `<topic>_architecture_viewer.html`，確保 SVG `viewBox` 完整、文字不重疊，且縮放／Reset／Download `.SVG` 功能正常。
3. 同步更新 [pkg/architecture/index.html](../../../pkg/architecture/index.html)：在 `.doc-grid` 新增或更新 `<article class="doc-card">`，並更新 `.badge` 與 `<footer>` 計數。
