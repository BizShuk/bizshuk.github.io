# bizshuk.github.io — 技術脈絡 (Technical Context)

## 專案結構 (Project Structure)

```tree
bizshuk.github.io/
├── .agents/                # agent skills 正本
├── .claude -> .agents      # Claude Code 探索路徑 symlink
├── .grok -> .agents        # Grok 探索路徑 symlink
├── .geminiignore -> .gitignore
├── _config.yml             # 站台語言設定 (zh-Hant)
├── _layouts/               # Jekyll default layout
├── 404.html                # 靜態 404 頁面
├── index.html              # 作品集入口 (inline CSS/JS)
├── package.json            # 任務跑器入口 (無 JS 依賴)
├── pnpm-lock.yaml
├── README.md
├── AGENTS.md
├── README.todo
├── assets/                 # 本地圖片與靜態資源
├── Dockerfile · .dockerignore  # 容器映像; .dockerignore 決定哪些檔案進網站
├── playbook.yml · ansible.cfg  # liva 部署宣告 (service 名 bizshuk)
├── config/                 # 容器的 nginx 設定
├── data/
│   ├── gallery.json        # 作品集卡片資料來源
│   └── params.json         # legacy metadata (未使用)
├── docs/
│   ├── memory/             # 歷史決策紀錄
│   └── terminology.md      # 術語單一定義來源
├── skills/                 # 自建 skill symlink (-> .agents/skills/<name>)
├── sample/                 # 靜態視覺實驗與參考頁面
├── scripts/
│   ├── release-store.sh    # 同步上游 appstore/ 至 pkg/copyright/
│   └── run.sh              # 本機設定前置作業 (run:setup)
└── pkg/
    ├── index.html          # 逐項加入的閱讀清單 (未列入作品集卡片)
    ├── architecture/       # 互動式系統架構圖檢視器
    ├── articles/           # 經典文章頁面集合
    ├── blog/               # 原創個人部落格 (強制中英逐行雙語)
    ├── career-roadmap/     # 職涯路線圖與領域指南
    ├── coding/             # 演算法題庫與 Go 共用套件
    ├── conversation/       # 文字 Podcast: 對話主題與討論問題
    ├── copyright/          # App Store 政策頁目錄
    ├── notes/              # 個人筆記與外部摘要索引
    ├── playground/         # Go 演算法與資料結構實驗沙盒
    ├── projects/           # 履歷專案細節頁 (依公司分組)
    ├── resume/             # 履歷頁, 主稿, PDF, 職缺庫與資料集
    ├── shuks/              # shuks.dev 根網域靜態頁與宣告檔
    ├── skincare/           # 保養, 彩妝, 醫美與成分紀錄
    └── surf/               # 衝浪雜誌頁
```

## 技術棧 (Tech Stack)

- Language: HTML5, CSS3, vanilla JavaScript (`fetch` API)
- Sub-packages: Go (`pkg/coding/go.mod`, `pkg/playground/go.mod`), Python (`pkg/resume/scripts/build_jd_index.py`)
- Framework: 無前端框架
- Build tool: 無全站建置步驟; 履歷 PDF 透過 `pkg/resume/scripts/build-pdf.sh` 產出
- Task runner: `pnpm` (`package.json`, 無 JS dependencies)
- Fonts: Google Fonts (`Cormorant Garamond`, `Montserrat`)
- Image hosting: 本地 `assets/images/`

## 關鍵決策 (Key Decisions)

- Decision 1: 不使用前端框架與 bundler, 根頁與各 `pkg/*` 子頁面保持獨立靜態 HTML, 樣式重用 `assets/css/` 共用樣式表, 腳本各自封裝.
- Decision 2: `index.html` 直接透過原生 `fetch` 讀取 `data/gallery.json`; 若 `link` 為空字串則渲染為 `<div>` 裝飾卡片, 確保有連結與無連結卡片共用同一份資料 schema.
- Decision 3: `data/gallery.json` 僅承載 `pkg/*` 站內連結與純圖片裝飾卡片; 外部社群連結集中於 `index.html` 的 `.external-links` 區塊.
- Decision 4: 圖片資源一律存放本地 `assets/images/`, 避免依賴第三方圖床熱連結.
- Decision 5: 履歷頁以 `pkg/resume/Resume.md` 為主稿, `pkg/resume/index.html` 採手寫 HTML 與主稿手動同步.
- Decision 6: HTML 頁面明確設定 `<meta name="referrer" content="no-referrer">`, 避免將來源網址洩漏給外部網站.
- Decision 7: agent skills 正本統一放在 `.agents/skills/`, 透過 `.claude -> .agents` 與 `.grok -> .agents` 共用同一份來源.

## 模組對應 (Module Mapping)

| 業務領域 (Domain) | 套件/模組 (Package/Module) | 進入點 (Entry Point) |
| --- | --- | --- |
| 個人作品集 (Personal Portfolio) | `index.html`, `data/gallery.json` | `index.html` inline `<script>` 的 `DOMContentLoaded` |
| 履歷展示 (Resume Showcase) | `pkg/resume/`, `pkg/projects/` | `pkg/resume/index.html`, `pkg/projects/index.html`, `pkg/resume/scripts/build-pdf.sh` |
| 衝浪與生活 (Surf & Lifestyle) | `pkg/surf/`, `pkg/skincare/` | `pkg/surf/index.html`, `pkg/skincare/index.html` |
| 技術內容與筆記 (Engineering & Notes) | `pkg/career-roadmap/`, `pkg/coding/`, `pkg/playground/`, `pkg/architecture/`, `pkg/articles/`, `pkg/blog/`, `pkg/notes/` | 各子目錄 `index.html` |
| App Store 政策頁 (App Store Policy Pages) | `pkg/copyright/` | `pkg/copyright/index.html`, `scripts/release-store.sh` |
| 根網域入口 (Shuks Root Domain) | `pkg/shuks/` | `pkg/shuks/index.html`, `pkg/shuks/privacy.html` |

## 開發指南 (Development Guide)

專案標準操作腳本定義於 `package.json`:

- Build: `pnpm run build:pdf` (重新產出履歷 PDF; 其餘靜態頁面無建置步驟)
- Deploy: `pnpm run deploy` 部署 `bizshuk` 容器到 liva (:8329, 設定目錄 `~/.config/bizshuk.github.io/`); push master 時由 pre-push hook 自動執行. GitHub Pages 另外直接託管同一份靜態頁面
- Test: 未偵測到自動化測試設定 (Not detected)
- Setup: `pnpm run run:setup` (執行 `scripts/run.sh` 建立本機設定目錄)

## 慣例 (Conventions)

- Naming: 檔名採 kebab-case (如 `gallery.json`, `uluwatu-dropin.jpg`); CSS class 採 kebab-case (`gallery-item`, `gallery-item-caption`, `external-links`).
- CSS: 頁面重用 `assets/css/*.css` 共用樣式表 (含 `:root` design tokens), 頁內 `<style>` 只補差異.
- Error handling: `index.html` 的 `fetch` 錯誤僅輸出至瀏覽器 `console.error`.
- Logging: 無後端 log, 僅瀏覽器 console.
- Testing: 無自動化測試.
- Image policy: 圖片一律放本地 `assets/images/`, 不 hot-link 第三方圖床.
- Referrer policy: HTML 頁面明確設定 `<meta name="referrer" content="no-referrer">`.
- Interview notes: 面談與 phone screen 詳細紀錄及逐字稿存放在 Gmail label `Work`, 不放進 repo; `pkg/resume/jd/README.md` 僅保留摘要與主旨.
- Comments: 區塊以 `/* path - purpose */` 或 `<!-- section -->` 標註歸屬.
