---
name: career-roadmap
description: >
    Use when creating, updating, or finding domain career roadmaps, study
    guides, or interview prep tracks under pkg/career-roadmap/. Triggers on:
    "pkg/career-roadmap", "career roadmap", "hft roadmap", "payment roadmap",
    "ai roadmap", "finance roadmap", "infra roadmap", "職涯路線圖", "領域路線圖".
---

# Career Roadmap (`pkg/career-roadmap/`)

以 `pkg/resume/Resume.md` 與 `pkg/resume/jd/` 為事實基準，維護各目標工程與金融領域的職涯路線圖、技術補課指南與面試實戰題庫。

## 位置與概覽 (Where to Find)

- 根目錄：`/Users/shuk/projects/product/bizshuk.github.io/pkg/career-roadmap/`
- 總覽頁：[pkg/career-roadmap/index.html](../../../pkg/career-roadmap/index.html)
- 目錄說明：[pkg/career-roadmap/README.md](../../../pkg/career-roadmap/README.md)

## 資料夾與檔案格式 (Folder & File Format)

```tree
pkg/career-roadmap/
├── README.md          # 跨領域路線圖入口說明
├── index.html         # 靜態總覽頁
└── <domain>/          # 既有領域: ai, business, compliance, finance, game, hft, infra, payment, security
    ├── README.md      # 履歷基準、職級定位、階段路線與 JD 目標矩陣
    ├── guide.md       # 架構實戰指南與題庫
    └── index.html     # 互動式閱讀與進度追蹤頁
```

- `ai/` 另含 `docs/`（純 Markdown AI 工程面試題庫，不可含 `.go` 檔，遵循 `ai/docs/terminology.md`）。

## 建立與更新流程 (Create / Update)

1. 確認目標領域資料夾 `pkg/career-roadmap/<domain>/`；新建領域時同時建立 `README.md`、`guide.md` 與 `index.html`。
2. 履歷事實與 JD 匹配一律對位 `pkg/resume/Resume.md` 與 `pkg/resume/jd/`，不捏造經歷。
3. 更新領域內容後，同步檢查該領域的 `index.html` 是否與 `README.md` / `guide.md` 一致。
4. 若新增領域或調整軌道摘要，同步更新 [pkg/career-roadmap/README.md](../../../pkg/career-roadmap/README.md) 與 [pkg/career-roadmap/index.html](../../../pkg/career-roadmap/index.html)。
