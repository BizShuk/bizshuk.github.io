# mattpocock/skills

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/mattpocock/skills |
| Type | `skill` (26 個核心 skills, 支援 Claude Code / Codex / Copilot / Gemini CLI / `skills.sh`) |
| Author / License | Matt Pocock (`@mattpocock`, TypeScript / AI Hero) / `MIT` (`LICENSE`) |
| Stats | 345.3k stars, 29.3k forks, 196 open issues, 35 open PRs, 10 releases (`v1.3.2`), last commit `1fffdf0` (2026-12-12 via GitHub web) |
| Noted | 2026-12-12 |
| Brief | 模組化軟體工程 Agent Skills 集: 主打小而可組合的實務工程紀律 (`grill-me`, `tdd`, `domain-modeling`, `codebase-design`) |

## 摘要 (Summary)

`mattpocock/skills` 將資深工程師的日常實務拆成 `Engineering` (19 個) 與 `Productivity` (7 個) 共 `26` 個可獨立取用的 skills, 明確反對「接管整個流程」的重型框架 (GSD, BMAD, Spec-Kit). 最大優勢是嚴格區分 `user-invoked` (只由人主動呼叫的編排器, 如 `/grill-me`, `/to-spec`, `/implement`) 與 `model-invoked` (Agent 可自動取用的工程紀律, 如 `tdd`, `diagnosing-bugs`, `domain-modeling`), 且透過 `GLOSSARY.md` 建立專案共同語言來大幅降低 Agent 冗長輸出與誤解; 最大限制是對新專案幫助較小 (預設已有測試, 型別與 issue tracker), 且部分高階功能依賴執行 `/setup-matt-pocock-skills` 綁定 tracker 與目錄習慣. 建議`選擇性採用`: 直接挑 `grill-me` / `grill-with-docs`, `domain-modeling`, `improve-codebase-architecture` 與 `code-review` 融入現有工作流.

## 它是什麼 (What is it)

針對 AI coding agent 最常見的四種失敗模式 (需求沒對齊, 術語冗長不一致, 缺乏測試回饋迴路, 架構快速腐化成泥球), 提供小型, 可改造且不綁定單一模型的 skills:

| 軸向 | 分類 | 代表 Skills | 設計規則 |
| --- | --- | --- | --- |
| 呼叫權限 (`User-invoked`) | Engineering (10) | `ask-matt`, `grill-with-docs`, `triage`, `improve-codebase-architecture`, `setup-matt-pocock-skills`, `to-spec`, `to-tickets`, `implement`, `implement-spec`, `wayfinder`, `retro` | 只能由使用者 `/cmd` 顯式觸發; 可呼叫 model-invoked skills, **不可**呼叫另一個 user-invoked skill |
| 呼叫權限 (`Model-invoked`) | Engineering (9) | `prototype`, `diagnosing-bugs`, `research`, `tdd`, `domain-modeling`, `codebase-design`, `code-review`, `pr`, `wizard` | 承載可重用的工程紀律, 使用者或 Agent 判斷符合情境時皆可觸發 |
| 通用生產力 (`Productivity`) | User (5) + Model (2) | `grill-me`, `handoff`, `teach`, `to-questionnaire`, `wait-what` + `grilling`, `writing-for-agents` | 非純寫碼情境的訪談釐清, session 交接與教學工具 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 觸發與控制權 | `user-invoked` vs `model-invoked` 切分乾淨, 人握控制權 | 同時裝 plugin 與 `skills.sh` 會導致所有 skill 重複出現兩份 | 控制邊界比 `superpowers` 更清晰 |
| Context 與工程深度 | 用 `GLOSSARY.md` + ADR 縮減 token 並維持深模組設計 | 前期需花時間做 `grill-with-docs` 與 `/setup-matt-pocock-skills` | 中大型既存 codebase 報酬率高 |
| 跨 Agent 可攜性 | 支援 Claude Code, Codex, Copilot, Gemini CLI 與 `npx skills` | 部分流程假設外部 issue tracker 與子代理並行能力 | 跨 CLI 支援度佳, 可挑選單獨安裝 |
| 維護活躍度與穩定性 | 345k stars, 3 天前仍有 commit (`1fffdf0`), 有 YAML CI 檢查 | `in-progress` 目錄與 harness 內建 skill 可能撞名 (需設定排除) | 社群極活躍, 適合挑成熟 skill 使用 |

### 觸發與控制權

- 證據: GitHub `README.md` (`User-invoked` vs `Model-invoked` 規則與安裝章節, 2026-12-12); `.out-of-scope/` commit `docs: recommend disableBundledSkills for harness name collisions (#1567)`.
- 優勢: 不像 [superpowers](superpowers.md) 靠 `SessionStart` hook 強制注入「1% 可能就必須用」, 本專案把主動權交給使用者, 且明定 user-invoked 不可互 call, 降低失控遞迴與過度盤問的機率.
- 劣勢: 因為設計簡潔且容易與各家 CLI 內建 skill 撞名 (例如 `grill-me`, `tdd`), 在部分 harness 中需手動設定 `disableBundledSkills`, 且不可同時用 plugin 與 `skills.sh` 安裝以免重複.
- 結論: `目前市面上結構最克制、最尊重人類控制權的工程 skill 設計之一`.

### Context 與工程深度

- 證據: `README.md` (`#2: The Agent Is Way Too Verbose`, `#4: We Built A Ball Of Mud` 與 `GLOSSARY.md`); 社群實戰案例 (`awesome-hermes-usecases/usecases/matt-pocock-skills-subagents.md`).
- 優勢: 把 DDD 的 Ubiquitous Language (`GLOSSARY.md`) 與 John Ousterhout 的 Deep Modules (`codebase-design`, `improve-codebase-architecture`) 直接寫成 Agent 可執行的步驟, 而不只是空泛的「寫好程式碼」.
- 劣勢: 高度依賴現有專案的型別檢查, 測試環境與既定脈絡; 對從零開始的極小原型或一次性腳本, 跑完整套 `grill-with-docs` -> `to-spec` -> `to-tickets` 顯得過重.
- 結論: 特別適合長期維護的 TypeScript / Go 等強型別專案.

### 跨 Agent 可攜性

- 證據: `README.md` 列出 Claude Code (`claude plugin install`), Codex (`codex plugin`), GitHub Copilot, Gemini CLI (`gemini skills install --path skills/engineering`), 與 `npx skills@latest add mattpocock/skills`; `AGENTS.md` 含 `agents/openai.yaml` metadata.
- 優勢: 同時提供自動更新的 plugin 管道與可自行編輯的 `skills.sh` 檔案複製模式, 且在 GitHub Agentic Workflows (`gh-aw`) 文件中也已被直接作為 `skills:` 引用範例.
- 劣勢: `implement-spec` 依賴 harness 本身的 subagent 並行能力 (`SCOPE.md` 明言遞迴交由 harness 處理), 在不支援 subagent 的精簡環境中需退回單兵執行; 本次未逐檔檢視所有 `SKILL.md` 內部 script 細節 (`未知`: 各單一 skill 內部相依 script 數量).
- 結論: 可攜性極高, 且支援只裝 `skills/engineering` 或單一 skill.

### 維護活躍度與穩定性

- 證據: GitHub 首頁顯示 `345.3k` stars, `29.3k` forks, `605` commits, 最新 commit `1fffdf0` (`grilling: done means every fact looked up (#1574)`, 3 天前), CI 檢查所有 `SKILL.md` frontmatter YAML 解析 (2026-12-12).
- 優勢: 更新極為頻繁且工程品質嚴謹 (連 `grilling` 都有明確的「查完所有事實才算完成」測試與規範), 也有 `.github` CI 確保各家 installer 解析相容.
- 劣勢: 專案演進快 (例如 `CONTEXT.md` 剛改名為 `GLOSSARY.md`), 若用 `skills.sh` 複製本機修改, 需自行手動追蹤上游變更.
- 結論: 建議在 Claude Code/Codex 用 plugin 自動更新, 或只挑穩定核心 skill (`grill-me`, `tdd`, `code-review`) 納管.

## 細節 (Details)

- **安裝方式 (僅列出, 擇一以免重複載入)**:
  ```sh
  # Claude Code (自動更新)
  claude plugin install mattpocock-skills@claude-plugins-official

  # Gemini CLI (手動更新, 可只裝 engineering)
  gemini skills install https://github.com/mattpocock/skills.git --path skills/engineering

  # 通用可編輯複製 (Cursor / OpenCode / Windsurf 等)
  npx skills@latest add mattpocock/skills
  ```
- **初始化設定**: 安裝後在目標 repo 執行 `/setup-matt-pocock-skills` 一次, 綁定 issue tracker, triage labels 與文件存放位置.
- **本機現況**: 本機使用者自訂技能庫中已有簡化版 `user:grill-me`, 尚未完整安裝 `mattpocock-skills` plugin (本次透過公開 GitHub 頁面與搜尋結果完成評估, 未 clone 原始碼到本地).

## 相關參考 (References)

- [superpowers](superpowers.md) — 強制流程型代表; `mattpocock/skills` 更強調可組合與不搶控制權
- [ECC](ECC.md) — 超大型全包式 harness 軍火庫 (328 skills + hooks + Rust 控制面); `mattpocock/skills` 精簡聚焦許多
- [GitHub Repository: mattpocock/skills](https://github.com/mattpocock/skills)
- [AI Hero Skills 主頁](https://aihero.dev/skills)
