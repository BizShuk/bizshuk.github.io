---
name: copyright
description: >
    Use when creating, updating, syncing, or finding App Store policy, privacy,
    or copyright & attribution pages under pkg/copyright/. Triggers on:
    "pkg/copyright", "app policy", "privacy policy", "copyright page",
    "release-store", "App Store 隱私權", "版權頁".
---

# Copyright & App Policies (`pkg/copyright/`)

> **共用規範**：所有 `pkg/*/` 頁面的靜態 HTML、CSS tokens、圖片政策、索引同步與逐行雙語切換格式，一律參照 [pkg/SKILL.md](../pkg/SKILL.md)。

維護 BizShuk Apple 平台 App 的 App Store 介紹頁、隱私權政策與版權歸屬頁。

## 位置與概覽 (Where to Find)

- 根目錄：`/Users/shuk/projects/product/bizshuk.github.io/pkg/copyright/`
- 總覽頁：[pkg/copyright/index.html](../../../pkg/copyright/index.html)
- 同步腳本：[scripts/release-store.sh](../../../scripts/release-store.sh)

## 資料夾與檔案格式 (Folder & File Format)

```tree
pkg/copyright/
├── index.html              # 所有 App 政策頁卡片總覽
└── <app_route>/            # 既有: MinimalBrowser, castlan, golive, iphone_sync, learnvocab, md-viewer, push, tally
    ├── index.html          # App 介紹頁
    ├── privacy.html        # 隱私權政策 HTML
    ├── copyright.html      # 版權與第三方歸屬 HTML
    ├── app-icon.png        # App icon (供 index.html 卡片顯示)
    └── preview/            # App Store 截圖預覽
```

## 建立與更新流程 (Create / Update)

1. 若來源為本機 iOS/macOS 專案 `../iphone/<app>/appstore/`，優先透過 `pnpm release:store`（`./scripts/release-store.sh`）同步至 `pkg/copyright/<app_route>/`。
2. 手動新增或編輯 `<app_route>/` 內頁面時，維持純靜態 HTML5 + `<meta name="referrer" content="no-referrer">` 與現有輕/深色 CSS tokens。
3. 新增 App 或變更路由、平台支援版本時，同步更新 [pkg/copyright/index.html](../../../pkg/copyright/index.html) 內的 `<article class="card">` 卡片。
