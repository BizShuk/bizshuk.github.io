# obsidian-skills

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/obsidianmd/obsidian-skills |
| Type | `skill` |
| Author / License | Obsidian 官方 (`obsidianmd`, `@kepano` 維護) / `MIT` |
| Stats | 58,300 stars (`58.3k`), 4,100 forks (`4.1k`), 252 watching, 4 open issues, 7 open PRs, 111 commits, `v1.2.3` (2026-12-12 via GitHub web) |
| Noted | 2026-12-12 |
| Brief | Obsidian 官方維護的 Agent Skills, 教導 AI Agent 精準讀寫 Obsidian Flavored Markdown, Bases (`.base`), JSON Canvas (`.canvas`), CLI 與網頁擷取 (`defuddle`) |

## 摘要 (Summary)

`obsidianmd/obsidian-skills` 是 Obsidian 官方 (`obsidianmd`) 釋出的標準 Agent Skills 套件庫 (`58.3k` stars, MIT), 專注於讓 AI Coding Agents 遵循 Obsidian 與開放格式規範 (Markdown wikilinks/callouts/properties, `.base` 資料庫檢視, `.canvas` 畫布), 並內含官方 CLI, Headless 同步與 `defuddle` 網頁轉乾淨 Markdown 與 `knap` 模板渲染. 最大優勢是**官方原汁原味維護**且跨平台支援極廣 (Claude, ChatGPT/Codex, Cursor, Antigravity, Gemini CLI, Hermes, Copilot); 最大限制是無本機 Obsidian vault 或需配合 `obsidian-cli` 的情境在純雲端 sandbox (如 Muse) 無法運作. 適合`所有使用 Obsidian 管理筆記或知識庫的開發者` (`強烈建議採用`).

## 它是什麼 (What is it)

提供 7 個互補的 Skill, 涵蓋靜態開放檔案格式與動態 Vault 操作:

| Skill 名稱 | 核心用途 |
| --- | --- |
| `obsidian-markdown` | 讀寫 Obsidian 擴充語法 (`.md` wikilinks, embeds, callouts, frontmatter properties) |
| `obsidian-bases` | 建立與編輯 Obsidian Bases (`.base` 檢視, 篩選器, 公式與摘要) |
| `json-canvas` | 建立與編輯 JSON Canvas (`.canvas` 節點, 連線, 群組) |
| `obsidian-cli` | 透過 Obsidian CLI 與本機 Vault 互動, 支援外掛與主題開發 |
| `obsidian-headless` | 使用 Obsidian Headless 於命令列同步與發布 Vault (免開桌面 App) |
| `defuddle` | 用 Defuddle 將網頁轉為乾淨 Markdown, 去除雜訊以節省 Token |
| `knap` | 透過 Knap 從 JSON 或 CSV 資料批次渲染 Markdown 模板 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 格式準確度與官方背書 | `@kepano` 主導維護, 嚴格對應 Obsidian 最新語法 (含 `.base` 與 `.canvas`) | `未 clone 原始碼逐行檢視` 個別 `SKILL.md` 細節與長度 | 格式規範權威度無可取代 |
| 跨 Agent 可攜性 | 同時發行 Claude, Codex/ChatGPT, Cursor, Gemini CLI, Antigravity, Hermes 插件 | 雲端執行環境 (如 Meta Muse) 無法執行需本機環境的 `obsidian-cli` | 跨平台支援最完整之一 |
| 額外實用工具 (`defuddle` / `knap`) | `defuddle` 可有效省下網頁讀取 Token; `knap` 適合資料轉筆記自動化 | 部分技能需搭配對應 CLI 工具 (`obsidian-cli`, `defuddle`, `knap`) 才能發揮完整功能 | 連帶提升整體 Markdown 工作流 |
| 維護與發行品質 | `v1.2.3` (2 週前更新), 111 commits, 僅 4 open issues | 需透過各平台外掛指令或重跑 `npx skills` 更新 | 輕量, 乾淨且高維護品質 |

### 格式準確度與官方背書

- 證據: GitHub README 與 `obsidianmd` 組織官方帳號 (2026-12-12); 涵蓋 `.md`, `.base`, `.canvas` 三種核心檔案格式.
- 優勢: 一般 LLM 常把 Obsidian wikilink / callout / properties 寫錯或破壞既有結構, 載入官方 `SKILL.md` 能直接修正語法慣例.
- 劣勢: `未 clone 原始碼逐行檢視` `plugins/obsidian/skills/` 內容; 若使用者僅用純 CommonMark 而非 Obsidian, 部分專屬語法反而多餘 (`推論`).
- 結論: Obsidian 重度使用者的必裝標準件.

### 跨 Agent 可攜性

- 證據: Repo 含 `.claude-plugin/`, `.agents/plugins/`, `.cursor-plugin/`, `.github/workflows/` (Gemini CLI release archive), 並支援 `agy plugin install`, `hermes plugins install obsidian`, `kiro-cli` 與 `npx skills` (2026-12-12).
- 優勢: 幾乎所有主流 AI Agent 都有一鍵官方安裝方式.
- 劣勢: README 提醒 `obsidian-cli` 不適用於純雲端環境, 若使用 `obsidian-headless` 需留意雲端帳號同步憑證安全.
- 結論: 本機 Agent 整合體驗極佳.

## 細節 (Details)

- **Claude Code 安裝**:
  ```sh
  claude plugin marketplace add obsidianmd/obsidian-skills
  claude plugin install obsidian@obsidian-skills
  ```
- **泛用安裝 (`npx skills`)**:
  ```sh
  npx skills add https://github.com/obsidianmd/obsidian-skills
  ```
- **本機現況**: 尚未安裝於本機 (`未 clone 原始碼逐行檢視`).

## 相關參考 (References)

- [GitHub Repository: obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills)
- [JSON Canvas 開放規格](https://jsoncanvas.org/)
