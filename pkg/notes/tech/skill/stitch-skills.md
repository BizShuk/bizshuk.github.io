# stitch-skills

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/google-labs-code/stitch-skills |
| Type | `skill` |
| Author / License | Google Labs (`google-labs-code`) / `Apache-2.0` |
| Stats | 18,000 stars (`18k`), 1,800 forks (`1.8k`), 11 open issues, 13 open PRs (2026-12-12 via Google Search / GitHub) |
| Noted | 2026-12-12 |
| Brief | Google Labs 官方為 Stitch MCP Server 打造的 Agent Skills 庫, 將設計畫面轉換為 React + Vite、shadcn/ui 與 `DESIGN.md` 前端程式碼 |

## 摘要 (Summary)

`google-labs-code/stitch-skills` (`18k` stars, Apache-2.0) 是 Google Labs 為旗下 AI UI 設計工具 **Google Stitch** 所維護的官方 Agent Skills 庫, 遵循 Agent Skills 開放標準 (`SKILL.md` + `scripts/` 驗證腳本 + `resources/` + `examples/`), 可直接用於 Antigravity, Gemini CLI, Claude Code, Codex, Cursor, GitHub Copilot 與 OpenCode. 它透過遠端 Stitch MCP Server (`https://stitch.googleapis.com/mcp`, 需 `STITCH_API_KEY`) 串接設計稿與程式碼生成, 並拆分為 `stitch-design`、`stitch-build`、`stitch-utilities` 等外掛包, 支援把 Stitch 畫面轉為帶 TanStack Query 與 `DESIGN.md` tokens 的 `react-vite-dashboard` 或 `shadcn/ui` 資料表等元件. 若未使用 Google Stitch 服務則無實際用途; 若已有 Stitch 工作流, 這是**官方標準的 Design-to-Code 橋樑** (`視工作流決定`).

## 它是什麼 (What is it)

專為 Google Stitch 生態打造的 Design-to-Code 技能包:
- **MCP 整合層**: 連接 `https://stitch.googleapis.com/mcp`, 讓 Coding Agent 直接讀取 Stitch 產生的畫面與結構.
- **標準化 Skill 結構**: 每個技能皆包含 `SKILL.md` (指令中樞)、`scripts/` (語法驗證與網路腳本)、`resources/` (風格指南) 與 `examples/` (黃金標準範例).
- **三大套件分組**: 分為 `stitch-design` (設計與 Token 生成)、`stitch-build` (轉譯為 React/Vite/shadcn/ui 程式) 與 `stitch-utilities` (輔助轉換與驗證).

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 設計到程式碼轉換品質 | 內建 `scripts/` 執行器強制驗證語法並附黃金範例, 轉換可信度高 | 強綁定 Google Stitch 生態與 `STITCH_API_KEY`, 非通用設計 Skill | Stitch 使用者必裝 |
| 技術棧與標準相容 | 輸出接軌現代 React + Vite + TanStack Query + shadcn/ui + `DESIGN.md` | 若團隊使用 Vue / Svelte / 原生模板則需自行擴充轉換技能 (`推論`) | 貼合目前主流 React 前端棧 |
| 跨 Agent 與維護度 | 遵循 Agent Skills 開放標準, 支援 Antigravity / Claude / Codex / Cursor 等 | `未 clone 原始碼逐行檢視` 各子技能腳本的驗證嚴格度 | Google Labs 官方積極更新 |

### 設計到程式碼轉換品質

- 證據: GitHub README (2026-12-12) 詳述各 skill 目錄皆含 `scripts/` (Validation & Networking) 與 `examples/` (syntactically valid references), 並提供 `react-vite-dashboard` 與 `shadcn/ui` 轉換範例.
- 優勢: 不只是純文字提示詞, 而是結合可執行驗證腳本降低前端轉譯的語法錯誤.
- 劣勢: 依賴遠端 Stitch MCP Server (`https://stitch.googleapis.com/mcp`), 無離線生成設計稿能力 (`推論`).
- 結論: 顯著縮短從 Stitch 原型走到可運行 React Dashboard 的距離.

### 技術棧與標準相容

- 證據: Google Labs 同步維護 `google-labs-code/design.md` (`30k` stars, Apache-2.0) 規範 `DESIGN.md` 格式, 與本庫高度協作.
- 優勢: 檔案結構標準化, 支援全域或單一 Workspace 安裝.
- 劣勢: 若未申請 `STITCH_API_KEY`, 涉及 MCP 連線的技能將無法運作.
- 結論: 適合已將 Google Stitch 納入設計流程的前端/全端開發者.

## 細節 (Details)

- **Stitch MCP 設定**:
  - Endpoint: `https://stitch.googleapis.com/mcp`
  - Header 認證: `X-Goog-Api-Key = STITCH_API_KEY`
  - 官方設定文件: https://stitch.withgoogle.com/docs/mcp/setup
- **套件分類**: `stitch-design`、`stitch-build`、`stitch-utilities` (可依需求單獨安裝或全裝).
- **本機現況**: 尚未安裝於本機 (`未 clone 原始碼逐行檢視`).

## 相關參考 (References)

- [awesome-design-md](awesome-design-md.md) — 整理各大品牌 `DESIGN.md` 的公開參考庫
- [GitHub Repository: google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills)
