---
name: projects
description: >
    Use when creating, updating, or finding resume project detail pages
    (architecture deep-dives per company) under pkg/projects/. Triggers on:
    "pkg/projects", "project page", "project detail", "專案頁", "專案細節",
    "履歷專案", "新增專案頁".
---

# Projects (`pkg/projects/`)

> **共用規範**：所有 `pkg/*/` 頁面的靜態 HTML、CSS tokens、圖片政策、索引同步與逐行雙語切換格式，一律參照 [pkg/SKILL.md](../pkg/SKILL.md)。

履歷專案細節頁：依公司分組，每個專案一頁架構深度說明 (背景, 設計, 流程, 收益)，由履歷頁連入。

## 位置與概覽 (Where to Find)

- 根目錄：`/Users/shuk/projects/product/bizshuk.github.io/pkg/projects/`
- 索引頁：[pkg/projects/index.html](../../../pkg/projects/index.html)
- 上游入口：[pkg/resume/index.html](../../../pkg/resume/index.html) 的經歷 bullet 以 `../projects/<company>/<slug>.html` 連入

## 資料夾與檔案格式 (Folder & File Format)

```tree
pkg/projects/
├── index.html              # 依公司分組的專案索引 (company section + tree list)
└── <company>/              # 公司目錄, kebab-case (如 bytedance/)
    ├── <slug>.html         # 專案細節頁 (inline CSS/JS)
    └── <slug>.svg          # 選用: 同名架構圖, 頁內以 <figure><img> 引用
```

- **檔名**：kebab-case，`<slug>.svg` 與 `<slug>.html` 同名。
- **細節頁結構**：
  - `<title>` 為 `<Project Title> | Resume Projects`，含 `<meta name="referrer" content="no-referrer">`。
  - Breadcrumb `<nav class="nav-links">`：`← Resume` (`../../resume/`)，相關專案頁，`Portfolio` (`../../../index.html`)。
  - 語言切換：`data-set-lang` 按鈕 (`en` / `zh` / `both`) 切換 `body.lang-*`（預設 `lang-en`），依 [pkg/SKILL.md](../pkg/SKILL.md) 逐行成對包覆 `<span data-lang="en">` 與 `<span data-lang="zh">`。
  - 架構圖：`<figure><img src="<slug>.svg" alt="...">`，`alt` 描述 before / after 重點。
- **索引項目**：`index.html` 中每家公司一個 `<!-- company: <Name> -->` + `<section class="company">`，每個專案一個 `<li class="project">` (`<h3><a>` 標題 + 一句英文 `<p>` 摘要)。

## 建立與更新流程 (Create / Update)

1. 以同公司既有頁 (如 `bytedance/network-asyncrpc.html`) 為範本複製，保留 inline 樣式, 語言切換與 breadcrumb；新公司則建立 `pkg/projects/<company>/`。
2. 英文與繁中段落編號與標題逐一對應；內容只寫有依據的事實與數據，數字與履歷 bullet 一致。
3. 需要架構圖時產出同名 `<slug>.svg` 放在同目錄並以相對路徑引用。
4. 在 `pkg/projects/index.html` 對應公司 section 新增 `<li class="project">`；新公司則新增整個 company section。
5. 在 `pkg/resume/index.html` 對應經歷 bullet 加上連結；若履歷主稿需同步，依 `pkg-resume` skill 處理 `pkg/resume/Resume.md`。
6. 瀏覽器開啟頁面確認 en / zh / 雙語三種模式顯示正常, SVG 載入, breadcrumb 連結可達。
