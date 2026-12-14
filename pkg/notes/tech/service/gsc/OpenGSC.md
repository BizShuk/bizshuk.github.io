# OpenGSC

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/fenjo26/opengsc> |
| Type | `project` / `service` |
| Author / License | `fenjo26` (`https://opengsc.org/`) / `MIT` |
| Stats | 71 stars, 40 forks, 0 open issues, no GitHub releases (`package.json` `v1.19.0`), last push `2026-12-13` (2026-12-14 via GitHub API) |
| Noted | 2026-12-14 |
| Brief | 自架 VPS 的全能型 SEO 作業系統, 結合多帳號 GSC/GA4/Clarity 看板, 115 工具 MCP Server, AI 內容生成套件與選配 Expired Drops / PBN / 私網索引器 |

## 摘要 (Summary)

`fenjo26/OpenGSC` (`v1.19.0`, `MIT`) 是一款建構於 Next.js 16 + Prisma 7 + SQLite 的重裝自架 SEO 平台 (`71` stars, 支援包含簡體中文在內的 `8` 種介面語言). 最大優勢是功能覆蓋極廣——從多帳號 GSC 彙總, AEO 品牌能見度, 毒性外鏈 (`Disavow`), 競品研究, AI 文案流水線 (自動推播 WordPress) 到內建 `115` 個工具的 MCP Server (`含 EXPLAIN 字節碼守衛的只讀 SQL 查詢工具`); 最大限制是系統高度膨脹 (`1,653` 個檔案, 夾帶 `ssh2`, `playwright`, `socks` 等重型依賴), `Account.refresh_token` 與 `seoSettings` 仍明文存於 SQLite, 且內建**違反搜尋引擎規範的 Private Indexer (Doorway/Cloaking) 與 PBN/Drops 模組** (雖預設隔離且未啟用). 適合`能自主控管 VPS 資安與合規邊界, 需要一站式 GSC + AI 寫作 + 代理查詢 MCP 的重度 SEO 營運者` (`有條件採用`: 僅建議使用其白帽分析與 MCP 模組, 私網索引器對正式網域具極高拔權風險).

## 它是什麼 (What is it)

將傳統 SaaS SEO 套件, 多帳號 Search Console, 內容產製與網域管理全數塞進單一 VPS 實例 (`Next.js 16.4.6` + `Prisma 7.9.1` + `better-sqlite3`):

| 層級 / 模組 | 技術 / 位置 | 核心功能 |
| --- | --- | --- |
| 核心控制台與多語系 | Next.js `16.4.6` + React `19` + Tailwind v4 (`src/app/`) | 8 語系切換 (含 `zh` 簡體中文), 單一工作區多人角色 (`isOwner` + 密碼成員), 帳號與站點分離 |
| SEO 與 AEO 模組 | `src/app/api/aeo/`, `backlinks/`, `audit/`, `ai-readiness/` | GSC/GA4/Clarity 整合, Striking Distance, 內容衰退, 排名追蹤, AEO 引用佔比與外鏈毒性檢測 |
| AI 內容與發布套件 | `/seo-tools`, `/publishing`, `src/lib/seo/` | 競品研究, 實體大綱, 文章生成 (BYOK API key) 與 WordPress 自動發布 |
| `115` 工具 MCP Server | `/api/mcp` (`src/lib/mcp/tools*.ts`, `sqlGuard.ts`) | 分為 `local`, `quota`, `net`, `paid` (`confirm: true` 門檻) 四級, 並附安全驗證後的唯讀 SQLite 查詢 |
| 選配高風險灰黑帽模組 | `src/lib/drops/`, `src/lib/pbn/`, `src/lib/indexer/`, `docs/RESPONSIBLE-USE.md` | 過期網域 (`Drops`) 挑選與復活, PBN 連結網絡, 以及透過 DNS/UA Cloaking 的 `Private Indexer` |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 功能完整性與多語系 | 支援 8 語系 (含簡中), 涵蓋 GSC, AEO, 排名, 外鏈, 內容生成到 WordPress 發布 | 全庫達 `1,653` 檔且涵蓋灰黑帽模組, 維護與安全審計面極大 | 功能最像全套商用 SEO SaaS 的開源替代品 |
| MCP 架構與 AI 協作 | `115` 工具分 4 個成本層級 (`paid` 需 `confirm: true`), `execute_sql_query` 含 EXPLAIN 字節碼阻斷憑證洩漏 | `115` 工具對 Agent 上下文負荷重; 帶 `?token=` URL 參數形式降權僅讀 | MCP 成本防護與 SQL 沙盒防線設計極為考究 |
| 安全邊界, 憑證與合規 | Bearer Token (`ogsc_`) 改採 `<prefix>:sha256:<hex>` 雜湊儲存; 備份支援 OpenSSL AES-256-CBC 加密; `safeFetch` 防 SSRF | `Account.refresh_token` 與 `User.seoSettings` 仍為 SQLite 明文欄位; `Private Indexer` 明確違反 Google 規範 | 白帽模組可用, 但須確保 SQLite 磁碟安全並禁用 Doorway 模組 |
| 部署門檻與維護活躍度 | 附一鍵 VPS 安裝腳本 `install.sh` 與 `compose.yaml`; `266` 支測試檔, 截至 `2026-12-13` 持續高頻更新 | 依賴 `ssh2`, `socks`, `playwright` (可選) 與 `sharp` 原生編譯, `install.sh` 需 `sudo` 執行; 無正式 GitHub Release | 適合熟悉 Docker / VPS 的玩家, 建議優先走 Docker Compose 而非直接 `sudo curl\|bash` |

### 功能完整性與多語系

- 證據: `README.md:39-53` 列出 `en`, `ru`, `uk`, `fr`, `es`, `de`, `zh` (簡體中文), `nl` 八種介面語系並同步 Telegram/Slack 告警語系; `git/trees/main` (`2026-12-14` via GitHub API) 顯示全庫 `1,653` 個檔案 (其中 `src/` 佔 `1,353` 個), 涵蓋 AEO, Drops, PBN, SERP Monitor, Local Grid 與瀏覽器擴充 (`extension/`).
- 優勢: 不需再自己拼裝多個 SEO 外部服務與文字寫作工具, 一套面板就能從關鍵字研究一路跑到發布 WordPress.
- 劣勢: 許多模組 (如 `SERP Monitor`, `AEO`, `DataForSEO`) 仍需自備付費第三方 API Key 或代理池 (`proxies.ts`), 並非純靠免費 Google API 就能跑完全部功能.
- 結論: `極為強大的 All-in-one SEO 工作台`, 但普通站長可能只會用到其中 30% 的功能.

### MCP 架構與 AI 協作

- 證據: `docs/MCP-SETUP.md:8-44` 將 `115` 個工具分成 `local`, `quota`, `net`, `paid` 四層, 其中花費 AI 或 DataForSEO 點數的 `3` 個 `paid` 工具強制要求 `confirm: true` 才會執行, 並提示可由連線中的 Agent 免費代勞寫作; `src/lib/mcp/sqlGuard.ts:1-20` 對開放自由查詢的 `execute_sql_query` 實作三層防禦, 包括用 SQLite `EXPLAIN` 走訪 bytecode 來封鎖任何讀取 `shareToken`, `credentials`, `password`, `InstanceSetting` 等機密欄位的 `SELECT` (包含 CTE 與子查詢).
- 優勢: 把 "呼叫這支工具會不會燒錢 / 扣 Google 配額" 與 "資料洩漏風險" 直接設計進 MCP 工具契約裡.
- 劣勢: 一次掛載 `115` 個工具會明顯膨脹 Claude Code 或 Cursor 的 Tool Schema Context (`推論`); 且雖然 `sqlGuard` 用 `EXPLAIN` 過濾機密欄位, 仍屬把原始資料庫開放給 LLM 下 SQL 的高權限設計.
- 結論: `MCP 分級計費提醒是業界少見的優秀設計`.

### 安全邊界, 憑證與合規

- 證據: `src/lib/security/apiTokens.ts:1-38` 將原本明文儲存的 `mcpToken` 升級為 `<prefix>:sha256:<hex>` 格式 (建立時僅顯示一次, 保留 12 字元識別前綴並於舊 Token 首次使用時自動轉雜湊); `src/lib/backup/crypto.ts:1-38` 提供相容 OpenSSL 的 `AES-256-CBC` (`PBKDF2 200k`) 資料庫備份加密; `src/lib/security/safeFetch.ts` 實作私有位址 SSRF 防護; 但 `prisma/schema.prisma:28-55` 顯示 `Account.refresh_token`, `Account.access_token` 與 `User.seoSettings` 仍為無加密字串欄位; `docs/RESPONSIBLE-USE.md:6-18` 官方明文承認 `Private Indexer` 採 doorway pages 與 UA/DNS cloaking, 違反 Google/Bing/Yandex 規範並可能導致整批網域被拔除索引.
- 優勢: 作者對於安全漏洞修補 (如 Token 雜湊化, `sqlGuard` 三層防護) 與高風險功能的責任揭露非常誠實.
- 劣勢: 核心 OAuth `refresh_token` 未加密落盤, 加上內建 `ssh2`, `socks` 與灰黑帽索引器模組, 若公司資安合規審計較嚴格會面臨阻礙.
- 結論: `使用前必須明確劃清白帽與黑帽邊界`, 絕不可將正式品牌主站掛進 `Private Indexer` 或 `PBN` 模組.

### 部署門檻與維護活躍度

- 證據: `package.json:77-103` 相依 `next@16.4.6`, `prisma@7.9.1`, `better-sqlite3`, `ssh2`, `socks`, `nodemailer`, `recharts` 及可選 `playwright`; `README.md:30` 提供 `curl ... install.sh | sudo bash`, 並提供 `compose.yaml` (`file:/data/prod.db`); `package.json:24` 串列 `266` 個測試檔 (`未實測` 執行 `npm run test:unit`).
- 優勢: 單一 SQLite (`prod.db`) 即可運作 (`MySQL` 文件註明為實驗性質無 parity 保證), 開發者直到 `2026-12-13` 仍保持高強度推進 (`v1.19.0`, `0` open issues).
- 劣勢: `curl | sudo bash` 安裝腳本與大量原生套件 (`better-sqlite3`, `sharp`, `prisma`) 權限較高; 無 GitHub Releases 標籤封存紀錄 (`404`).
- 結論: `強烈建議以 compose.yaml 容器隔離部署`, 避免直接在宿主機跑 `sudo` 安裝腳本.

## 細節 (Details)

- **建議啟動方式 (Docker Compose, 優於 `sudo install.sh`)**:

  ```sh
  git clone https://github.com/fenjo26/opengsc.git
  cd opengsc
  cp .env.template .env   # 填入 NEXTAUTH_SECRET, NEXTAUTH_URL, GOOGLE_CLIENT_ID/SECRET
  docker compose up -d
  ```

- **MCP 連線端點**: `https://<your-domain>/api/mcp` (`Authorization: Bearer ogsc_...`, 在 Settings -> Integrations 產生).
- **規模實測 (`2026-12-14` 透過 GitHub API 檢視, `未實測` 執行 `npm run test:unit`)**: 全庫 `1,653` 檔 (`src/` `1,353` 檔), `266` 支測試檔, `115` 個 MCP 工具, 支援 `8` 種 UI 語系.
- **與同類工具差異**: 相較 [gsc-hub](gsc-hub.md) (SvelteKit 輕量純數據與買鏈) 與 [SEOConsole](SEOConsole.md) (SvelteKit 嚴謹加密但未過實網 API 驗證), `OpenGSC` 是體積與功能都最大的 Next.js 全端 SEO 套件 (多了 AI 寫作, Drops, PBN 與私網索引器), 但也帶來最高的依賴複雜度與合規風險.
- **本機現況**: 尚未在本機部署或執行.

## 相關參考 (References)

- [gsc-hub](gsc-hub.md) — 輕量 SvelteKit 自架多帳號 GSC 與 `generativeAi` 追蹤平台 (`MIT`)
- [SEOConsole](SEOConsole.md) — 整合 GSC/GA4/GTM/Clarity 並以 `AES-256-GCM` 加密憑證的控制台 (`AGPL-3.0`, 尚未實測真 API)
- [GitHub Repository: fenjo26/opengsc](https://github.com/fenjo26/opengsc)
- [Responsible Use & Risk Disclosures](https://github.com/fenjo26/opengsc/blob/main/docs/RESPONSIBLE-USE.md)
- [MCP Setup Guide](https://github.com/fenjo26/opengsc/blob/main/docs/MCP-SETUP.md)
