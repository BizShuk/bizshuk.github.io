# SEOConsole

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/Ubaidofficial/SEOConsole> |
| Type | `project` / `service` |
| Author / License | `Ubaidofficial` / `AGPL-3.0-only` |
| Stats | 0 stars, 0 forks, 4 open issues, no releases, `v0.1.0`, last push `2026-12-13` (2026-12-14 via GitHub API) |
| Noted | 2026-12-14 |
| Brief | 自架多帳號 GSC + GA4 + GTM + Bing + Clarity 資料倉儲與 AI 分析控制台, 內建加密憑證儲存, Ask Chat 與 OAuth 2.1 MCP Server |

## 摘要 (Summary)

`Ubaidofficial/SEOConsole` (前身為 `OpenSiteConsole`, `v0.1.0`, `AGPL-3.0-only`) 是一套以 SvelteKit + SQLite 打造的"全來源自架 SEO 資料倉儲與營運控制台", 將突破 Google 16 個月上限的 GSC 歷史數據, GA4, Tag Manager, Bing, Clarity, CrUX 與實驗統計整合進同一平台, 並內建多模型 Ask Chat 與 `86`-`87` 工具的 OAuth 2.1 MCP Server. 最大優勢是安全工程規格極高——SQLite 內所有憑證皆以 `AES-256-GCM` 加密儲存, 未設 `ADMIN_PASSWORD` 拒絕非本機連線 (`503`), 且破壞性 MCP 動作需兩階段 `confirmation_token` 確認; 最大限制是**所有程式僅在 Demo 資料, Fake Server 與 Unit Tests 下通過 (`932` tests), 從未跑過真實 Google / GA4 / GTM / Clarity API 或正式 Docker 部署**, 且採強傳染性的 `AGPL-3.0-only` 授權. 適合`願意協助除錯接通第一手 API 或研究防禦性 SvelteKit 安全架構的工程團隊` (`建議觀望`: 架構與安全設計極強, 但真實線上 API 尚未實測).

## 它是什麼 (What is it)

把分散在 Search Console, GA4, Google Tag Manager, Bing Webmaster, Clarity 與 CrUX 的數據同步進本地 SQLite (`data/opensiteconsole.db`), 再結合演算法與 AI 輸出排序行動清單:

| 模組 | 核心實作 / 位置 | 能力範圍 |
| --- | --- | --- |
| 本地倉儲與同步 | `better-sqlite3` (`data/opensiteconsole.db`) | 增量回拉最近 3 天並回填突破 16 個月限制的 `date x query x page x country x device` 歷史 |
| 多源整合與寫入 | Google GSC/GA4/GTM, Bing, Clarity, CrUX, 選配 OpenSEO | 異常診斷, 內鏈建議, 站點/GA4/GTM 一鍵初始化 (預覽後寫入), 實驗前後對照與 LLM AI-assistant 流量歸因測試 |
| Ask Chat 與內建 Agent | `@anthropic-ai/sdk` + OpenAI/Gemini/DeepSeek/Kimi/OpenRouter | 共用 MCP 工具查詢倉儲數據, 寫入動作需人員點擊 `Approve`, 內建每日排程審查 Agent |
| MCP 與 OAuth 2.1 Server | `/api/mcp` + `/.well-known/oauth-*` (`docs/agents-and-mcp.md`) | `60` 個唯讀 + `26`-`27` 個寫入工具, 三級 Key 權限 (預設唯讀), `confirmation_token` 雙段刪除確認 |
| 部署與託管控制面板 | `pnpm serve`, `compose.coolify.yaml`, `deploy/cloudflare/`, `cloud/` | 本機/VPS 直接啟動 (已測), 另附尚未實測的 Docker/Cloudflare Container 與多租戶 SaaS 控制面模板 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 真實 API 驗證成熟度 | 附 `DEMO_MODE=1`, `146` 支測試檔 (`932` passing tests) 與無頭瀏覽器測試 | 從未串接過真實 Google / GA4 / GTM / Clarity API, 部分欄位名憑記憶撰寫 | 首次接真帳號幾乎必然需要除錯 (`README.md` 已誠實聲明) |
| 憑證加密與安全邊界 | 憑證以 `AES-256-GCM` 加密存於 SQLite; 非本機無密碼回 `503`; 強防跨站與 SSRF | `APP_SECRET` 未做 KDF 拉伸 (純 SHA-256); 60 個唯讀工具中含會扣 Google 配額的 `inspect_url` | 安全工程深度在同類自架 GSC 專案中居首位 |
| 功能廣度與 Agent 整合 | 少數支援 GA4/GTM 自動建置, 統計校正 SEO/LLM Test 與 OAuth 2.1 免貼 Key 登入 MCP 的工具 | 工具定義載入達 ~33 KB Context 開銷; `cloud/` 與 `deploy/cloudflare/` 僅為未部署原型 | 功能極具野心, 但 MCP 定義對 Agent Context 負擔較大 |
| 授權與社群生態 | 開發節奏極快, 文件 (`known-limits.md`, `features.md`) 極度坦白詳盡 | `AGPL-3.0-only` 授權限制閉源 SaaS 改作; 目前 `0` stars 缺乏外部社群實戰回報 | 適合自用或嚴守 AGPL 開源, 商用衍生產品須謹慎 |

### 真實 API 驗證成熟度

- 證據: `README.md:7, 40-45` 與 `docs/known-limits.md:12-19, 29` 明確記載: 僅驗證過 Demo 資料, `146` 支測試檔 (`932` tests, `未實測`執行 `pnpm test`) 與無頭瀏覽器流程, **從未對真實 Google OAuth, Search Console, GA4, Tag Manager, Clarity, Cloudflare 或 Stripe 運行過** (部分 GTM/GA4/URL Inspection 欄位名稱甚至標註為依賴記憶與摘要抓取, 僅 Bing API 錯誤格式曾用假 Key 打過實網).
- 優勢: 作者把每一處未實測與假設全部列在 `docs/known-limits.md`, 沒有隱藏風險, 也附帶 `DEMO_MODE=1` 可直接預覽全站互動.
- 劣勢: 目前屬於 "測試與架構先行, 真實外部整合待踩坑" 狀態, 首次接入真實 Google/GTM 帳號極高機率遇到欄位或權限邊界問題.
- 結論: `目前應視為實驗性版本`, 適合能動手改 TypeScript 除錯的人, 不適合開箱即用的非技術團隊.

### 憑證加密與安全邊界

- 證據: `src/lib/server/crypto.ts:8-38` 對所有 OAuth Token, API Key 與第三方整合密鑰採用 `AES-256-GCM` 加密寫入 SQLite (未設 `APP_SECRET` 時自動產生 32-byte `.secret` 檔且權限 `0o600`); `src/hooks.server.ts:59-101` 強制檢查跨站請求 (`403`) 與非本機無 `ADMIN_PASSWORD` 拒絕存取 (`503`); `docs/known-limits.md:32-36` 記錄已完成針對路徑滲透, DNS Rebinding, ReDoS 與 SSRF 的自我攻擊測試, 並提示 `APP_SECRET` 僅做單次 `SHA-256` 雜湊.
- 優勢: 解決了多數自架工具把 `refresh_token` 明文存進 SQLite 的痛點, 同時預設對外鎖死與分離讀寫權限.
- 劣勢: `docs/agents-and-mcp.md:11` 指出 `confirmation_token` 雙段確認機制仍無法防止同時擁有 Delete Key 的單一 AI Agent 連呼兩次完成刪除, 因此預設應嚴格鎖定 `Read only` Key 或啟用 `READ_ONLY=1`.
- 結論: `憑證保護與防禦性工程表現極佳`.

### 功能廣度與 Agent 整合

- 證據: `docs/agents-and-mcp.md:9-15` 實作完整 OAuth 2.1 Server (PKCE S256 + 動態註冊 + 60 天輪換 Refresh Token), 支援 Claude 自訂 Connector 免貼 Key 登入, 暴露 `86`-`87` 個 MCP 工具 (文件 `line 10` 記 `86`, `known-limits.md:35` 記 `87`) 並透過測試將 Tool Schema 控制在 `33 KB` 以下; `docs/features.md:46-47` 實作基於歷史視窗雜訊校正的 Split / Redirect / LLM AI-assistant 統計檢定.
- 優勢: 不只是報表看板, 而是少見將因果/統計校正測試, GA4/GTM 初始化與跨源歸因整合進自架平台的實作.
- 劣勢: 單一服務包進 `86+` 工具會佔用較多 Agent 初始 Context, 且 Docker Image (`compose.coolify.yaml`) 與 `deploy/cloudflare/` 尚未實際建置部署過 (`README.md:43-45`).
- 結論: 若要作為個人多源 SEO 中台潛力巨大, 但初期應先以 `pnpm serve` 路線啟動而非直接套用未經實戰的雲端部署腳本.

### 授權與社群生態

- 證據: `package.json:5` 與 `README.md:65` 採用 `AGPL-3.0-only`; GitHub API (`2026-12-14`) 顯示倉庫建於 `2026-11-05`, 目前 `0` stars, `0` forks, `4` open issues, 最後推進 `2026-12-13`.
- 優勢: 單一開發者維持極高密度開發與透明風險揭露.
- 劣勢: `AGPL-3.0-only` 對希望客製後對外提供網路服務的團隊具強傳染性, 且尚無外部使用者生產環境回饋.
- 結論: 個人或內部使用無礙, 商業二次開發前須先評估 AGPL 合規.

## 細節 (Details)

- **安裝與 Demo 試用**:

  ```sh
  git clone https://github.com/Ubaidofficial/SEOConsole.git
  cd SEOConsole
  pnpm install
  cp .env.example .env   # 設 DEMO_MODE=1 可免 Google 憑證體驗
  pnpm dev
  ```

- **規模實測 (`2026-12-14` 透過淺層 clone 檢視, `未實測` 執行 `pnpm test`)**: `146` 支 `.test.ts` 檔 (`docs/known-limits.md:12` 標明 `932` passing), 覆蓋 SQLite 倉儲, AES-256-GCM 加密, 權限守衛與 OAuth 2.1 MCP Server.
- **與同類工具差異**: 相較 [gsc-hub](gsc-hub.md) 輕量即時抓取但明文存 Token 且僅含 GSC/Bing/買鏈, `SEOConsole` 把戰線拉到全數據倉儲 (>16 個月) + GA4/GTM/Clarity + 統計實驗與 Token `AES-256-GCM` 加密, 但成熟度目前停留在未對接真實 API 的 `v0.1.0`; 相較 [OpenGSC](OpenGSC.md) 包含灰黑帽 PBN 與私網索引器, `SEOConsole` 專注白帽技術分析與追蹤健檢.
- **本機現況**: 尚未在本機安裝或執行.

## 相關參考 (References)

- [gsc-hub](gsc-hub.md) — 輕量且已經過日常實戰的 SvelteKit 自架 GSC 中控台 (MIT, 明文存 Token)
- [OpenGSC](OpenGSC.md) — Next.js + Prisma 全功能自架 SEO 平台 (`115` 個 MCP 工具, 含 AI 文案與 PBN/Indexer)
- [GitHub Repository: Ubaidofficial/SEOConsole](https://github.com/Ubaidofficial/SEOConsole)
- [Known Limits & Security Notes](https://github.com/Ubaidofficial/SEOConsole/blob/main/docs/known-limits.md)
