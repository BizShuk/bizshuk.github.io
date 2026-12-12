# tick-stock-panel

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/shy3130/tick-stock-panel |
| Type | `project` |
| Author / License | `shy3130` (38 contributors) / 主體工作台 `MIT`, 專有元件 `Tivelo` 採 `PolyForm Noncommercial License 1.0.0` (`雙重授權`) |
| Stats | 8,900 stars (`8.9k`), 2,200 forks (`2.2k`), 50 watching, 70 open issues, 23 open PRs, 1,414 commits, 40 releases (最新 `v0.4.4`, 5 days ago) (2026-12-12 via GitHub web) |
| Noted | 2026-12-12 |
| Brief | 自架型 A 股量化研究工作台 (自建策略 + 監控 + 回測), 採 Polars + DuckDB + Parquet 引擎與可插拔資料源, 內建 AI 助手與 Open API / MCP Server |

## 摘要 (Summary)

`tick-stock-panel` (TSP) 是一個專注於中國 A 股「自建策略 + 監控 + 回測」的自架型量化研究工作台, 明確不做「AI 薦股」或「漲停預測」. 最大優勢是**資料與運算完全本地化** (Docker / Desktop, DuckDB + Parquet + Polars `1.44` 列式引擎), 並透過自研 `Tivelo Data` 版本化快照與 `Tivelo Backtest` (支援 T+1, 漲跌停與復權規則) 提供可重現回測, 同時開放 `Open API`, `MCP Server` 與 `Page Pack SDK` 方便 AI Agent 與自訂頁面整合. 最大限制是**專有 `Tivelo` 元件採 PolyForm Noncommercial License 1.0.0** (商業用途需另行取得書面授權), 且市場規則深度綁定 A 股. 適合`個人量化研究與非商業回測實驗` (`有條件採用`; 若需商業化部署或非 A 股市場則`不採用`).

## 它是什麼 (What is it)

解決個人量化研究者在自建策略時, 常需在資料清洗, 復權一致性, 回測規則模擬與視覺化看板之間重複造輪子的問題. 整體分為工作台介面, 資料/回測核心與外部擴充層:

| 模組 | 技術 / 入口 | 核心用途 |
| --- | --- | --- |
| Web / Desktop 工作台 | React `18` + TypeScript (`33.1%`) + FastAPI (`Python 3.11+`, `66.1%`) | 策略監控看板, 指標視覺化, 內建 AI 助手 (`⌘K`/`Ctrl+K`) 與工具呼叫稽核 |
| 儲存與計算引擎 | Polars `1.44` (Rust 列式核心) + DuckDB + Parquet + 選配 Numba JIT | 高效讀取與向量化運算本地行情資料 |
| `Tivelo Data` & `Tivelo Backtest` | Python 函式庫 + CLI (專有非商業授權元件) | 資料校驗與不可變快照 (`Tivelo Data`), 模擬 A 股 T+1 / 漲跌停 / 滑價回測 (`Tivelo Backtest`) |
| 擴充與 Agent 介面 | `mcp-server/` + Open API + `Page Pack SDK` + Provider ZIP | 供外部 AI Agent 透過 MCP / Token 權限存取, 以及前端頁面與資料源插件化 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 資料主權與自架架構 | Docker 單容器綁定 `127.0.0.1:3018`, 本機 DuckDB/Parquet 儲存 | 相依體積與本地環境維護成本 (Python 3.11+ / Node 20+) | 本地隱私與可控性極高 |
| 回測真實性與效能 | 不可變資料快照 + A 股規則模擬; 自測網格加速約 `68%` | 效能數據為作者自測, 本次未實測也未逐行檢視核心實作 | 設計切中回測重現痛點 |
| AI 整合與可擴充性 | 原生 `MCP Server`, Token 分權 Open API, 可插拔資料源與頁面 | 部分第三方聚合商贊助連結出現在 README, 需自行篩選 API 來源 | Agent 友善度優於傳統桌面端 |
| 授權邊界與維護風險 | 工作台主體 MIT, 開發活躍 (`v0.4.4`, 1,414 commits) | `Tivelo` 為 `PolyForm Noncommercial 1.0.0`, 市場限於 A 股 | 個人安全, 商用與跨市場受限 |

### 資料主權與自架架構

- 證據: GitHub README 與倉庫結構 (2026-12-12); Docker 預設映射 `127.0.0.1:3018:3018` (`ghcr.io/shy3130/tick-stock-panel:latest`); 近期安全修復強化了路徑校驗, `osascript`, 快取與首次設定 `AUTH_PASSWORD` (>= 6 字元) 限制為本機操作者.
- 優勢: 行情與策略資料皆落地本機 DuckDB 與 Parquet, 預設僅監聽 loopback (`127.0.0.1`), 避免將策略邏輯或持倉資訊上傳至雲端 SaaS.
- 劣勢: `未 clone 原始碼逐行檢視`, 本機若需從原始碼啟動得同時維護 `uv` (Python `3.11+`) 與 `pnpm` (Node `20+`) 雙工具鏈, 且本機磁碟會隨分鐘 K 與快照累積成長 (`推論`).
- 結論: `個人研究部署安全可控`, 建議優先使用官方 Docker image 並維持僅綁定本機或受控內網.

### 回測真實性與效能

- 證據: README 說明 `Tivelo Data` 提供資料校驗, 版本化與日 K / 復權因子不可變快照; `Tivelo Backtest` 模擬 A 股 `T+1`, 漲跌停, 手續費, 滑價與動態/前/後復權; 同機同策略 15 組參數網格基準測試為 `19.47s` (逐次準備) vs. `6.19s` (共享市場面板 + 矩陣編碼), 速度提升約 `68%` 且成交與統計結果一致.
- 優勢: 將「資料快照版本化」與「回測引擎」解耦, 避免常見的未來函數或上游資料源靜默覆寫導致回測結果漂移; 底層以 Polars `1.44` + 選配 Numba JIT 支撐向量化運算.
- 劣勢: 基準測試 (`19.47s` -> `6.19s`) 來自專案 README 自述數據 (`未知` 硬體規格與測試資料集大小), 且 `未 clone 原始碼逐行檢視` 引擎內部細節, 實際大規模分鐘級回測的記憶體峰值仍待實測.
- 結論: 架構設計針對量化回測的「可重現性」與「參數掃描耗時」兩個真痛點, 值得參考其快照與共享面板設計.

### AI 整合與可擴充性

- 證據: 倉庫含 `mcp-server/` 目錄; 支援可獨立切換的日 K / 分鐘 K / 即時報價 / 復權因子來源 (`TickFlow`, `fuyao`, `TdxQuant`, HTTP YAML 或含 `plugin.yaml` 的 Provider ZIP); 前端支援 `Page Pack SDK` (`.js`/`.mjs`/`.tsx`), 後端支援 `extension.yaml` ZIP 與 `tick-chart-indicators` JSON; 內建 AI 助手 (`⌘K`/`Ctrl+K`) 具工具呼叫稽核紀錄與確認機制.
- 優勢: 透過 `MCP Server` 與細粒度 Token 權限控管的 Open API, 可直接把行情查詢與回測能力接進現有 AI coding / agent 工作流, 而非只能停留在封閉的 UI 內操作; AI 助手不代為「預測漲停」, 而是作為研究工具執行者並保留操作確認.
- 劣勢: 各資料源插件 (`TickFlow` 等) 的實際可用性與免費額度受限於上游第三方服務政策 (`未知` 各家最新收費與穩定度); README 亦包含第三方 API 聚合商贊助 (`Modelflare`, `RunningHub`, `x6.ai`), 接外部 LLM 時需自行評估合規性.
- 結論: 擴充性與 MCP / Open API 設計完整, 是此專案相較傳統桌面端看盤軟體最大的架構亮點.

### 授權邊界與維護風險

- 證據: GitHub README 與授權說明 (2026-12-12); 主體工作台採 `MIT` (且 `CONTRIBUTING.md` 含 DCO 與貢獻者再授權條款); `Tivelo` 元件採 `PolyForm Noncommercial License 1.0.0`, 商業使用須經權利人書面授權.
- 優勢: 專案維護極為活躍 (`v0.4.4`, `1,414` commits, 38 位貢獻者), 且官方清楚標示工作台與 `Tivelo` 的授權切割, 減少誤踩版權地雷的機率.
- 劣勢: `PolyForm Noncommercial 1.0.0` 意味著任何商業機構內部生產環境, 付費投顧服務或商業化 SaaS 皆無法直接免費使用 `Tivelo Data` / `Tivelo Backtest`; 此外整個系統的交易規則與資料模型深度綁定中國 A 股 (`T+1`, 漲跌停), 若要用於美股, 新加坡股或加密貨幣需大幅改寫或僅能借鑑架構 (`推論`).
- 結論: `個人非商業 A 股量化研究極具參考價值`; 商業用途或跨市場需求應另尋全 MIT / Apache-2.0 方案.

## 細節 (Details)

- **技術棧**: Python `3.11+` (`FastAPI`, `Polars 1.44`, `DuckDB`, `Parquet`, 選配 `Numba`), Node.js `20+` (`React 18`, `TypeScript`), `uv` + `pnpm`, Inno Setup (Windows Desktop 封裝).
- **官方網站**: `tsp.shy313.com`
- **Docker 快速啟動 (僅綁定本機)**:
  ```sh
  docker run -d --name tick-stock-panel -p 127.0.0.1:3018:3018 ghcr.io/shy3130/tick-stock-panel:latest
  ```
- **本機現況**: 尚未安裝或 clone 於本機 (本次評估依 GitHub 頁面與公開搜尋資料完成, `未 clone 原始碼逐行檢視`).

## 相關參考 (References)

- [GitHub Repository: shy3130/tick-stock-panel](https://github.com/shy3130/tick-stock-panel)
- [HelloGitHub #3576](https://github.com/521xueweihan/HelloGitHub/issues/3576)
- [daily.dev 專案摘要](https://daily.dev/posts/e8s6bk5fi)
- [YouTube 介紹影片](https://www.youtube.com/watch?v=evlwy8k4HOY)
