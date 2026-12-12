# anthropics-skills

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/anthropics/skills |
| Type | `skill` |
| Author / License | Anthropic (`anthropics`) / `Apache-2.0` (含 Office document skills 近期已轉為 Apache-2.0) |
| Stats | ~206,000 stars (`206k`), ~24,200 forks (`24.2k`), 1,627 open issues (2026-12-12 via GitHub web) |
| Noted | 2026-12-12 |
| Brief | Anthropic 官方公開的 Agent Skills 參考實作倉庫, 涵蓋文件處理 (`PDF`/`DOCX`/`XLSX`/`PPTX`), 創意設計, 開發技術與 Agent Skills 開放規範 |

## 摘要 (Summary)

`anthropics/skills` 是 Anthropic 官方維護的 Agent Skills 示範與標準參考倉庫 (`206k` stars), 同時定義了跨平台 `Agent Skills` 開放規範 (`agentskills.io`). 最大優勢是**官方一級品質標竿**——包含 Claude.ai 付費版底層實際運作的文件處理技能 (Office / PDF) 與標準 `SKILL.md` 範本, 且近期 (#2146) 已將 Office skills 統一改為 `Apache-2.0` 開源授權; 最大限制是定位為「示範與教育用途」, 行為可能與 Claude 內建版本略有差異且高度為 Claude 生態調校. 適合`學習 SKILL.md 規範與為 Claude Code 補上文件處理能力` (`建議採用` 其規範與 `document-skills`).

## 它是什麼 (What is it)

作為 Agent Skills 生態系的源頭標準庫, 倉庫分為三大區塊:

| 目錄 | 內容說明 |
| --- | --- |
| `./skills/` | 19+ 個官方示範技能, 分為 Creative & Design, Development & Technical, Enterprise & Communication 與 Document Skills (`document-skills` / `example-skills`) |
| `./spec/` | `Agent Skills` 開放規格文件 (`SKILL.md` YAML frontmatter `name` / `description` 與資源目錄結構) |
| `./template/` | 最小可用 Skill 模板, 作為開發自訂技能的起點 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 規範權威度與授權進展 | 定義跨工具通用的 `SKILL.md` 標準; Office skills 已轉為 `Apache-2.0` | 部分舊文件或個別資料夾仍須確認對應 `LICENSE.txt` (`未逐資料夾檢視`) | 開發自訂 Skill 的最高權威參考 |
| 文件處理與生產可用性 | 內含實戰等級的 PDF 表單擷取與 Office 檔案產製技能 | 官方 Disclaimer 明言僅供示範, 關鍵任務前需自行環境實測 | `document-skills` 實用價值最高 |
| 跨 Agent 與維護狀態 | 規範獲 70+ Agent 採納 (`agentskills.io`); 最近一週仍有 `claude-api` 更新 | 累積 `1,627` open issues, 社群 PR 消化較慢 (`推論`) | 持續維護的官方旗艦倉庫 |

### 規範權威度與授權進展

- 證據: GitHub repo 結構與 commit `#2146` (`Move Office skills to the Apache 2.0 license`, 2026-12-12); `README.md` 連結至 `agentskills.io`.
- 優勢: 提供最簡潔的兩欄位 frontmatter (`name` + `description`) 與漸進式載入設計哲學, 成為業界事實標準.
- 劣勢: `未 clone 原始碼逐行檢視` 所有 19 個 skill 子目錄的 `LICENSE.txt` 與腳本細節.
- 結論: 撰寫任何跨平台 Skill 前必讀的官方範本.

### 文件處理與生產可用性

- 證據: GitHub README `Claude Code` 段落 (2026-12-12) 提供 `/plugin marketplace add anthropics/skills`, 並可分別安裝 `document-skills` 或 `example-skills`.
- 優勢: 不必自己重寫 PDF/Office 操作提示詞與腳本結構, 直接掛載即可讓 Claude Code 處理表單與簡報.
- 劣勢: 對非 Claude 模型或無沙盒檔案工具的環境, 直接效益有限 (`推論`).
- 結論: Claude Code 使用者建議至少安裝 `document-skills`.

## 細節 (Details)

- **Claude Code Plugin 安裝**:
  ```sh
  /plugin marketplace add anthropics/skills
  # 接著於 Browse and install plugins 選擇 anthropic-agent-skills -> document-skills / example-skills
  ```
- **本機現況**: 尚未直接安裝此倉庫 (部分系統內建或參考自相同規範).

## 相關參考 (References)

- [superpowers](superpowers.md) — 強制 TDD 與子代理開發紀律的工程工作流技能套件
- [agent-skills](agent-skills.md) — Addy Osmani 的生產級軟體工程品質門檻技能集
- [GitHub Repository: anthropics/skills](https://github.com/anthropics/skills)
