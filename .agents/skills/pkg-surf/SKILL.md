---
name: surf
description: >
    Use when creating, updating, or finding surf trip logs, quiver/board
    details, or spot notes under pkg/surf/. Triggers on: "pkg/surf",
    "surf page", "衝浪頁", "衝浪筆記", "板櫃", "浪點".
---

# Surf (`pkg/surf/`)

> **共用規範**：所有 `pkg/*/` 頁面的靜態 HTML、CSS tokens、圖片政策、索引同步與逐行雙語切換格式，一律參照 [pkg/SKILL.md](../pkg/SKILL.md)。

衝浪頁（ocean editorial）：以長卷軸雜誌版面呈現衝浪足跡、板櫃與浪點筆記。

## 位置與概覽 (Where to Find)

- 根目錄：`/Users/shuk/projects/product/bizshuk.github.io/pkg/surf/`
- 衝浪頁：[pkg/surf/index.html](../../../pkg/surf/index.html)

## 資料夾與檔案格式 (Folder & File Format)

```tree
pkg/surf/
└── index.html          # 頁面本體 (ocean editorial，樣式與捲動顯影腳本 inline)
```

- **關聯資源**：
  - `assets/images/personal/surf/` — hero（Uluwatu 照片）與內文照片
  - `data/gallery.json` — 首頁 gallery tile 連入本頁
- **技術棧**：純手寫 HTML5 + inline CSS/JS，含 `<meta name="referrer" content="no-referrer">`，無資料層與 build step。

## 建立與更新流程 (Create / Update)

1. 新增照片放進 `assets/images/personal/surf/`，在 `pkg/surf/index.html` 以 `../../assets/images/personal/surf/<filename>` 引用。
2. 更新衝浪足跡、板櫃或浪點筆記時直接編輯 `pkg/surf/index.html`，維持既有 ocean editorial 版面與捲動顯影 (`IntersectionObserver`) 結構。
3. 修改完成後在瀏覽器開啟 `pkg/surf/index.html` 或推送至 GitHub Pages 確認圖片載入與捲動顯影正常。
