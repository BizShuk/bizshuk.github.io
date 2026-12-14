# gsc-hub

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/izzipizzy/gsc-hub> |
| Type | `project` / `service` |
| Author / License | `izzipizzy` (`https://izzyypizzy.com`) / `MIT` |
| Stats | 26 stars, 19 forks, 2 open issues, `v0.14.0` (`2026-12-11`), last push `2026-12-11` (2026-12-14 via GitHub API) |
| Noted | 2026-12-14 |
| Brief | 自架型多帳號 Google Search Console 中控台, 整合 SEO 組合分析, AI Overviews/AI Mode 流量追蹤, 唯讀 MCP Server 與選配買鏈/索引提交工作流 |

## 摘要 (Summary)

`izzipizzy/gsc-hub` (`v0.14.0`, `MIT`) 是一款以 SvelteKit + SQLite 建構的自架多帳號 Google Search Console 中控台, 主打免付費替代 `seogets` 等 SaaS 工具, 並針對多站點 SEO 營運者提供跨帳號彙總, 進階診斷 (`Striking Distance`, `Cannibalization`, `Content Decay`), 生成式 AI 流量 (`scope=generativeAi`) 與內建唯讀 MCP Server (`/api/v1/mcp`). 最大優勢是查詢指標不落盤 (僅存記憶體 60 分鐘), 具備嚴謹的公開曝露安全閘門 (`503` 拒絕無認證公開啟動) 與可依站點授權的唯讀 MCP/CLI; 最大限制是資料庫內的 Google OAuth `refresh_token` 以明文儲存, 介面與部分設定偏俄文優先 (`Russian-first`), 且內含選配商業推廣連結 (買鏈與索引服務帶作者推薦分潤參數). 適合`管理多個 Google 帳號與大量站點的個人站長或技術 SEO` (`有條件採用`: 本機 loopback / 可信內網使用極佳, 若要公開聯網部署須自行補強磁碟加密並留意俄語介面).

## 它是什麼 (What is it)

將多個 Google 帳號的 Search Console 資料整合至單一介面, 同時補上 AI Agent 存取入口與外部 SEO 工作流:

| 模組 | 技術 / 位置 | 核心能力 |
| --- | --- | --- |
| Web 控制台與圖表 | Svelte `5` + SvelteKit + Tailwind v4 (`src/routes/`) | 多帳號總覽, 站點分組, 16 個月關鍵字走勢圖 (手寫 SVG), Google 演算法更新疊圖與自訂站點事件 |
| SEO 與 AI 流量分析 | `src/lib/server/analytics.ts`, `site-ai.ts` | 跨站或單站檢視 `Striking Distance`, 關鍵字自相殘殺, CTR 基準, 內容衰退與 `AI Overviews/AI Mode` 點擊曝光 |
| 持久化與安全閘門 | `better-sqlite3`, `src/lib/server/guard.ts`, `auth-session.ts` | Loopback 單人免登入或 `ADMIN_EMAIL` 多人角色權限; 儲存 OAuth Token, 站點分組, 12h URL Inspection 快取 |
| 機器 API 與 MCP | `src/lib/server/mcp.ts`, `api-keys.ts`, `cli/` | Bearer Key 依站點隔離 (越權回 `404`), 9 個唯讀 MCP 工具, 5 個 Agent Skills 與獨立 CLI |
| 選配外部擴充 | `magiclinks.ts`, `magic369.ts`, `backlink-fetch.ts`, `bing.ts` | Bing WMT / IndexNow, XML River / DataForSEO 索引檢查, NeuralIndexer, FieldLink / 369Team 買鏈與每週回鏈巡檢 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 部署成本與架構簡潔度 | 單一 Node 容器 + SQLite `./data/gsc-hub.db`, 附開箱即用 `compose.yaml` | 依賴 Node `22.18+` 與新版本套件 (`Svelte 5.60`, `Vite 8.4`); 預設設計偏重 macOS OrbStack | 本機或單機 Docker 部署極輕量, 維運幾乎零成本 |
| 資料主權與隱私邊界 | Search Analytics 指標僅存記憶體 60 分鐘不寫入硬碟; OAuth Scope 可自行收緊 | `google_accounts` 表的 `access_token`/`refresh_token` 以明文儲存於 SQLite; 買鏈外發會送出網址 | 不依賴第三方 SaaS 託管 GSC 資料, 但須守護本機 `./data` 檔案權限 |
| 安全性與曝露防護 | 偵測非 loopback 未設登入直接回 `503`; 外部爬蟲帶 SSRF 驗 IP; MCP 全唯讀且逐站隔離 | 同一把 API Key 呼叫 REST `POST /api/v1/site-events` 仍可寫入事件; 回鏈檢查預設用 `Googlebot` UA | 安全邊界設計遠優於一般個人 side project, 唯需分開管控 Key 用途 |
| 社群, 測試與維護節奏 | 更新極密集 (`v0.14.0` 已支援 `2026-05` 起的 `generativeAi`), 含 `81` 支 Vitest 測試檔 | 介面按鈕與訊息偏俄語優先; 內建買鏈服務夾帶作者 Affiliate 推薦碼 (`X-Referal-ID`) | 個人主導但工程紀律高, 使用者應理解語系與選配商業整合邊界 |

### 部署成本與架構簡潔度

- 證據: `compose.yaml:1-33` 定義單一 `gsc` 服務, 掛載 `./data:/data` 並綁定 `127.0.0.1:5173:3000` (避開 Google OAuth 拒絕 `.local` redirect 問題) 及 OrbStack `gsc.local`; `package.json:18-44` 指定 `node>=22.18.0` 與 `better-sqlite3`, 無 Postgres 或 Redis 外部依賴.
- 優勢: 不需複雜微服務或外部資料庫, 備份只需複製單一 SQLite 檔案, 初次啟動還有網頁 Setup Wizard 自動產生 `AUTH_SECRET`.
- 劣勢: `README.md:530` 路線圖指出未來若要做長週期跨月背景彙總才考慮引入 Postgres, 現階段大量站點的跨月即時扇出查詢仍受限於 Google API 速率與記憶體快取.
- 結論: `個人或小型團隊自架門檻極低`.

### 資料主權與隱私邊界

- 證據: `README.md:396-400` 與 `src/lib/server/accounts.ts:27-33` 與 `src/lib/server/db.ts:12-13` 確認 `google_accounts` 表的 `access_token` 與 `refresh_token` 直接寫入 SQLite `TEXT` 欄位無加密; 反之 API Key 存 `token_hash` (`db.ts:182`), 登入密碼用 `@node-rs/argon2` (`package.json:34`); `README.md:34` 指出預設 OAuth scope 為可寫入的 `webmasters` (為了送 sitemap).
- 優勢: 關鍵字與流量數據完全不傳第三方分析 SaaS, 只停留在記憶體 60 分鐘; 若不需送 sitemap, 依文件改一行 `src/auth.ts` 即可降為唯讀 `webmasters.readonly`.
- 劣勢: 一旦機器磁碟或 `./data/gsc-hub.db` 外洩, 攻擊者可直接取得所有已綁定 Google 帳號的 `refresh_token`.
- 結論: `極適合本機私用`, 若要放上公網 VPS 務必做好磁碟加密與帳號權限隔離.

### 安全性與曝露防護

- 證據: `src/lib/server/guard.ts:79-89` 檢查若 `exposed` 為真且未設登入與 admin 帳號, 強制回傳 `503` 拒絕服務; `src/lib/server/backlink-fetch.ts:31-56` 在抓取外鏈頁時用 `ipaddr.js` 逐跳驗證 DNS 解析必須為公開 IP, 防堵 SSRF; `src/lib/server/mcp.ts:27-85` 實作 `9` 個唯讀 JSON-RPC 工具並以 `allowsSite` 限制 Key 可見站點; 但 `README.md:164-167` 明確提醒同一把 Bearer Key 可呼叫 `POST /api/v1/site-events` 寫入事件.
- 優勢: 從 OAuth 回呼保護, SSRF 防禦到外曝 `503` 斷路器都寫進自動化測試, 顯著降低誤將本機免登入工具暴露至公網的災難風險.
- 劣勢: `backlink-fetch.ts:12` 預設以 `Googlebot/2.1` User-Agent 抓取外部頁面 (且直連時會暴露伺服器真實 IP, 除非另配 SOCKS 代理).
- 結論: `安全設計相當紮實`, 且 README 誠實揭露風險邊界.

### 社群, 測試與維護節奏

- 證據: `tests/` 目錄共有 `81` 支 `*.test.ts` (`2026-12-14` 統計, `未實測` 執行 `pnpm test`), `README.md:392` 記載共 550+ 測試; GitHub Releases (`2026-12-11`) 已發佈至 `v0.14.0`, 第一時間跟進 Google Search Console `scope=generativeAi` API; `README.md:25` 明確標註 `Russian-first` 介面, 且 `README.md:187` 揭露 FieldLink 註冊連結與 369Team header (`X-Referal-ID`) 帶作者推薦分潤.
- 優勢: 作者在真實日常業務上高頻迭代 (追蹤至最新 2026 年 AI Overviews API), 測試覆蓋率與文件透明度高.
- 劣勢: Stars 僅 `26` 顆屬小眾精品專案, 非俄語使用者會遇到部分俄文按鈕/提示, 且對不打算買鏈的人來說 `/magiclinks` 相關模組屬於多餘功能 (未設 Key 時會隱藏).
- 結論: `技術品質遠高於同星等專案`, 適合作為自架 GSC + MCP 後端底座.

## 細節 (Details)

- **啟動指令 (Docker Compose)**:

  ```sh
  git clone https://github.com/izzipizzy/gsc-hub.git
  cd gsc-hub
  docker compose up -d --build
  ```

- **連接 Claude Code / MCP Client**:

  ```sh
  claude mcp add --transport http gsc-hub https://your-hub.example.com/api/v1/mcp \
    --header "Authorization: Bearer gsk_your_key"
  ```

- **規模實測指標 (`2026-12-14` 透過淺層 clone 靜態檢查, `未實測` 執行 `pnpm test`)**: 含 `81` 支 `.test.ts` 測試檔, `9` 個唯讀 MCP 工具與 `5` 個隨附 Agent Skills.
- **與同庫既有筆記差異**: 相較 [seo-skills](../../skill/seo/seo-skills.md) 與 [claude-seo](../../skill/seo/claude-seo.md) 屬於載入 AI Agent 的 Skill 工作流 (要靠使用者自己匯出 GSC CSV 或自寫 script 串接 API), `gsc-hub` 是獨立常駐的多帳號 Web 儀表板與 MCP 資料中台, 兩者剛好互補 (可用 Agent 透過 `gsc-hub` MCP 即時拉取多站點 GSC 數據).
- **本機現況**: 尚未在本機部署或執行.

## 相關參考 (References)

- [SEOConsole](SEOConsole.md) — 整合 GSC, GA4, GTM, Bing 與 Clarity 並加密 Token 的多帳號控制台 (尚無實盤 API 驗證)
- [OpenGSC](OpenGSC.md) — 全功能自架 SEO OS (`115` 個 MCP 工具, AI 文案套件與高風險私網模組)
- [seo-skills](../../skill/seo/seo-skills.md) — 跨 10 宿主 SEO / GEO Skill 工作台 (可搭配本服務的 MCP 或匯出資料使用)
- [claude-seo](../../skill/seo/claude-seo.md) — 全站技術 SEO / GEO 稽核與多格式報告 Skill
- [tick-stock-panel](../tick-stock-panel.md) — 同在 `service/` 下設計嚴謹的自架資料看板專案參考
- [GitHub Repository: izzipizzy/gsc-hub](https://github.com/izzipizzy/gsc-hub)
- [MCP Setup Guide](https://github.com/izzipizzy/gsc-hub/blob/main/docs/MCP-SETUP.md)
