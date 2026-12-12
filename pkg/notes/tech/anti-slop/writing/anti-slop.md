# anti-slop (`elithrar/dotfiles` 內的 skill)

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/elithrar/dotfiles/tree/main/.agents/skills/anti-slop> |
| Type | `skill` (skill 名稱 `anti-slop`, 個人 dotfiles 中的一個資料夾, 非獨立 repo) |
| Author / License | Matt Silverlock (`elithrar`) / MIT (dotfiles repo) |
| Stats | dotfiles repo 227 stars, 17 forks, last push 2026-12-02; 此 skill 路徑共 3 個 commit: 2026-07-28 建立, 2026-07-30, 2026-09-05 (2026-12-03 via GitHub API) |
| Noted | 2026-12-03 |
| Brief | 一個 14 行的"編輯者"skill: 只做小幅措辭修改去掉 filler, 明確保留作者語氣, 並強調文體特徵無法證明是 AI 所寫 |

## 摘要 (Summary)

- 這是整批 writing skill 中最克制的一個: `SKILL.md` 只有 14 行, 細節放在 104 行 `references/tells.md`, 且明說 "Do not treat its vocabulary as banned words."
- 最大優勢是`防過度修改`: `tells.md` 有 `What to keep` 一節 (earned fragments, deliberate parallelism, 強收尾, 第一人稱立場) 與 5 個 validation questions, 判準是"作者被問到時能否為這個選擇辯護".
- 最大限制是`規模與分發`: 沒有 script, 沒有分數, 沒有安裝指令或 plugin manifest; 它是作者個人 dotfiles 的一部分, 隨時可能被調整或刪除.
- description 刻意縮小觸發範圍: "ordinary drafting does not require this skill", 只在 anti-slop pass, editorial review 或"讓文字更像人寫的"請求時啟用.
- 建議 `採用` (以複製方式): 對本 workspace 的中英混寫筆記, 這種"輕手 + 保留語氣"的判準最不會誤傷; 把資料夾複製進 `.agents/skills/` 自行維護.

## 它是什麼 (What is it)

| 檔案 | 內容 |
| --- | --- |
| `SKILL.md` (14 行) | 小幅修改原則, 讀全文理解語氣, 依 review / edit 兩種請求決定輸出 |
| `references/tells.md` (104 行) | 12 種 tell 表格 (含"為何損害信任"欄), before/after, `What to keep`, 19 個詞的 lexicon 對照, 結構性 tell, 5 個 validation questions, 依文體調整修改力道 |

輸出規則 (`SKILL.md:14`): review 請求回傳重要發現與建議修改; edit 請求直接改並重讀受影響段落; 使用者只要成品時不附 change log.

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 觸發準確度 | description 明確排除一般寫作 | 無 | 同類最精準 |
| 改寫品質與事實保真 | 保留事實, 引文, 技術主張與段落結構 | 無機械檢查 | 保守可信 |
| Token 成本 | 14 行常駐, reference 按需 | 無 | 最低 |
| 維護與分發 | 作者仍在更新 dotfiles | 非獨立專案, 無版本 | 需自行 vendor |

### 觸發準確度

- 證據: `SKILL.md:3` description "Use for an anti-slop pass, editorial review, or requests to make writing sound more human; ordinary drafting does not require this skill."
- 優勢: 與 [anti-ai-slop-writing](anti-ai-slop-writing.md) 的 "Activates on any writing task" 正好相反, 不會干擾一般寫作.
- 劣勢: 查過 frontmatter 與全文, 未發現劣勢.
- 結論: 可與其他 skill 共存.

### 改寫品質與事實保真

- 證據: `SKILL.md:8` "Preserve facts, citations, technical claims, paragraph structure, and the author's argument unless the user asks for a broader rewrite. Stylistic patterns cannot establish whether a person or model wrote a passage."; `tells.md` `What to keep` 與 `The validation questions` (例如"刪掉會不會失去意義", "這是公式還是選擇").
- 優勢: 明說 lexicon "Not banned outright — flagged for scrutiny. If the plain word is worse, keep the original."
- 劣勢: 沒有 fact diff 或 linter; 修改幅度靠模型.
- 結論: 規則設計上最不會改爛有個性的文字.

### Token 成本

- 證據: `SKILL.md` 14 行; `references/tells.md` 104 行, 只在 "detailed pass or a contested edit" 時讀 (`SKILL.md:12`).
- 優勢: 常駐成本極低.
- 劣勢: 查過兩個檔案, 未發現劣勢.
- 結論: 最低.

### 維護與分發

- 證據: `gh api repos/elithrar/dotfiles/commits?path=.agents/skills/anti-slop` 共 3 筆, 最新為 2026-09-05 "Prune redundant skills and align workflows with Astra guidance (#112)"; repo 無 release.
- 優勢: 作者持續維護整個 dotfiles.
- 劣勢: 無 plugin manifest, 無 `npx skills` 支援說明; 上游變動不會通知.
- 結論: 複製一份到本地維護.

## 細節 (Details)

```bash
# sparse checkout 單一資料夾
git clone --depth 1 --filter=blob:none --sparse https://github.com/elithrar/dotfiles
cd dotfiles && git sparse-checkout set .agents/skills/anti-slop
```

- 語言: 規則與 lexicon 為英文; validation questions 是語言中立的判準, 可用於中文 (`推論`).
- 本機現況: 未安裝 (2026-12-03 `ls` 確認).

## 相關參考 (References)

- [no-ai-slop](no-ai-slop.md) — 同樣以最小修改與保留語氣為原則, 規則較多
- [stop-slop](stop-slop.md) — 規則絕對 (刪所有副詞), 與本 skill 的 `What to keep` 立場相反
- [humanizer](humanizer.md) — `weak alone` 分級是類似的防過度修改機制
- [anti-slop (dmmulroy)](../coding/anti-slop.md) — 同名, 但對象是 TypeScript 程式碼
- [slopkit](slopkit.md), [soundshuman](soundshuman.md), [humanizer-skill (Aboudjem)](humanizer-skill.md), [skill-deslop](skill-deslop.md), [anti-ai-slop-writing](anti-ai-slop-writing.md), [unslop (mshumer)](unslop.md), [Text Anti-Slop Writing Assistant](text-anti-slop-writing-assistant.md)
