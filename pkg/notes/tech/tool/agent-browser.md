# agent-browser

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/vercel-labs/agent-browser |
| Type | `tool` |
| Author / License | Vercel Labs (`vercel-labs`) / `Apache-2.0` |
| Stats | 56,100 stars (`56.1k`), 3,900 forks (`3.9k`), 111 watching, 989 commits (2026-12-12 via GitHub web) |
| Noted | 2026-12-12 |
| Brief | Vercel Labs 推出的原生 Rust 瀏覽器自動化 CLI 與背景 Daemon, 以精簡 `@e1` 無障礙樹快照大幅降低 Agent Token 消耗 |

## 摘要 (Summary)

`vercel-labs/agent-browser` (`56.1k` stars, Apache-2.0, `https://agent-browser.dev/`) 是專為 AI Agent 打造的瀏覽器自動化引擎, 核心採用 **原生 Rust CLI + 背景 CDP Daemon (`--session` 隔離, 閒置 1 小時自動關閉)**. 它透過 `snapshot -i` 輸出精簡的無障礙樹與 `@e1` 短參考代碼取代肥大的 DOM HTML 或頻繁截圖, 並在點擊等操作內建嚴格可視性/可點性檢查 (元素被遮擋、隱藏或停用時直接失敗而非靜默誤點). 同時支援 Chrome for Testing (預設)、`--cdp`/`--auto-connect`、Lightpanda/Obscura 輕量引擎、iOS Simulator Mobile Safari 與 Browserbase/Browserless 雲端瀏覽器, 並附帶 `agent-browser mcp` (stdio MCP server) 與 `npx skills add vercel-labs/agent-browser`. 適合`高頻網頁操作、E2E 測試與希望大幅節省瀏覽器 Token 的 Agent 工作流` (`建議採用`).

## 它是什麼 (What is it)

為 AI Agent 設計的跨引擎瀏覽器控制層, 架構特點包含:
- **Rust CLI + 背景 Daemon**: 透過 CDP 維持持久化瀏覽器狀態, 支援多 `--session` 隔離, 閒置 1 小時自動清理.
- **`snapshot -i` + `@e1` Refs**: 僅回傳可互動元素的精簡無障礙樹與短編號, 避免把整份 HTML 塞進 Context Window.
- **原生 Skill 與 MCP 雙模**: 可透過 `agent-browser skills get core` / `npx skills add` 當純 CLI Skill 用, 或執行 `agent-browser mcp` 作為標準 stdio MCP Server.

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| Token 效率與互動準確度 | `snapshot -i` 極度精簡; 嚴格檢查遮擋/停用元素防止假成功 | 缺乏 Chrome DevTools 原生的 LCP Trace 或記憶體洩漏分析深度 | 網頁操作與爬蟲/測試效率極高 |
| 執行架構與環境彈性 | 原生 Rust 啟動快; 支援本機 Chrome、Lightpanda/Obscura、iOS Safari 與雲端 Browserbase | 依賴背景 Daemon 與 CDP 連線穩定度; `未 clone 原始碼逐行檢視` iOS 實作細節 | 跨端與雲端擴展能力最強 |
| 整合便利性 | 內建 `skills get core` 與 `agent-browser mcp`, 支援 Vercel `npx skills add` | PR 累積達 `351` 筆, 部分邊緣引擎功能變動可能較快 (`推論`) | 導入門檻極低 |

### Token 效率與互動準確度

- 證據: GitHub README (2026-12-12) 說明 `snapshot -i` 回傳帶 `@e1` 參考編號的精簡無障礙樹, 且 click 操作會在元素隱藏、停用或被覆蓋時直接失敗.
- 優勢: 大幅減少視覺截圖 Token 成本, 同時避免傳統自動化腳本「點了沒反應卻繼續往下跑」的幻覺.
- 劣勢: 若遇到沒有標準無障礙標籤的 Canvas 遊戲或特殊 WebGL 介面, `@e1` 樹會抓不到內部元件 (`推論`).
- 結論: 日常表單填寫、登入、資料擷取與 UI 驗證的首選瀏覽器 CLI.

### 執行架構與環境彈性

- 證據: README 列出預設 Chrome for Testing、`--cdp` / `--auto-connect`、Lightpanda/Obscura 引擎、iOS Simulator Mobile Safari、Browserbase/Browserless, 以及閒置 1 小時自動關閉的背景 Daemon.
- 優勢: 從開發機本機瀏覽器到手機模擬器與雲端無頭瀏覽器皆可用同一套語法操作.
- 劣勢: `未 clone 原始碼逐行檢視` Rust Daemon 的資源釋放與例外復原邏輯.
- 結論: 涵蓋層面最廣的 Agent 瀏覽器控制工具.

## 細節 (Details)

- **官方網站**: https://agent-browser.dev/
- **安裝 Skill**:
  ```sh
  npx skills add vercel-labs/agent-browser
  # 或透過內建指令取得核心 Skill
  agent-browser skills get core
  ```
- **作為 MCP Server 啟動**: `agent-browser mcp` (stdio 模式).
- **常用操作習慣**: 先 `snapshot -i` 取得 `@e1` 編號再執行點擊/輸入, 多任務平行時加上 `--session <name>` 隔離 Cookie 與頁面狀態.
- **本機現況**: 尚未安裝於本機 (`未 clone 原始碼逐行檢視`).

## 相關參考 (References)

- [chrome-devtools-mcp](chrome-devtools-mcp.md) — 專注於 Chrome DevTools 深度除錯、LCP 與記憶體分析的官方 MCP
- [GitHub Repository: vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser)
