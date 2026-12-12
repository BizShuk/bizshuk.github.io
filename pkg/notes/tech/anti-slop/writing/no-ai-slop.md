# No AI Slop (`petergyang/no-ai-slop`)

| 欄位             | 值                                                                                                                                               |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| Source           | <https://github.com/petergyang/no-ai-slop> · [作者介紹文](https://creatoreconomy.so/p/use-my-no-ai-slop-skill-to-remove-20-ai-slop-patterns)     |
| Type             | `skill` (skill 名稱 `no-ai-slop`, 附 Codex / ChatGPT plugin manifest `.codex-plugin/plugin.json`)                                                |
| Author / License | Peter Yang / MIT                                                                                                                                 |
| Stats            | 13,974 stars, 988 forks, 29 open issues + PR, 23 commits, last push 2026-09-02, latest release `v1.0.6` (2026-08-01) (2026-12-03 via GitHub API) |
| Noted            | 2026-12-03                                                                                                                                       |
| Brief            | 以"最小有效修改"移除 20+ 種 AI slop pattern, 同時保留作者原本的語氣; 另有只標出 pattern 不改寫的 detect 模式                                     |

## 摘要 (Summary)

- `no-ai-slop` 是最精簡的"編輯者"型 skill: 97 行 `SKILL.md` + 43 行 `eval.md` 自查清單, 沒有任何 runtime script.
- 最大優勢是`保留語氣與事實`: 預設做 minimum effective edit, 不得新增 claim, example, stat, opinion (`SKILL.md:30`); detect 模式只引用原句與 pattern 名稱, 明令不打分數也不猜是否為 AI 所寫 (`SKILL.md:14`).
- 最大限制是`無機械驗證`: `eval.md` 是模型自評的 pass/fail 問句, 沒有 linter; 只涵蓋英文.
- 比 [humanizer](humanizer.md) 輕且事實邊界嚴, 比 [stop-slop](stop-slop.md) 寬容 (保留真實語氣的 "I think", 粗話, 離題).
- 建議 `採用` (若要裝一個英文 prose 編輯 skill): 規則短, context 成本低, 與本 workspace `禁止捏造` 規則一致; 需要 CI gate 時再搭 [soundshuman](soundshuman.md) 的 `sloplint`.

## 它是什麼 (What is it)

| 模式               | 觸發                                           | 輸出                                       |
| ------------------ | ---------------------------------------------- | ------------------------------------------ |
| Edit (預設)        | `/no-ai-slop (your writing)`                   | 編修後全文 + `What changed`                |
| Detect             | `/no-ai-slop is this slop? ...`                | 每個 pattern 的引文 + 幾個字的修法, 不改寫 |
| 產生 slop (諷刺用) | `Draft an AI slop post about (topic)` (README) | 刻意寫出 slop 範例                         |

流程 (`SKILL.md` Workflow): 讀全文 -> 找出核心論點與要保留的語氣特徵 -> 最小修改 -> 用 `eval.md` 逐項自查, 有 fail 就修到全過.

規則分三層: `Editing principles` (17 條, 包含 portability test: 一句話若能原封不動搬到別的公司或產品, 就是 filler), `Words to cut` (禁用詞, 常空洞副詞, 常空洞片語), `Patterns to cut` (binary contrast, colon reveal, fake-profound kicker 等 18 種).

## 視角評估 (Perspectives)

| 視角               | 優勢 (Advantage)                               | 劣勢 (Disadvantage)                    | 結論               |
| ------------------ | ---------------------------------------------- | -------------------------------------- | ------------------ |
| 改寫品質與事實保真 | 最小修改 + 禁止新增事實 + 保留語氣             | 修改幅度依模型判斷                     | 同類中最保守       |
| 可驗證性           | `eval.md` 把每條規則對成 pass/fail 問句        | 純模型自評, 無 script                  | 可讀但不可機械驗證 |
| Token 成本         | 97 + 43 行, 無 references 需載入               | 無                                     | 同類最低之一       |
| 維護活躍度         | 23 commits, 6 個 release, 有 ChatGPT plugin 版 | 2026-09 後無 push, 29 open issues + PR | 穩定但放緩         |

### 改寫品質與事實保真

- 證據: `SKILL.md:12` "Make the minimum effective edit"; `SKILL.md:30` "Don't invent claims, examples, stats, or opinions. If something is unclear, ask."; `SKILL.md:36` portability test; `SKILL.md:88` em dash 規則為"短文不用, 長文 1-2 個可以".
- 優勢: 明文保留作者的粗話, 自我打斷, 真實的不確定 ("I think", "to be honest"), 避免"改成千篇一律的乾淨文字".
- 劣勢: "最小修改"的尺度由模型決定, 沒有 diff 量化.
- 結論: 適合改自己寫的草稿; 不適合想大幅重寫成另一種語氣的情境 (那是 [humanizer-skill](humanizer-skill.md) 的 voice profile).

### 可驗證性

- 證據: `skills/no-ai-slop/eval.md` 4 節共 26 個 pass/fail 問題; `scripts/build_plugin.py` 只 import `argparse`, `json`, `shutil`, `zipfile`, 用來打包 plugin 而非檢查文字.
- 優勢: 自查問題與規則一一對應, 人也能拿來手動 review.
- 劣勢: 沒有 linter 或分數; 查過 repo 全部 14 個檔案, 沒有任何文字檢查程式.
- 結論: 驗證靠模型自律.

### Token 成本

- 證據: `SKILL.md` 97 行, `eval.md` 43 行; 對照 [humanizer](humanizer.md) 504 行, [humanizer-skill](humanizer-skill.md) 443 行 + 302 行 references.
- 優勢: 一次載入即可, 無 on-demand reference.
- 劣勢: 查過 `SKILL.md` 與 `eval.md`, 未發現劣勢.
- 結論: 適合常駐.

### 維護活躍度

- 證據: 23 commits, release `v1.0.6` (2026-08-01), last push 2026-09-02, 29 open issues + PR (2026-12-03 via GitHub API); `plugin-submission.md` 與 `PRIVACY.md`, `TERMS.md` 為 ChatGPT plugin 上架所需.
- 優勢: 作者有上架 ChatGPT plugin, 規則經多次 release 迭代.
- 劣勢: 近 3 個月無 push, issue 累積.
- 結論: 視為穩定版.

## 細節 (Details)

```bash
npx skills add petergyang/no-ai-slop --skill no-ai-slop --global --yes
```

- 沒有 `.claude-plugin/`; Claude Code 透過 `npx skills` 或手動複製 `skills/no-ai-slop/` 安裝.
- 語言: 只有英文規則.
- 本機現況: 未安裝 (2026-12-03 `ls` 確認).

## 相關參考 (References)

- [humanizer](humanizer.md) — 規則更多 (26 patterns), 但 v4 允許加入新細節
- [stop-slop](stop-slop.md) — 同樣短小, 但規則更絕對 (刪所有副詞, 禁 em dash)
- [anti-slop (elithrar)](anti-slop.md) — 同樣強調保留語氣, 篇幅更短 (14 行 + 104 行 reference)
- [slopkit](slopkit.md) — 另有 `slopgent` 處理 agent 自己的回覆
- [soundshuman](soundshuman.md), [humanizer-skill (Aboudjem)](humanizer-skill.md), [skill-deslop](skill-deslop.md), [anti-ai-slop-writing](anti-ai-slop-writing.md), [unslop (mshumer)](unslop.md), [Text Anti-Slop Writing Assistant](text-anti-slop-writing-assistant.md)
