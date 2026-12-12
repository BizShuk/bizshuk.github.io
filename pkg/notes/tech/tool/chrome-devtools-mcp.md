# chrome-devtools-mcp

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/ChromeDevTools/chrome-devtools-mcp |
| Type | `tool` |
| Author / License | Chrome DevTools Team (`ChromeDevTools`) / `Apache-2.0` |
| Stats | 63,400 stars (`63.4k`), 5,200 forks (`5.2k`), 251 watching, 1,807 commits, 68 releases (`v1.16.0`), 193 contributors (2026-12-12 via GitHub web) |
| Noted | 2026-12-12 |
| Brief | Chrome DevTools 官方提供的 MCP Server + CLI + 8 個除錯 Skills, 讓 Coding Agent 直接檢查 DOM、Network、Console 與 LCP 效能追蹤 |

## 摘要 (Summary)

`ChromeDevTools/chrome-devtools-mcp` (`63.4k` stars, Apache-2.0, 99.8% TypeScript) 是 Chrome DevTools 團隊官方維護的瀏覽器除錯橋接器, 同時提供 MCP Server、`chrome-devtools` CLI 以及 `8` 個專屬除錯 Skills (`chrome-devtools`, `chrome-devtools-cli`, `a11y-debugging`, `cookie-debugging`, `debug-optimize-lcp`, `inspect-in-devtools`, `memory-leak-debugging`, `troubleshooting`). 相比單純操作頁面的無頭工具, 它的核心優勢是**直接暴露完整的 DevTools 診斷能力 (Performance Trace, CrUX, Memory Leak, A11y, Cookie)**; 但需特別注意它預設可能會將 trace URL 送往 CrUX API 且收集使用統計 (可透過 `--no-performance-crux` 與 `--no-usage-statistics` 關閉), 且僅支援 Chrome / Chrome for Testing.

## 它是什麼 (What is it)

將 Chromium DevTools Frontend (`for_agents/`) 能力封裝為給 AI Agent 使用的三種介面:
- **MCP Server**: 讓支援 MCP 的 Agent 連線控制 Chrome 實例並讀取 Runtime 診斷資料.
- **`chrome-devtools` CLI**: 供偏好命令列呼叫的 Agent 或腳本使用 (支援 `--slim`, `--headless`, `--isolated` 等模式).
- **8 個官方 Skills**: 針對 LCP 效能優化、記憶體洩漏排查、無障礙檢查與 Cookie 除錯提供標準化診斷流程.

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 除錯與效能分析深度 | 原生具備 LCP trace、記憶體洩漏與 DevTools 內部檢查能力 | 僅支援 Chrome / Chrome for Testing, 不支援 Safari 或 Firefox | 前端除錯與效能調校首選 |
| 隱私與遙測控制 | 提供 `--no-performance-crux`、`--no-usage-statistics` 等明確開關 | 預設行為會回報使用統計或向 CrUX API 查詢 trace URL, 且暴露頁面內容給 MCP 客戶端 | 敏感環境務必加上關閉遙測旗標 |
| 維護與問題追蹤 | Google 官方團隊高頻更新 (`v1.16.0`, 193 位貢獻者) | GitHub 僅為唯讀鏡像 (Read-only mirror), 回報 Bug 需至 `crbug.com` | 穩定度與官方支援度極高 |

### 除錯與效能分析深度

- 證據: GitHub README (2026-12-12) 列出 `8` 個官方 skills (`debug-optimize-lcp`, `memory-leak-debugging`, `a11y-debugging`, `cookie-debugging`, `inspect-in-devtools` 等) 與 `--slim` / `--headless` / `--isolated` 執行旗標.
- 優勢: 不只是「點按鈕跟截圖」, 而是能真正抓出前端效能瓶頸與記憶體洩漏根因.
- 劣勢: 若只需單純爬蟲或高併發 E2E 自動化操作, 體積與互動設計不如 `agent-browser` 輕量精簡 (`推論`).
- 結論: 開發期深度除錯用 `chrome-devtools-mcp`, 大規模頁面操作與低 Token 互動用 `agent-browser`.

### 隱私與遙測控制

- 證據: README 明確警告工具會將瀏覽器內容暴露給 MCP 客戶端, 並提供 `--no-performance-crux` (停用傳送 trace URL 至 CrUX API)、`--no-usage-statistics` (或環境變數 `CHROME_DEVTOOLS_MCP_NO_USAGE_STATISTICS`) 與 `CHROME_DEVTOOLS_MCP_NO_UPDATE_CHECKS`.
- 優勢: 透明揭露遙測與安全邊界, 且全部提供顯式停用機制.
- 劣勢: `未 clone 原始碼逐行檢視` 預設未傳這些旗標時的確切封包內容.
- 結論: 接上公司內網或已登入帳號的 Chrome 時, 建議搭配 `--isolated` 或手動關閉遙測旗標.

## 細節 (Details)

- **官方文件**: https://developer.chrome.com/docs/devtools/agents
- **常用隱私與隔離旗標**:
  - `--isolated`: 使用獨立暫存 Profile, 避免讀取個人已登入憑證
  - `--no-performance-crux`: 停止將效能測試的 URL 送往 CrUX API
  - `--no-usage-statistics` (或 `CHROME_DEVTOOLS_MCP_NO_USAGE_STATISTICS=1`): 停用使用統計
  - `CHROME_DEVTOOLS_MCP_NO_UPDATE_CHECKS=1`: 停用更新檢查
- **Repo 性質**: GitHub 為 Chromium DevTools Frontend 的唯讀鏡像, Issue 須提交至 `crbug.com`.
- **本機現況**: 尚未直接評估本機安裝版次 (`未 clone 原始碼逐行檢視`).

## 相關參考 (References)

- [Chrome DevTools MCP：讓 Claude Code 直接控制已登入的 Chrome 瀏覽器](../claude-code/Chrome%20DevTools%20MCP：讓%20Claude%20Code%20直接控制已登入的%20Chrome%20瀏覽器（作者：Jerry%20Wang%20@jerry_wang_1109）.md) — 實戰連接已登入 Chrome 的中文教學筆記
- [agent-browser](agent-browser.md) — 針對低 Token 與嚴格互動檢查設計的 Rust 瀏覽器 CLI
- [GitHub Repository: ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp)
