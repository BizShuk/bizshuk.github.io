---
name: shuks
description: >
    Use when creating, updating, or finding files for the shuks.dev root domain
    landing page, space station canvas animation, privacy policy, ads.txt, or
    robots.txt under pkg/shuks/. Triggers on: "pkg/shuks", "shuks.dev",
    "space animation", "shuks privacy", "ads.txt".
---

# shuks.dev (`pkg/shuks/`)

> **共用規範**：所有 `pkg/*/` 頁面的靜態 HTML、CSS tokens、圖片政策、索引同步與逐行雙語切換格式，一律參照 [pkg/SKILL.md](../pkg/SKILL.md)。

`https://shuks.dev` 根網域專屬靜態目錄（`inf nginx` 將 `shuks.dev` 直接轉至本資料夾）。

## 位置與概覽 (Where to Find)

- 根目錄：`/Users/shuk/projects/product/bizshuk.github.io/pkg/shuks/`
- 首頁動畫：[pkg/shuks/index.html](../../../pkg/shuks/index.html)

## 資料夾與檔案格式 (Folder & File Format)

```tree
pkg/shuks/
├── index.html          # shuks.dev 首頁 (軌道組裝太空站 + 火箭發射動畫)
├── home.css / style.css# 頁面與共用樣式
├── privacy.html        # 隱私權政策頁
├── ads.txt             # Google AdSense ads.txt (來源為 ads repo 的 public/ads.txt)
├── robots.txt          # 爬蟲規則
└── space/              # ES module Canvas 動畫引擎 (main.js, sky.js, station.js, flight.js, force.js, math.js, timeline.js)
```

- **技術棧**：純靜態 HTML5 + CSS + 原生 ES Modules (`<script type="module">`)，無 bundler。

## 建立與更新流程 (Create / Update)

1. 調整動畫行為或視覺時，編輯 `pkg/shuks/space/*.js` 與 `home.css` / `style.css`，確保 `<canvas id="scene">` 與 `#toggle`（暫停動畫）正常運作。
2. 更新 `ads.txt` 時注意與 `ads` repo 的 `public/ads.txt` 來源一致；調整 `index.html` 時保留 `canonical`、`google-adsense-account` 與 `privacy` 連結。
3. 本目錄部署目標為 `shuks.dev`，可使用 `pnpm deploy:liva`（`inf deploy run liva`）發布後驗證首頁與 `/privacy`。
