# scroll-craft

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/nateherkai/scroll-craft |
| Type | `skill` (含設計規範文件, vanilla JS/CSS scroll engine, 驗證腳本與 Claude Code plugin) |
| Author / License | Nate Herk (`@nateherkai`, `@natey-dev`) / `MIT` (`LICENSE`) |
| Stats | 6.3k stars, 875 forks, 9 open issues, 25 open PRs, 16 commits, version `0.3.1` (`75d81f7`), last commit ~3 months ago (2026-12-12 via GitHub web) |
| Noted | 2026-12-12 |
| Brief | 以「防 AI 同質化 + 真實捲動驗證」為核心的 scrollytelling / 互動式落地頁 Agent Skill |

## 摘要 (Summary)

`nateherkai/scroll-craft` (`nateherk-design` plugin) 是一套把「互動設計規範, 不可修改的捲動引擎 (`scrollcraft.js/.css`) 與無頭瀏覽器視覺驗收」綁在一起的網頁開發 skill. 最大優勢是用 8 種互斥頁面文法, `FINGERPRINTS.md` 去重複閘門, 嚴格排版/對比度底線與 Playwright 逐幀檢查來根治 AI 網頁千篇一律與死捲動 (`dead scroll`) 問題; 最大限制是**作者僅在 Windows 上實跑過 (尚未在 macOS 實測建置)**, 且需要完整版 `ffmpeg` + `playwright-core` + Chrome. 建議`選擇性採用`: 適合製作高質感品牌落地頁或借鏡其 `taste.md` / `uniqueness.md` / `verify.md` 驗證思維; 一般後台或文字型頁面不需套用.

## 它是什麼 (What is it)

解決的問題: AI 生成的落地頁不是千篇一律 (三欄卡片 + 紫藍漸層 + `01/06` 計數器), 就是做了一堆捲動動畫卻出現文字對比度過低, 影片卡在海報幀或手機版標題折行爆掉. 它將製作流程拆為固定元件 (`plugins/nateherk-design/skills/scroll-craft/`):

| 元件 | 路徑 / 內容 | 職責 |
| --- | --- | --- |
| 設計規範與流程 | `SKILL.md` + 11 份 `references/` (`uniqueness.md`, `feel.md`, `taste.md`, `devices.md`, `verify.md` 等) | 強制先定情緒曲線 (feeling curve), 單一峰值 (peak-end rule), 8 種互斥文法與反 AI slop 清單 |
| 捲動引擎 | `engine/scrollcraft.js` + `.css` | 提供影片逐幀 scrub, pinned 段落, 橫向軌道與 `--sc-p` CSS 變數; **明定每個專案不可修改引擎本身** |
| 指紋防重複閘門 | `<workspace>/FINGERPRINTS.md` (`EXAMPLES.md` 示範) | 每個新頁面必須在 6 個維度 (grammar, nav, hero, act shape, close, signature move) 至少 4 項異於既有紀錄 |
| 自動化腳本與驗收 | `scripts/` (`doctor`, `workspace`, `kie`, `encode`, `serve`, `shoot`, `worldflight-assert`) | 環境健檢, 影片轉碼成可 scrub 格式, 本機起站與 headless Chrome 逐幀截圖驗證 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 防同質化與設計品質 | 8 種互斥文法 + 6 維指紋閘門 + 明確 refuse list | 高度主觀強硬, 不配合自訂套版或常見 SaaS 格線 | 治 AI 味落地頁極有效 |
| 自我驗證與視覺品管 | Headless Chrome 逐捲動點查 dead scroll, 透明度與逐行對比度 | 需另裝 `playwright-core` 與 Chrome, 無法取代人眼審美 | 驗證機制值得抄進其他前端 skill |
| 安全邊界與外部依賴 | 無自動 hooks, 預設綁 `127.0.0.1:4500`, 零強迫付費 API | 需完整 `ffmpeg` (精簡版會報錯); 選用 `api.kie.ai` 生片花費高 | 自備素材零成本且安全可控 |
| 跨平台與維護活躍度 | MIT 授權, 支援 Codex / Claude Code / OpenCode | README 誠實標註「僅於 Windows 跑過, 未在 Mac 實測」; 3 個月未更新 | Mac 上使用需先跑 `doctor.mjs` 排雷 |

### 防同質化與設計品質

- 證據: `README.md` (`What it actually does`, `Craft, and how the page actually feels`, 2026-12-12); `references/approved-collection.md` 整理 10 個已驗收網站標準 (`0.3.0`).
- 優勢: 把設計直覺轉成可檢查的硬規則——例如「相鄰兩幕不能有相同情緒」「最多兩個字體家族, 行寬 45–75ch」「深色底文字需三軸補償」「禁止相同卡片網格, 漸層字, em dash, 假數據儀表板與 AI 紫漸層」.
- 劣勢: 規則極度強勢, 若使用者本來就想要標準 SaaS pricing/feature grid 頁面, skill 會主動拒絕並要求重規劃.
- 結論: `目前看過最像資深創意總監的互動網頁設計標準`.

### 自我驗證與視覺品管

- 證據: `README.md` (`It checks its own work`); YouTube 實測影片 (`watch?v=iUB-7xAkuk0`, 2026-11-22, 實測 `75d81f7` 版於 OpenCode + Ollama); Awesome Skills 評測 (2026-11-27).
- 優勢: 不只是「截一張首屏圖看一看」, 而是用 headless Chrome 走訪每個捲動位置, 專門抓三種隱形 bug: (1) 捲動無畫面變化的 `dead scroll`、(2) 永遠沒升到 `opacity: 1` 的淡入文案、(3) 在合成後背景最亮幀下的逐行文字對比度, 以及默默沒解碼成功的影片海報幀; 最後輸出 contact sheet 供人類審閱.
- 劣勢: 驗證腳本依賴使用者自行在 build 目錄安裝 `playwright-core` 與系統 Chrome, 無法零環境設定直接開跑.
- 結論: `verify.md` + contact sheet 的自動化驗收設計是本專案最大技術亮點.

### 安全邊界與外部依賴

- 證據: Awesome Skills 原始碼安全審閱 (2026-11-27): 無 `hooks` 自動執行, `serve.mjs` 預設監聽 `127.0.0.1:4500` (需 `--lan` 才對外), 選用 `KIE_AI_API_KEY` 呼叫 `api.kie.ai`; `README.md` (`Requirements`, `Honest limitations`).
- 優勢: 支援「純自備照片與影片」路線 (`0` API key, `0` 額外費用); 6 支 Node 腳本皆為可讀原始碼, 只在被呼叫時執行且寫入限制於 workspace 目錄.
- 劣勢: 若啟用 `kie.ai` 生成多段 continuous-world 影片成本可觀; 且常見的精簡版 `ffmpeg` (~50 filters, 缺 `scale` 或 WebP muxer) 會導致轉碼報出誤導性語法錯誤, 必須靠 `doctor.mjs` 先抓出真實 `ffmpeg` 路徑.
- 結論: 安全性乾淨, 使用前務必依 `README` 先跑 `doctor.mjs`.

### 跨平台與維護活躍度

- 證據: `README.md` (`Honest limitations`: `"Only ever run on Windows... no build has been done on a Mac"`); GitHub 顯示最新 commit `75d81f7` (`0.3.1`, 約 3 個月前, 16 commits, 9 open issues, 25 open PRs, 2026-12-12).
- 優勢: 10 個範例網站是用 Codex 建置完成, 證明不綁死 Claude Code, 任何能讀檔, 跑指令與看瀏覽器的 coding agent 都能直接使用 `SKILL.md`.
- 劣勢: **macOS 尚未被作者實戰驗證過** (雖然腳本寫了 `SCROLLCRAFT_FFMPEG` / `SCROLLCRAFT_CHROME` 路徑覆寫, 實際上仍在 Mac 踩坑風險較高, `推論`: macOS Homebrew `ffmpeg` 通常完整, 主要需注意 Chrome 路徑與 Playwright 權限); 且近 3 個月無新 commit, PR 累積 25 筆未合併.
- 結論: Mac 使用者建議先拿一個單頁測試 `doctor.mjs` 與 `shoot`, 不要一開始就壓在趕死線的專案上.

## 細節 (Details)

- **相依需求**: Node `18+`, 完整版 `ffmpeg`, `playwright-core` + Chrome (`KIE_AI_API_KEY` 為選配).
- **安裝方式 (僅列出, 尚未安裝於本機)**:
  ```sh
  # Claude Code plugin
  /plugin marketplace add nateherkai/scroll-craft
  /plugin install nateherk-design

  # 或手動克隆後先跑環境健檢
  git clone --depth 1 https://github.com/nateherkai/scroll-craft.git
  node scroll-craft/plugins/nateherk-design/skills/scroll-craft/scripts/doctor.mjs
  node scroll-craft/plugins/nateherk-design/skills/scroll-craft/scripts/workspace.mjs --ensure
  ```
- **本機現況**: 尚未安裝於本機 (本次透過公開 GitHub 頁面, YouTube 實測與安全審閱紀錄完成評估).

## 相關參考 (References)

- [pixelfx](pixelfx.md) — 同目錄下的 Web 視覺特效與動畫 skill
- [svg-scene-atlas](svg-scene-atlas.md) — SVG 場景動畫 skill
- [line-art-animation](line-art-animation.md) — 線條動畫 skill
- [impeccable](../../anti-slop/design/impeccable.md) / [taste-skill](../../anti-slop/design/taste-skill.md) — 同樣針對網頁「反 AI slop」的設計規範 skill, 但 `scroll-craft` 更聚焦在捲動時間軸與逐幀驗證
- [GitHub Repository: nateherkai/scroll-craft](https://github.com/nateherkai/scroll-craft)
- [Awesome Skills Security Review: Scroll Craft](https://awesome-skills.com/skills/scroll-craft)
