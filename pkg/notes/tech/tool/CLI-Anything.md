# CLI-Anything

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/HKUDS/CLI-Anything |
| Type | `tool` |
| Author / License | HKUDS (香港大學數據智慧實驗室) / `Apache-2.0` |
| Stats | 72,900 stars (`72.9k`), 6,700 forks (`6.7k`), 253 watching, 893 commits (2026-12-12 via GitHub web) |
| Noted | 2026-12-12 |
| Brief | 將無原生 CLI 或 GUI 為主的桌面/創作軟體自動封裝為帶 `--json` 與 REPL 的 Agent-Native CLI (`agent-harness/`) |

## 摘要 (Summary)

`HKUDS/CLI-Anything` (`72.9k` stars, Apache-2.0, `https://clianything.cc/`) 解決「AI Agent 難以穩定操作傳統 GUI 軟體」的痛點, 透過自動生成 `agent-harness/` 套件呼叫軟體真實後端, 提供標準化 REPL 與結構化 `--json` 輸出, 讓原本只支援滑鼠點擊的工具變成 Agent-Native CLI. 專案已內建數十個現成 harness (含 Blender, GIMP, Audacity, Shotcut, Kdenlive, LibreOffice, QGIS, OBS Studio, ComfyUI, Mermaid, Draw.io, Obsidian, n8n, PM2, Ollama 等), 並提供 `cli-hub` 與跨平台外掛 (`.claude-plugin`, `.cursor-plugin`, `codex-skill`, `hermes-skill`, `opencode-commands`). 最大價值是**把 GUI 自動化從脆弱的截圖點擊拉回穩定的程式介面**; 最大風險在於各軟體版本更新可能導致生成出來的 harness 失效, 且專案規模龐大 (`292` open PRs) 品質可能因特定軟體而異 (`推論`).

## 它是什麼 (What is it)

由兩部分構成的生態系統:
1. **Harness 生成器與外掛 (`cli-anything-plugin` 等)**: 讓 Coding Agent 自動分析目標軟體的原始碼或 CLI/RPC/檔案格式介面, 生成標準化的 Python/CLI `agent-harness/` 封裝.
2. **`cli-hub` 與預建 Harness 庫**: 直接收錄已驗證的多媒體、設計、辦公與開發工具 CLI 封裝, 支援 Claude Code, Cursor, Codex, Hermes, OpenCode 等 Agent 直接呼叫.

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| Agent 自動化穩定度 | 以真實後端 + `--json` 取代螢幕點擊, 速度快且可重現 | 高度依賴目標軟體本身是否具備無頭/腳本/IPC 接口 | 比純 GUI Computer Use 穩健得多 |
| 預建生態廣度 | 涵蓋 Blender, OBS, GIMP, LibreOffice, ComfyUI, Obsidian 等數十套軟體 | 不同軟體的 harness 成熟度與維護頻率可能不一 (`未知`) | 先找 `cli-hub` 現成包最省時 |
| 安全性與維護成本 | Apache-2.0 開源, 生成程式碼透明可見 | `未 clone 原始碼逐行檢視` 生成的 harness 權限與錯誤處理細節 | 使用第三方預建 harness 前應先審閱 |

### Agent 自動化穩定度

- 證據: GitHub README (2026-12-12) 強調透過 `agent-harness/` 呼叫軟體真實後端 (real backends), 並統一提供互動式 REPL 與 `--json` 輸出模式.
- 優勢: Agent 可直接解析結構化 JSON 狀態, 避開視窗遮擋、DPI 縮放與 UI 改版造成的點擊失敗.
- 劣勢: 若目標軟體完全封閉且無任何命令列或檔案/Socket 接口, 仍無法繞過 GUI (`推論`).
- 結論: 媒體剪輯 (Kdenlive/Shotcut/Audacity) 或 3D/繪圖 (Blender/GIMP) 自動化時極為實用.

### 預建生態廣度

- 證據: README 列出涵蓋 Blender, GIMP, Audacity, Shotcut, Kdenlive, LibreOffice, QGIS, OBS Studio, ComfyUI, Mermaid, Draw.io, Obsidian, n8n, PM2, Ollama 等數十個現成 harness 與 `cli-hub`.
- 優勢: 支援 `.claude-plugin`, `.cursor-plugin`, `codex-skill`, `hermes-skill`, `opencode-commands`, `.pi-extension/cli-anything`, 幾乎不挑 Agent 平台.
- 劣勢: 軟體大改版時 harness 可能需要同步修補 (`推論`), `未 clone 原始碼逐行檢視` 測試覆蓋率.
- 結論: 遇到「想讓 Agent 操作某套桌面軟體」時, 值得先查此專案是否已有現成 harness.

## 細節 (Details)

- **官方網站**: https://clianything.cc/
- **核心設計**: 每個工具封裝於獨立 `agent-harness/`, 提供統一的 `--json` 輸出旗標與 REPL 模式.
- **本機現況**: 尚未安裝於本機 (`未 clone 原始碼逐行檢視`).

## 相關參考 (References)

- [agent-desktop-macos](../skill/agent-desktop-macos.md) — 當軟體沒有後端接口時, 透過 macOS Accessibility Tree 進行桌面 GUI 自動化的替代方案
- [GitHub Repository: HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything)
