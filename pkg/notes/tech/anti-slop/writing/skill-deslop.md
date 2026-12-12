# deslop (`stephenturner/skill-deslop`)

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/stephenturner/skill-deslop> |
| Type | `skill` (skill 名稱 `deslop`, `SKILL.md` + 4 份 references; release 提供 `.skill` 檔給 Claude.ai / Claude Desktop) |
| Author / License | Stephen Turner / MIT |
| Stats | 452 stars, 31 forks, 4 open issues + PR, 1 commit, created 與 last push 同為 2026-03-18, latest release `v1.0.0` (2026-03-18) (2026-12-03 via GitHub API) |
| Noted | 2026-12-03 |
| Brief | 把 [stop-slop](stop-slop.md) 的規則與 tropes.fyi 的 AI 寫作 trope 目錄合併, 範例偏重科學寫作 (manuscript, abstract, grant narrative, peer review response) |

## 摘要 (Summary)

- `deslop` 是 writing 類中唯一以`科學寫作`為主場景的 skill: description 列出 manuscripts, abstracts, cover letters, grant narratives, discussion sections, peer review responses; 範例來自 forecast ensembling, single-cell RNA-seq, grant aims.
- 最大優勢是`目錄完整且區分術語與 buzzword`: 10 條 core rules + 17 條 quick checks + 326 行 `tropes.md`; 明說 "Weighted interval score" 這類領域術語不算 jargon (`SKILL.md:39`), 只抓 "leverage", "landscape" 等商業詞.
- 最大限制是`README 與 SKILL 不一致`: README 宣稱科學寫作會容許 methods 段落的被動語態, 但 `SKILL.md:68` quick check 仍是 "Any passive voice? Find the actor"; 沒有禁止捏造條款; 承襲 stop-slop 的絕對規則 (三項列舉改成兩項或一項, `SKILL.md:83`).
- 單一 commit 後未更新.
- 建議 `觀望`: 寫英文論文或 grant 時可當 checklist 參考 `tropes.md` 與 `examples.md`; 常駐 skill 選 [no-ai-slop](no-ai-slop.md) 或 [humanizer](humanizer.md).

## 它是什麼 (What is it)

| 檔案 | 行數 | 內容 |
| --- | --- | --- |
| `SKILL.md` | 130 | 10 core rules, quick checks, 5 維度評分 (低於 35/50 重寫, 同 stop-slop), 兩個 inline 範例 |
| `references/tropes.md` | 326 | 改編自 [tropes.fyi](https://tropes.fyi): word choice, sentence / paragraph structure, tone, formatting, composition |
| `references/structures.md` | 257 | binary contrast, negative listing, dramatic fragmentation, passive voice 等 |
| `references/phrases.md` | 215 | 要刪或替換的片語 |
| `references/examples.md` | 179 | before/after, 多數為科學寫作 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 科學寫作適配 | 術語與 buzzword 分開, 範例貼近論文 | methods 被動語態例外只寫在 README | 部分適配 |
| 改寫品質與事實保真 | 要求具名來源 ("If you cannot name the expert, you do not have a source.") | 無禁止捏造條款, 規則絕對 | 中等 |
| 觸發準確度 | description 列出 deslop, de-AI 等明確觸發詞 | 也寫 "whenever the user asks you to write or draft anything", 範圍過廣 | 易過度觸發 |
| 維護活躍度 | 有 `.skill` release | 1 commit, 無後續 | 快照 |

### 科學寫作適配

- 證據: `SKILL.md:3` description; `SKILL.md:39` 領域術語段落; `SKILL.md:45` 科學寫作用 "we" 與具名引用; README:9 "accounts for conventions like passive voice in methods sections"; `SKILL.md:68` "Any passive voice? Find the actor, make them the subject."
- 優勢: `examples.md` 有 discussion section, grant aims 等實例 (`references/examples.md:39`, `:126-131`).
- 劣勢: methods 被動語態的例外沒有寫進 `SKILL.md` 或 references (全檔 `grep -i methods` 只命中範例內文).
- 結論: 用在 methods 段落前要自己加例外.

### 改寫品質與事實保真

- 證據: `SKILL.md:37` 具名來源規則; `SKILL.md:49`, `:57` 禁 em dash; `SKILL.md:83` 三項列舉要改; 全檔 `invent` 只出現在 "invented concept labels" (trope 名稱), 無 no-fabrication 規則.
- 優勢: 反對 vague attribution, 對學術寫作重要.
- 劣勢: 學術文字常需三項並列 (三個 aims, 三個 cohort), 硬改會失真.
- 結論: 規則要人工裁量.

### 觸發準確度

- 證據: `SKILL.md:3` "Also use when the user asks you to write or draft anything and wants it to sound natural".
- 優勢: 觸發詞具體 (`deslop`, `de-AI`, `remove AI tropes`).
- 劣勢: 寫作類請求幾乎都會命中, 與其他 writing skill 同裝時衝突 (`推論`, 未實測).
- 結論: 同一 agent 只裝一個.

### 維護活躍度

- 證據: 1 commit 2026-03-18, release `v1.0.0` 同日, 4 open issues + PR (2026-12-03 via GitHub API).
- 優勢: 結構清楚, 易 fork.
- 劣勢: 上游 stop-slop 與 tropes.fyi 的後續變動未同步.
- 結論: 快照.

## 細節 (Details)

```bash
git clone https://github.com/stephenturner/skill-deslop.git
cd skill-deslop && zip -r deslop.skill SKILL.md references/
```

- Claude.ai: 上傳 release 的 `.skill` 到 customize/skills; Claude Desktop 可直接雙擊.
- 語言: 只有英文規則.
- 本機現況: 未安裝 (2026-12-03 `ls` 確認).

## 相關參考 (References)

- [stop-slop](stop-slop.md) — 規則, 範例, 評分表的來源
- [tropes.fyi](https://tropes.fyi) — `tropes.md` 的來源 (Ossama Hassanein)
- [humanizer](humanizer.md), [no-ai-slop](no-ai-slop.md) — 有較完整的例外與保真規則
- [slopkit](slopkit.md) — 自辦 benchmark 給 deslop 72/100
- [soundshuman](soundshuman.md), [humanizer-skill (Aboudjem)](humanizer-skill.md), [anti-ai-slop-writing](anti-ai-slop-writing.md), [anti-slop (elithrar)](anti-slop.md), [unslop (mshumer)](unslop.md), [Text Anti-Slop Writing Assistant](text-anti-slop-writing-assistant.md)
