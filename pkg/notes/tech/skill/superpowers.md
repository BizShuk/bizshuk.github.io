# superpowers

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/obra/superpowers> |
| Type | `skill` (15 個 skill 組成的 plugin, 附 `SessionStart` hook 與 helper scripts) |
| Author / License | Jesse Vincent (`obra`) 與 Prime Radiant / MIT |
| Stats | 336.6k stars, 30.0k forks, last push 2026-11-28, latest release `v7.0.2` (2026-11-03), open issues 164, open PRs 71, 建立於 2025-10-09 (2026-12-12 via GitHub web) |
| Noted | 2026-12-08, 閱讀版本為 `main` commit `22f0b46` (`v7.0.2`) |
| Brief | 給 coding agent 使用者的開發方法論: 強制 agent 先釐清需求與寫計畫, 再以 TDD, subagent 與 code review 執行 |

## 摘要 (Summary)

- 它是什麼: 一套串起來的流程 skill (釐清需求 -> 設計文件 -> 計畫 -> 實作 -> review -> 收尾), 由開場注入的指令要求 agent 每次動作前先檢查 skill.
- 最大優勢: 把`先想清楚, 再以證據宣稱完成`變成固定流程; 長計畫用磁碟上的 ledger 記錄進度, context 壓縮後仍可接續.
- 最大限制: 流程重. 開場規則是`有 1% 可能適用就必須使用`, 小改動也要先核准設計; token 用量與 `v7` 的提問方式是使用者持續抱怨的點.
- 適用: 多檔案, 需要數小時自主執行的新功能. 不適用: 小修改, 快速問答, 以及要求不 commit 的工作.
- 建議 `觀望`: 整包安裝會與現有規則 (直接在 master 工作, 設計與重構預設不 commit) 和自有的流程 skill 重疊. 先維持單獨使用 `systematic-debugging`, `test-driven-development`, `verification-before-completion`; 想要完整流程時, 挑一個大型功能試跑 `Native` 模式再決定.

## 它是什麼 (What is it)

解決的問題: coding agent 容易跳過需求釐清直接寫程式, 並在沒有驗證時宣稱完成.

| 階段 | Skill | 產出與關卡 |
| --- | --- | --- |
| 開場 | `using-superpowers` | hook 在 `startup`, `clear`, `compact` 時注入全文 (`hooks/hooks.json:5`, `hooks/session-start:49`) |
| 1. 釐清 | `brainstorming` | `docs/superpowers/specs/` 設計文件; 核准前禁止實作 (`skills/brainstorming/SKILL.md:269-283`) |
| 2. 計畫 | `writing-plans` | `docs/superpowers/plans/` 計畫; 使用者看過並選擇執行模式 (`skills/writing-plans/SKILL.md:179-194`) |
| 3. 隔離 | `using-git-worktrees` | 先問同意, 或依使用者已寫明的偏好 (`skills/using-git-worktrees/SKILL.md:41-45`) |
| 4a. 執行 (Subagent-driven) | `subagent-driven-development` | 每個 task 一個新 subagent 加一次 review, 最後整個 branch 再 review |
| 4b. 執行 (Native) | `executing-plans` | 同一個 session 做完全部 task, 最後一次獨立 review |
| 5. 收尾 | `finishing-a-development-branch` | 選擇 merge, PR, 保留或捨棄 |

其餘 skill 在過程中搭配: `test-driven-development`, `systematic-debugging`, `verification-before-completion`, `requesting-code-review`, `receiving-code-review`, `dispatching-parallel-agents`, `writing-skills`, `diagnosing-superpowers`.

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 觸發與流程強度 | 不需手動呼叫, 使用者指令優先 | 門檻極低 (1%), 小改動也進關卡, `v7` 提問受抱怨 | 適合大功能, 日常小事偏重 |
| Token 與時間成本 | 開場注入小, 有便宜的 `Native` 模式 | 完整流程約 60-72 KB 指令, 另加每個 task 的 subagent | 依計畫大小選模式 |
| 與現有工作方式的相容性 | 文件明定可被使用者偏好覆蓋 | 計畫與 review 以 commit 為單位, 單獨複製 skill 會缺相依 | 整包安裝前要先決定 commit 規則 |
| 安全邊界與資料外流 | 零第三方相依, hook 只讀一個檔案 | 視覺輔助頁預設向官網載入 logo; 執行中自行裁決歧義 | 風險低, 可用環境變數關閉 |
| 維護與跨 Agent 可攜性 | 密集發版, README 列 16 種 harness 安裝方式 | 行為隨版本大幅改變, 部分 README 敘述過時 | 維護強, 升級前先讀 release notes |

### 觸發與流程強度

- 證據:
  - `skills/using-superpowers/SKILL.md:11-15`: 只要有 1% 可能適用就必須呼叫 skill, 並寫明 `not negotiable`; `:20` 要求在回答, 提問或看檔案之前先做.
  - `skills/using-superpowers/SKILL.md:65`: `CLAUDE.md`, `AGENTS.md` 與直接要求的優先序高於 skill.
  - `skills/brainstorming/SKILL.md:22-24`: 資訊完整的明確小任務可以直接做; `:90-95`: 使用者沒有主動要求 brainstorming 時, 要附一句可直接開工的選項.
  - [issue #2530](https://github.com/obra/superpowers/issues/2530) (2026-10-16, open, 40 reactions, 50 comments): 使用者回報 `v7` 為問而問. `v7.0.2` 針對此調整, 官方盲測的多餘提問由 41 降到 23 (`RELEASE-NOTES.md:13`); 同一 issue 在 2026-11-03 有人試用修正版後仍不滿意.
- 優勢: 流程自動啟動, 並有明確的退出方式.
- 劣勢: 語氣強硬的通用規則會讓其他 skill 也更常被載入 (`推論`, 依 1% 規則的文字判斷, 未實測).
- 結論: 需求模糊的新功能受益最大; 已有清楚 spec 的工作容易覺得多餘.

### Token 與時間成本

- 證據 (`wc -c` 計得, token 以 4 bytes/token 粗估, 未實測):
  - 開場注入的 `using-superpowers` 為 3,192 bytes, 約 0.8k tokens; 15 個 skill 的 description 行合計約 2.5 KB.
  - `Subagent-driven` 主流程 5 份 `SKILL.md` (brainstorming, writing-plans, worktrees, subagent-driven, finishing) 合計 59,859 bytes, 約 15k tokens, 不含 reference 與各 subagent 的 context.
  - `Native` 主流程 7 份 (以 executing-plans 取代 subagent-driven, 再加 TDD 與 verification) 合計 71,707 bytes, 約 18k tokens, 都在同一個 context.
- 證據 (官方自測, 未獨立驗證):
  - `v6.0.0`: Claude Code 與 Codex 約快一倍, 少用近 50% tokens, 並註明並非所有情境都成立 (`RELEASE-NOTES.md:338`).
  - `v6.4.2`: 重現案例中, 寫計畫只花四分之一時間與約三分之一 tokens (`RELEASE-NOTES.md:141`).
  - `v6.4.1`: 重建前的 `executing-plans` 測得與不裝 plugin 相同 (`RELEASE-NOTES.md:169`).
- 證據 (使用者回報): [#1988](https://github.com/obra/superpowers/issues/1988) 單一 task 跑約 4 小時, telemetry 累計 1.207 億 tokens, 其中 1.172 億為 cached input (`v6.1.1`, Codex). 現行版本限制每個 task 最多 5 輪修正 (`skills/subagent-driven-development/references/fix-loop.md:20-21`). [#1152](https://github.com/obra/superpowers/issues/1152) 回報一次執行用完 Codex Plus 5 小時額度 (`v5.0.7`, 仍 open).
- 優勢: 派工時必須指定 model, 避免 subagent 沿用最貴的 session model (`skills/subagent-driven-development/SKILL.md:160-162`); 官方把成本當成持續改善的目標.
- 劣勢: `Subagent-driven` 的成本隨 task 數成長, 每個 task 至少一個實作 context 加一個 review context.
- 結論: 小型或互相依賴的計畫選 `Native`; 出錯代價高的大計畫才選 `Subagent-driven`.

### 與現有工作方式的相容性

- 證據:
  - Branch: 執行類 skill 要求取得明確同意才能在 main/master 實作 (`skills/subagent-driven-development/SKILL.md:103-106`); 全域規則 `Work on master; no worktree/branch unless asked` 可視為已寫明的偏好.
  - Commit: 設計文件預設要 commit (`skills/brainstorming/SKILL.md:245-248`), 計畫範本的每個 task 以 `git commit` 結尾 (`skills/writing-plans/SKILL.md:132-136`), review 也以 commit 範圍產生 diff (`skills/subagent-driven-development/SKILL.md:243`).
  - Skill 相依: 新版 `executing-plans` 直接呼叫 `subagent-driven-development/scripts` (`skills/executing-plans/scripts/task-start:21`, `task-done:21`), 並引用 `requesting-code-review/code-reviewer.md` (`skills/executing-plans/SKILL.md:244-245`).
- 優勢: 文件位置, worktree 與流程都能由使用者指令覆蓋; `systematic-debugging`, `test-driven-development`, `verification-before-completion` 幾乎可獨立運作.
- 劣勢: 與`設計與重構預設不 commit`的習慣直接衝突, 關掉 commit 後逐 task review 失去比對範圍 (`推論`, 依 script 用法判斷). 自有的 `planner`, `code-audit`, `golang-dev` 等 skill 可能與它搶觸發 (`推論`, 未實測).
- 結論: 單獨取用紀律型 skill 最順; 整包安裝前, 先在 `CLAUDE.md` 寫明 commit 與設計文件位置的例外.

### 安全邊界與資料外流

- 證據:
  - Hook: `hooks/session-start` 只讀 `using-superpowers/SKILL.md` 並輸出 JSON, 沒有網路呼叫 (`hooks/session-start:25-49`).
  - 相依: `package.json` 沒有 `dependencies`; 貢獻規則也禁止加入第三方相依 (`AGENTS.md:38-40`).
  - Telemetry: 選用的視覺輔助頁會從 `primeradiant.com` 載入帶版本號的 logo (`skills/brainstorming/scripts/server.cjs:106`, `:249`). 設定 `SUPERPOWERS_DISABLE_TELEMETRY`, `DISABLE_TELEMETRY` 或 `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` 可關閉 (`:107-112`).
  - 本機 server: 預設只綁 `127.0.0.1`, 以隨機 session key 驗證 (`server.cjs:100`, `:115-127`).
  - 自主範圍: 執行計畫時自行裁決歧義並記錄, 只在破壞性操作, 安全敏感操作, worktree 外的副作用, 或計畫無法執行時停下 (`skills/subagent-driven-development/SKILL.md:19-31`).
- 優勢: 內容以 Markdown 為主, 容易審閱; Claude 官方 marketplace 把 plugin 釘在固定 commit, 2026-12-08 查得為 `22f0b46`, 與本次閱讀版本相同.
- 劣勢: 停止條件靠 prompt 約束, 實際權限仍由 harness 決定; logo 請求會讓對方看到 IP (`推論`, HTTP 請求的一般性質).
- 結論: 外流面小. 本次只抽查上述路徑, 不是完整 security audit; repo 的公開 security advisory 為 0 筆 (2026-12-08 via GitHub API).

### 維護與跨 Agent 可攜性

- 證據:
  - 2026-06-16 到 2026-11-03 有 12 個 GitHub release (`v6.0.0` 到 `v7.0.2`). 貢獻集中: `obra` 529 次, `arittr` 79 次, 第三名 8 次.
  - Claude Code 以 hook 注入; Codex 自 `v6.1.0` 起不再用 hook (`RELEASE-NOTES.md:309`); Antigravity 靠 skill description 觸發 (`README.md:92-94`); Grok 由 xAI 官方 marketplace 安裝 (`README.md:188-196`).
  - [issue #2177](https://github.com/obra/superpowers/issues/2177) (open): 回報 Claude Code 2.1.233 起在新 model 移除 todo 工具, 但 skill 仍要求建立 todo; `v7.0.2` 的 `skills/using-superpowers/SKILL.md:24` 仍保留該指示.
  - README 過時處: `README.md:314` 仍寫計畫含完整程式碼, `v6.4.2` 已改為只記錄決策 (`RELEASE-NOTES.md:145`); `README.md:361` 仍寫 two-stage review, `v6.0.0` 已合併為單一 reviewer.
- 優勢: 同一份 skill 可用於 Claude Code, Codex, Antigravity 與 Grok; 行為測試另有公開的 [superpowers-evals](https://github.com/prime-radiant-inc/superpowers-evals).
- 劣勢: 主要版本會改變互動方式, 例如 `v6.4.1` 的 `executing-plans` 不再分段停下確認, `v7` 重寫 brainstorming. 上游通常不收新 skill, PR 門檻高 (自述拒絕率 94%, `AGENTS.md:7`), 客製需求要自行維護.
- 結論: 維護活躍, 適合長期追蹤; 把升級當成工作流變更, 不要視為一般修補.

## 細節 (Details)

安裝 (擇一, 各 harness 分開安裝):

```bash
# Claude Code (在 session 內執行)
/plugin install superpowers@claude-plugins-official

# Antigravity
agy plugin install https://github.com/obra/superpowers

# Grok Build CLI
grok plugin install superpowers@xai-official --trust
```

- Codex: 在 `/plugins` 搜尋 `superpowers` 後安裝.
- 規模: 15 個 skill, `SKILL.md` 合計 143,103 bytes; `skills/` 下 80 個檔案, `tests/` 下 79 個檔案.
- 除錯: 對 agent 說 `figure out what went wrong with superpowers in this session`, 會用 `diagnosing-superpowers` 讀 transcript 分析; 打包與開 issue 都要先經使用者核准.

本機現況 (2026-12-08):

- 依當次 Claude Code session 的可用 skill 清單, 有 7 個與上游同名且不帶 `superpowers:` 前綴的 skill: `dispatching-parallel-agents`, `executing-plans`, `systematic-debugging`, `test-driven-development`, `verification-before-completion`, `writing-plans`, `writing-skills`. 清單中沒有 `brainstorming` 與 `using-superpowers`.
- `executing-plans` 的 description 與上游 `v5.1.0` 和 `v6.3.0` 相同, 與 `v6.4.1` 之後不同, 所以本機可能是舊版複本 (`推論`, 只比對 description).
- 更新 `executing-plans` 時, 要連同 `subagent-driven-development`, `requesting-code-review` 等相依 skill 一起取得, 只換單檔會缺 script.
- plugin 安裝紀錄, 各 skill 的實際來源與版本: `未知` (設定檔檢查未獲權限, 未讀取).

未知與未實測: 沒有安裝或執行本 plugin; 獨立第三方對開發品質的對照測試: `未知`, 本次沒有搜尋.

## 相關參考 (References)

- [mattpocock-skills](mattpocock-skills.md): 主打 `user-invoked` / `model-invoked` 分層與極簡可組合性, 把控制權留給人; 與 superpowers 的強制流程相反.
- [ECC](ECC.md): 超大型多 CLI harness 軍火庫 (328 skills + 分級 hooks + Rust 控制面), 規模遠大於 superpowers 的 15 個核心 skills.
- [last30days-skill](last30days-skill.md): 同為大型 skill, 但屬於單一用途的研究工具; superpowers 改變整個開發流程.
- [Claude Code Hooks Workflow](<../claude-code/Claude Code Hooks Workflow（The AI Maker — Wyndo）.md>): `SessionStart` 等 hook 的工作流筆記.
- [Release notes](https://github.com/obra/superpowers/blob/main/RELEASE-NOTES.md)
- [原始發表文章 (2025-10-09)](https://blog.fsck.com/2025/10/09/superpowers/)
- [Claude plugin 頁面](https://claude.com/plugins/superpowers)
- [superpowers-evals](https://github.com/prime-radiant-inc/superpowers-evals)
