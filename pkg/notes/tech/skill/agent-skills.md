# agent-skills

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/addyosmani/agent-skills |
| Type | `skill` |
| Author / License | Addy Osmani (`addyosmani`) / `MIT` |
| Stats | 124,300 stars (`124.3k`), 12,900 forks (`12.9k`), 593 watching, `v0.6.19`, 957 commits (2026-12-12 via GitHub web) |
| Noted | 2026-12-12 |
| Brief | 將資深工程師 SDLC 工作流封裝為 26 個 Skills、10 個 Slash Commands 與 5 種審查人格的跨平台 Agent 開發框架 |

## 摘要 (Summary)

`addyosmani/agent-skills` (`124.3k` stars, MIT) 由 Addy Osmani 維護, 把軟體開發生命週期 (SDLC) 拆解成 `26` 個結構化 Skills (`25` 個 SDLC 技能 + `using-agent-skills` meta-skill)、`10` 個 Slash Commands 與 `5` 種專業審查 Agent 人格, 支援 `npx skills add` 一鍵安裝至 Claude Code, Codex, Gemini CLI, Cursor, Copilot, Antigravity, Kiro, OpenCode 等主流工具. 最大優勢是內建**反合理化表格 (Anti-rationalization tables)** 與 `evals/` 測試集 (`26` 個案例檔), 強制 Agent 先寫規格 (`/spec`)、拆計畫 (`/plan`)、先測後寫, 不讓模型「偷懶跳步驟」; 最大風險在於完整流程較重, 小型一次性腳本容易覺得繁瑣. 適合`重視工程紀律、測試與規格驅動開發 (SDD) 的中大型專案` (`建議採用`).

## 它是什麼 (What is it)

一套跨 Coding Agent 的工程流程規範集, 核心組成包含:

| 元件 | 數量 / 內容 | 用途 |
| --- | --- | --- |
| SDLC Skills | `25` 個技能 + `using-agent-skills` | 覆蓋需求釐清、架構設計、TDD、除錯、重構與上線檢查 |
| Slash Commands | `10` 個 (`/spec`, `/plan`, `/build`, `/test`, `/constraints`, `/review`, `/webperf`, `/a11y`, `/code-simplify`, `/ship`) | 提供可預測的階段觸發點, 含 `/build auto` 自動推進迴圈 |
| Agent Personas | `5` 種 (`code-reviewer`, `test-engineer`, `security-auditor`, `web-performance-auditor`, `accessibility-auditor`) | 以不同專業視角獨立審查產出 |
| Checklists & Evals | `7` 份 `references/` 檢查表 + `26` 份 `evals/` 案例 | 驗證 Skill 觸發與抗偷懶行為 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 工程流程與抗偷懶設計 | 內建 Anti-rationalization tables 防止 Agent 跳過測試或規格 | 完整 `/spec -> /plan -> /build -> /ship` 對小改動偏重 | 團隊與長期專案極具價值 |
| 前端與品質專項深度 | 獨立涵蓋 `/webperf`、`/a11y` 與效能/無障礙審查人格 | 後端/系統底層專屬調校較少 (`推論`) | Web 全端開發覆蓋最完整 |
| 跨平台與可維護性 | 支援 `npx skills add` 與 10+ Agent, MIT 授權且有 `evals/` | 26 個技能同時載入時需依賴漸進式揭露控管上下文 | 生態相容性一線水準 |

### 工程流程與抗偷懶設計

- 證據: GitHub README (2026-12-12) 明確列出 `26` 個 skills、`10` 個 slash commands (含 `/build auto`)、`7` 份 `references/` checklists 與 anti-rationalization tables.
- 優勢: 把常見「先寫 code 再補測試」的藉口直接寫進對抗表, 讓 Agent 難以繞過驗證.
- 劣勢: 若未先建立專案規格, 直接跑完整流會顯得步驟較多 (`推論`).
- 結論: 與 `superpowers` 同屬高品質工程工作流框架, 唯本專案更偏重 Web 效能與無障礙專項.

### 跨平台與可維護性

- 證據: README 列出支援 Claude Code, Codex, Gemini CLI, Cursor, Copilot, Antigravity, Kiro, OpenCode, Windsurf, Command Code, 且附帶 `26` 個 `evals/` 案例檔.
- 優勢: 幾乎所有主流 CLI/IDE 都能共用同一套規範, 不受單一廠商綁定.
- 劣勢: `未 clone 原始碼逐行檢視` 各平台適配檔是否完全同步.
- 結論: 適合作為團隊標準 Skill 底座直接引入或局部挑選安裝.

## 細節 (Details)

- **安裝方式**:
  ```sh
  npx skills add addyosmani/agent-skills
  ```
- **常用工作流**: `/spec` (定義規格) -> `/plan` (拆解任務) -> `/build` 或 `/build auto` (實作與驗證) -> `/review` / `/webperf` / `/a11y` -> `/ship`.
- **本機現況**: 尚未安裝於本機 (`未 clone 原始碼逐行檢視`).

## 相關參考 (References)

- [superpowers](superpowers.md) — 同樣強調 TDD 與規格驅動的 Agent 工程工作流框架
- [modern-web-guidance](modern-web-guidance.md) — Google Chrome 團隊維護的現代 Web API 最佳實務指南
- [GitHub Repository: addyosmani/agent-skills](https://github.com/addyosmani/agent-skills)
