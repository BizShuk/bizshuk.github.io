# Elephant-Goldfish Model (EGM)

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/google/elephant-goldfish-model |
| Type | `skill` (8 個核心 skills 組成的多 harness plugin, 附獨立 reviewer subagent prompts 與腳本) |
| Author / License | Google Open Source (Dave Rensin, Brian Suchy, Jim Quinn, Elise Ewing, Oliver Newth 等; 註明非官方支援產品) / `Apache-2.0` (`LICENSE`) |
| Stats | 26.9k stars, 2.0k forks, 79 open issues, 40 open PRs, 3 releases (`EGM v0.2.0`), last commit `4b0b3ba` / 4 hours ago (2026-12-12 via GitHub web) |
| Noted | 2026-12-12 |
| Brief | 以「大象起草 + 金魚盲審」為核心的跨 Agent 設計與文件審查 plugin (非 AI 模型) |

## 摘要 (Summary)

`google/elephant-goldfish-model` (EGM) 不是 AI 模型, 而是一套專攻**寫程式前的規格設計, 多階段盲審與文件漂移檢查**的開源 plugin. 最大優勢是用「**大象 (保留完整脈絡起草) + 金魚 (零對話記憶的全新 subagent 審查)**」打破長對話盲點, 且不支援隔離 subagent 時會主動拒絕執行, 避免假審查; 最大限制是審查成本高 (實戰單一功能曾派出 16 個 reviewer subagent) 且只管到設計核准與 drift check, 不像 [superpowers](superpowers.md) 接管 TDD 實作. 建議`採用`作為高風險功能或架構設計前的審查工具 (`/egm:egm-review`, `/egm:egm-drift-report`), 簡單修改改用其 `/egm-lite` 或一般開發流程.

## 它是什麼 (What is it)

解決的問題: 人類與 AI agent 聊了數十輪後, 雙方會共享相同的「未明講假設」與盲點, 導致設計文件看似完整、實作時卻漏掉邊界條件或建置檢查. EGM 將工作拆成三個角色與 8 個獨立 skills:

| 角色 / Skill | 脈絡邊界 | 職責 |
| --- | --- | --- |
| **Elephant** (`Brainstorm`, `Draft`, `Resolve`) | 保留完整專案脈絡與歷史決策 | 釐清需求產生 `concepts_brief.md`, 分段起草 `design_draft.md`, 逐條回應審查意見 |
| **Goldfish** (`Review`, `Review loop`) | **零對話記憶**, 只讀文件與其引用的原始碼 | 透過 5 階段審查 (含 `zoom_out_report.md` 等報告) 抓出未定義名詞, 假設落差與實作風險 |
| **You** (人類決策者) | 掌握商業目標與取捨 | 決定要修還是接受 trade-off, 並簽核進入實作 |
| **輔助工具** (`Bootstrap`, `Lite`, `Drift report`) | 掃描現有程式碼庫 | `Bootstrap` 補齊 repo 文件地圖; `Lite` 快速通道處理小改動; `Drift report` 比對 `docs/designs/` 與最新程式碼產出 `YYYY-MM-DD_DRIFT_REPORT.md` |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 審查品質與真實性 | 嚴格隔離 subagent context, 無隔離能力即停機不假審 | 審查報告產出大量意見, 需人工篩選取捨 | 抓設計盲點能力極強 |
| Token 與時間成本 | 各 skill 可單獨呼叫, 另有 `Lite` 快速通道 | 完整 5 階段設計審查可達 10–16 個 subagent | 只值得用於關鍵設計 |
| 跨 Agent 可攜性 | 原生支援 Claude Code, Codex, Antigravity, Cursor, Copilot, OpenCode, Windsurf | 強依賴 host harness 能建立全新隔離的 subagent | 多數主流 CLI 可跑 |
| 維護活躍度與生態 | Google 團隊 2026-10 公開後密集迭代至 v0.2.0, 4 小時前仍有 commit | 屬「非官方支援 Google 產品」, 實作與測試仍需搭配其他流程 | 生態成型快, 可長期追蹤 |

### 審查品質與真實性

- 證據: `README.md` (`What a review caught` 與 `How it works`, 2026-12-12); `gsaini/egm-getting-started` 實測紀錄 (`commit f0ba151`, 2026-10-29); MindStudio 解析 (2026-10-30).
- 優勢: 官方範例中 Goldfish 抓出 `npm run build` 未打包 Cloudflare Worker 的盲點; 獨立實測 (`gsaini/egm-getting-started`) 中 Design Critic 抓出 `127.0.0.1` webhook 遭 DNS rebinding 風險, Codebase Details 更實際跑 `ruff` 抓出 `B008` lint 違規. 更關鍵的是 `README.md` 明定若無法開出全新 subagent context 就中止審查, 拒絕同 session 自我審查.
- 劣勢: 官方文件也坦承 EGM 審查無法取代 PR code review 與自動化測試 (例如事後 PR review 仍抓到樣式表被誤改與圖表失去 action); 且一次產生過多 findings 時需要人類判斷忽略哪些次要建議.
- 結論: 把「新鮮視角 (Fresh eyes)」工程化得最徹底的工具之一.

### Token 與時間成本

- 證據: `gsaini/egm-getting-started` 紀錄單一 webhook 功能跑完整套 `Brainstorm -> Draft -> 5-stage Review` 共派出 **16 個 reviewer subagents**; `README.md` 與 `.windsurf/` 目錄在近 3 週新增 `Lite` (`EGM Lite rapid engineering protocol`, Stage 2) 以處理小型迭代.
- 優勢: 不強制綁定整套流程, 可只針對現有設計檔單獨跑 `/egm:egm-review docs/designs/xxx.md` 或只跑 `/egm:egm-drift-report`; 小改動已有 `Lite` 緩衝.
- 劣勢: 完整 5 階段 + 6 視角 brainstorm 的 subagent 扇出量很大, 對簡單 bug fix 或例行 CRUD 明顯過重, Token 消耗倍增 (`推論`, 依 subagent 數量推估, 本次未實測計費).
- 結論: 按風險分級使用——核心系統/金流/API 規格才跑完整 Review, 一般功能用 `Lite` 或單跑 `Drift report`.

### 跨 Agent 可攜性

- 證據: GitHub 目錄同時包含 `.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`, `.gemini/`, `.windsurf/`, `.antigravity-plugin/`, `adapters/opencode/`, `com.github.copilot/agents/` 與 `openai/` (ChatGPT desktop/work) (2026-12-12 via GitHub web).
- 優勢: 雖然來自 Google, 卻刻意做成 model-agnostic 與 cross-harness, 甚至支援在 Claude Code / Cline 混搭不同模型擔任 Goldfish 審查角色.
- 劣勢: 指令前綴依環境略有差異 (如 Antigravity `agy` 舊版與 Claude Code 需加 `/egm:` 前綴, Codex 則從 skill picker 選取), 且環境若不具備 spawn 隔離 subagent 能力則無法跑 Goldfish 審查 (`未知`: 單機無 subagent 工具的 CLI 如純終端模式退化細節未實測).
- 結論: 跨工具適配完整度極高, 在 Claude Code / Antigravity / Codex 之間切換無痛.

### 維護活躍度與生態

- 證據: GitHub 首頁顯示 `26.9k` stars, `2.0k` forks, `56` contributors, `EGM v0.2.0` (上週發布), `289` commits, 最近一天仍在更新 `scripts/`, `skills/` 與 `site/` (2026-12-12); Google 另於 2026-12 推出進階版 `google/sdd-egm` 延伸到 0-to-1 AI 專案開發全週期.
- 優勢: 背後有 Google Open Source Blog 與 Dave Rensin 原論文撐腰, 且社群已產出完整端到端實測 repo (`egm-getting-started`) 與第三方移植 (`bb-elephant-goldfish`, `qwenpaw-elephant-goldfish-model`).
- 劣勢: 迭代速度非常快 (最近剛重整 ChatGPT web 與 `Lite` 協議), 且 `README.md` 明確標註非官方支援產品; 若從 0 到 1 建 AI Agent 專案需考量是否改用 `sdd-egm`.
- 結論: 活躍度高且定位清楚——`elephant-goldfish-model` 負責輕量跨工具設計與文件漂移, `sdd-egm` 負責全週期 AI 專案建置.

## 細節 (Details)

- **安裝方式 (僅列出, 尚未安裝於本機)**:
  ```sh
  # Claude Code
  claude plugin marketplace add google/elephant-goldfish-model
  claude plugin install egm@egm

  # Antigravity CLI
  agy plugin install https://github.com/google/elephant-goldfish-model

  # Codex CLI
  codex plugin marketplace add google/elephant-goldfish-model
  codex plugin add egm@egm
  ```
- **高 CP 值獨立指令 (無須跑整套流程)**:
  - 審查既有設計文件或 PR 計畫: `/egm:egm-review docs/designs/webhooks.md`
  - 檢查文件是否與最新程式碼脫節: `/egm:egm-drift-report docs/designs/`
- **本機現況**: 尚未安裝於本機 (本次透過公開 GitHub 頁面, Google Open Source Blog 與第三方實測紀錄完成評估, 未 clone 原始碼).

## 相關參考 (References)

- [superpowers](superpowers.md) — 接管需求到 TDD 實作與 PR 的全流程框架; EGM 專注在實作前的「設計盲審」與「文件漂移檢查」, 兩者定位互補
- [mattpocock-skills](mattpocock-skills.md) — `/grill-me` 靠追問人類消歧, EGM 靠無記憶 Goldfish subagent 審查文件盲點
- [ECC](ECC.md) — 偏重 hooks 防護與 328 個泛用 skills 軍火庫
- [GitHub Repository: google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model)
- [Google Open Source Blog: Introducing the Elephant-Goldfish Model plugin](https://opensource.googleblog.com/2026/10/introducing-elephant-goldfish-model-plugin.html)
- [Google Research: Elephants, Goldfish and the New Golden Age of Software Engineering](https://research.google/pubs/elephants-goldfish-and-the-new-golden-age-of-software-engineering/)
- [實戰範例 Repo: gsaini/egm-getting-started](https://github.com/gsaini/egm-getting-started)
