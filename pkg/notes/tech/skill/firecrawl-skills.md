# firecrawl-skills

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/firecrawl/skills |
| Type | `skill` |
| Author / License | Firecrawl (`firecrawl`) / `ISC` |
| Stats | 194 stars, 40 forks, 3 watching, 6 open PRs, 85 commits (2026-12-12 via GitHub web) |
| Noted | 2026-12-12 |
| Brief | Firecrawl 官方 Agent Skills 發行總目錄, 統整網頁搜尋/爬取/互動 (`core`), SDK 整合 (`build`), 研究工作流 (`workflows`) 與 Alexandria 資料市集技能 |

## 摘要 (Summary)

`firecrawl/skills` 是 Firecrawl 官方為 Claude Code, Cursor 與 OpenAI Codex 維護的 Agent Skills 集中發行目錄 (由各來源 repo 透過 CI 自動同步). 最大優勢是**開箱整合官方 CLI 與 MCP Server**, 把網頁爬取 (`/scrape`), 搜尋 (`/search`), 瀏覽器互動 (`/interact`) 到學術論文檢索 (`PubMed`/`arXiv`) 與現成商業資料管線 (`Alexandria`) 全部標準化成可按需安裝的 Skill; 最大限制是**重度依賴 `FIRECRAWL_API_KEY` 計費額度** (或自行架設 Firecrawl 實例). 適合`已採用或計畫導入 Firecrawl 作為 Agent 聯網資料管線的團隊` (`有條件採用`; 僅需免費輕量爬蟲者可先考慮免 key 工具).

## 它是什麼 (What is it)

作為 Firecrawl 生態系的技能分發中心 (Distribution Catalog), 將技能依用途切為四大類:

| 分類目錄 | 核心用途 | 上游來源 repo |
| --- | --- | --- |
| `skills/core/` | Agent 即時聯網原語 (`scrape`, `search`, `crawl`, `map`, `interact`, `agent`, `monitor`, `parse`, `download`) 及論文/開發者索引 | `firecrawl/cli` |
| `skills/build/` | 在產品程式碼整合 Firecrawl REST/SDK (`Node`, `Python`, `Rust`, `Java`, `Elixir`, `cURL`) | `firecrawl/firecrawl` |
| `skills/workflows/` | 端到端任務配方 (`firecrawl-lead-gen`, `deep-research`, `seo-audit`, `competitive-intel`) | `firecrawl/firecrawl-workflows` |
| `skills/alexandria/` | 串接 Alexandria 資料市集的現成工作流 (如名單探勘, 市場篩選, 盡職調查) | `alexandria.firecrawl.dev/tools` (自動生成) |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 技能覆蓋與分層架構 | 涵蓋「聯網執行」「SDK 開發」「商業工作流」三層, 可單獨挑選 | 總目錄體積隨 Alexandria 自動生成膨脹, 建議按需選裝 | 分層清楚, 避免一次塞爆 context |
| 整合方式與跨平台相容 | 附 `.claude-plugin/`, `.cursor-plugin/`, `.codex-plugin/` 與 `.mcp.json` | 需搭配 `firecrawl-cli` 與 `FIRECRAWL_API_KEY` 才能完整運作 | 官方多編輯器支援完整 |
| 成本與資料主權 | 支援指向自架 Firecrawl 部署, 企業可自控資料流 | 雲端模式與 Alexandria 皆採計次/額度付費 (`推論` 需控管用量) | 商業研究省時, 個人需留意額度 |
| 維護模式與貢獻邊界 | CI 從上游單向同步, 官方文件標註 `Source of Truth` | 不接受直接對此 repo `skills/` 提 PR, 須回對應上游 repo | 發行穩定度高 |

### 技能覆蓋與分層架構

- 證據: GitHub README `Catalog layout` 與 `Skills` 清單 (2026-12-12) 列出 `core`, `build`, `workflows`, `alexandria` 四層與對應 6 種語言的 `agent-source-of-truth` 文件連結.
- 優勢: 區分「用 Firecrawl 查資料 (`core`)」與「幫專案寫 Firecrawl API (`build`)」, 減少 Agent 混淆角色與誤用指令的機率.
- 劣勢: `未 clone 原始碼逐行檢視` 個別 `SKILL.md` 長度與觸發詞衝突風險.
- 結論: `結構化程度極佳的官方 skill catalog`.

### 整合方式與跨平台相容

- 證據: Repo 根目錄含 `.claude-plugin/`, `.cursor-plugin/`, `.codex-plugin/`, `.mcp.json` 與 `mcp.json` (2026-12-12), 支援 `npx skills add firecrawl/skills --skill <name>` 或 `npx -y firecrawl-cli@latest init`.
- 優勢: 支援互動式精選安裝, 不必一次裝入幾十個不相關的 Alexandria 工作流.
- 劣勢: 若未先設定 `FIRECRAWL_API_KEY`, 雲端功能無法直接執行 (`firecrawl-build-onboarding` 會引導瀏覽器授權).
- 結論: 搭配 `firecrawl-cli` 體驗最順暢.

## 細節 (Details)

- **安裝指令**:
  ```sh
  # 互動式挑選或指定單一 skill
  npx skills add firecrawl/skills
  npx skills add firecrawl/skills --skill firecrawl-build

  # 一次安裝 CLI 與核心 skills
  npx -y firecrawl-cli@latest init
  ```
- **必要環境變數**: `FIRECRAWL_API_KEY` (雲端帳號或自架部署).
- **本機現況**: 尚未安裝於本機 (`未 clone 原始碼逐行檢視`).

## 相關參考 (References)

- [last30days-skill](last30days-skill.md) — 跨 15+ 社群網站 (Reddit/X/YT/TikTok/HN) 依真實互動排序的深度研究 skill
- [GitHub Repository: firecrawl/skills](https://github.com/firecrawl/skills)
- [GitHub Repository: firecrawl/cli](https://github.com/firecrawl/cli)
