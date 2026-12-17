---
name: notes
description: >
    Use when organizing, indexing, or finding personal notes, tech evaluations,
    reading briefs, or lists under pkg/notes/. For evaluating or summarizing a
    new external link, repo, or skill into pkg/notes/, delegate to the
    external-brief skill. Triggers on: "pkg/notes", "notes index",
    "整理筆記目錄", "筆記分類", "更新 notes index".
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

## 關聯專用 Skill (Associated Special Skill)

- 研究外部連結、GitHub 專案、工具、文章或 skill 並寫入 `pkg/notes/` 時，**直接交給 `external-brief` skill** 執行。

## 建立與更新流程 (Create / Update)

1. 確認目標屬於 `pkg/notes/tech/<category>/`（技術）或 `pkg/notes/<category>/`（非技術）；先查重避免重複建檔。
2. 新建 category 或 sub-category（同 category 達 2 份以上同領域筆記）時，同步更新 `pkg/notes/tech/index.html` 或 `pkg/notes/index.html`（若在 `anti-slop/` 另同步 `pkg/notes/tech/anti-slop/index.html`）。
3. 新增、搬移或更新筆記後，同步更新 [pkg/notes/index.html](../../../pkg/notes/index.html) 使其總覽與連結保持最新。
