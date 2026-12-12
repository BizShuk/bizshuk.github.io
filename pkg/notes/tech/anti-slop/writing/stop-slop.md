# Stop Slop (`hardikpandya/stop-slop`)

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/hardikpandya/stop-slop> |
| Type | `skill` (skill 名稱 `stop-slop`, `SKILL.md` + 3 份 references) |
| Author / License | Hardik Pandya / MIT |
| Stats | 19,393 stars, 1,434 forks, 59 open issues + PR, 12 commits, last push 2026-03-17, 無 release (2026-12-03 via GitHub API) |
| Noted | 2026-12-03 |
| Brief | 一份短而絕對的英文 prose 規則: 刪 filler 與所有副詞, 打破公式化結構, 主動語態, 禁 em dash, 交付前用 5 維度 x 10 分自評 |

## 摘要 (Summary)

- `stop-slop` 是結構類 slop 規則的源頭之一: 68 行 `SKILL.md` + `phrases.md` (128 行), `structures.md` (134 行), `examples.md` (59 行); [skill-deslop](skill-deslop.md) 與 [soundshuman](soundshuman.md) 都明列取材自它.
- 最大優勢是`精簡且具體`: 8 條 core rules + 12 條 quick checks, 命名了其他 skill 常漏的結構 tell (false agency, narrator-from-a-distance, Wh- 開頭, 段尾 punchline).
- 最大限制是`規則過於絕對`: "all adverbs" 一律刪 (`SKILL.md:15`), 每句都要人類主詞 (`SKILL.md:19`), 禁 em dash; 沒有像 [humanizer](humanizer.md) 的 `weak alone` 或 [anti-slop (elithrar)](anti-slop.md) 的"作者能辯護就保留"機制, 容易把有個性的文字改平. 也沒有事實保真條款.
- 2026-03-17 後無 push, 59 個 issue + PR 未處理.
- 建議 `不採用` 為主 skill: 其規則已被 [skill-deslop](skill-deslop.md), [soundshuman](soundshuman.md) 吸收並補上例外; 可當 checklist 參考.

## 它是什麼 (What is it)

| 檔案 | 內容 |
| --- | --- |
| `SKILL.md` | 8 core rules, quick checks, 5 維度評分 (Directness, Rhythm, Trust, Authenticity, Density; 低於 35/50 要重寫) |
| `references/phrases.md` | throat-clearing openers, emphasis crutches, business jargon, 副詞, meta-commentary, vague declaratives |
| `references/structures.md` | binary contrast, negative listing, dramatic fragmentation, rhetorical setup, false agency, passive voice, 節奏 |
| `references/examples.md` | before/after 範例 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 改寫品質與事實保真 | 結構 tell 命名清楚, 範例具體 | 規則絕對, 無例外, 無禁止捏造條款 | 易過度修改 |
| Token 成本 | `SKILL.md` 68 行, references 按需載入 | 無 | 低 |
| 安全邊界 | 純 Markdown, 無 script | 無 | 安全 |
| 維護活躍度 | 下游有 2 個衍生專案延續 | 8 個月無更新, 59 issues + PR | 停滯 |

### 改寫品質與事實保真

- 證據: `SKILL.md:15` "Remove throat-clearing openers, emphasis crutches, and all adverbs"; `SKILL.md:19` "Every sentence needs a human subject doing something. No passive constructions."; `SKILL.md:25` "No em dashes"; `SKILL.md:38` Wh- 開頭句要重組; 全檔搜尋 `invent` / `fabricat` 無結果.
- 優勢: quick checks 可以直接當人工 review 清單.
- 劣勢: 科學寫作 methods 段落的被動語態, 必要的副詞 ("only", "almost") 都會被誤傷; [skill-deslop](skill-deslop.md) README 特別為此加了科學寫作例外.
- 結論: 規則要人工裁量後使用.

### Token 成本

- 證據: `SKILL.md` 68 行; 3 份 references 共 321 行, `SKILL.md` 以連結指向, 按需載入.
- 優勢: 常駐成本低.
- 劣勢: 查過 `SKILL.md` 與 references, 未發現劣勢.
- 結論: 低.

### 安全邊界

- 證據: repo 只有 7 個檔案 (`SKILL.md`, README, CHANGELOG, LICENSE, 3 份 references), 無程式.
- 優勢: 無執行面.
- 劣勢: 查過全部 7 個檔案, 未發現劣勢.
- 結論: 安全.

### 維護活躍度

- 證據: 12 commits, last push 2026-03-17, 59 open issues + PR (2026-12-03 via GitHub API); `CHANGELOG.md` 最新條目 2026-01-12 (依 Claude Code best practices 拆出 references).
- 優勢: 19K stars, fork 數 1,434, 規則被廣泛引用.
- 劣勢: 作者未處理累積的 issue 與 PR.
- 結論: 停滯, 改看衍生專案.

## 細節 (Details)

- 安裝: 把整個資料夾放進 skills 目錄; Claude Projects 可上傳 `SKILL.md` 與 references; API 可把 `SKILL.md` 放進 system prompt (README `Quick start`).
- 語言: 只有英文規則.
- 本機現況: 未安裝 (2026-12-03 `ls` 確認).

## 相關參考 (References)

- [skill-deslop](skill-deslop.md) — 以 stop-slop 為基礎, 加入 tropes.fyi 目錄與科學寫作例外
- [soundshuman](soundshuman.md) — 吸收 stop-slop 的結構 pattern 與 checklist
- [humanizer](humanizer.md) — 有 `weak alone` 分級, 規則較不絕對
- [anti-slop (elithrar)](anti-slop.md) — 明確列出"不要修的語氣", 與 stop-slop 的絕對規則相反
- [no-ai-slop](no-ai-slop.md), [slopkit](slopkit.md) (自辦 benchmark 給 68/100), [humanizer-skill (Aboudjem)](humanizer-skill.md), [anti-ai-slop-writing](anti-ai-slop-writing.md), [unslop (mshumer)](unslop.md), [Text Anti-Slop Writing Assistant](text-anti-slop-writing-assistant.md)
