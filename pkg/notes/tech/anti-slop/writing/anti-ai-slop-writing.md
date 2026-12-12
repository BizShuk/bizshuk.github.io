# Anti-AI-Slop Writing (`jalaalrd/anti-ai-slop-writing`)

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/jalaalrd/anti-ai-slop-writing> |
| Type | `skill` (skill 名稱 `anti-ai-slop-writing`, `SKILL.md` + `references/banned-words.md`) |
| Author / License | Jalaaldeen / README 寫 MIT, 但 repo 沒有 `LICENSE` 檔 (GitHub API `license` 為 null) |
| Stats | 640 stars, 69 forks, 2 open issues + PR, 6 commits, last push 2026-04-18, 無 release (2026-12-03 via GitHub API) |
| Noted | 2026-12-03 |
| Brief | 給"寫作產出"(tweet, email, bio, LinkedIn, cover letter) 用的生成期約束: 禁用詞表 + 結構, 標點, 格式的硬性數字規則 |

## 摘要 (Summary)

- 與其他 writing skill 不同, 它的定位是`生成時約束`而非改寫既有草稿: description 寫 "Activates on any writing task", 並要求 "Apply all rules silently" (`SKILL.md:122`).
- 最大優勢是`社群文體覆蓋`: 針對社群貼文的格式規則 (不用 emoji bullet, 不用 "🧵" 開場, hashtag 0-2 個, 純文字情境不用 markdown) 是其他 skill 較少涵蓋的.
- 最大限制是`規則互相拉扯且來源未附`: 一方面禁止捏造 (`SKILL.md:70`, `:76`), 另一方面要求 "Use actual numbers", "Reference time, place... last Tuesday", "Use real verifiable names" (`SKILL.md:58`, `:66`, `:82`), 在沒有素材時會把模型推向編造具體細節 (`推論`); README 引用的 "Carnegie Mellon (2025)", "Buffer's 52M post analysis" 沒有連結.
- 授權不明確 (無 LICENSE 檔); README 的 plugin 安裝指向 `jalaalrd/founder-toolkit`, 該 repo 查無 (GitHub API 404).
- 建議 `不採用`: 觸發範圍過廣且規則有衝突; 社群格式規則可摘入自己的 prompt.

## 它是什麼 (What is it)

| 區塊 | 重點 |
| --- | --- |
| Before Writing | 先載入 `references/banned-words.md` (52 條列項 + 禁用詞段落) |
| Structural Rules | 不用三段式, 不能連續三句同長度, 不用 parataxis, 不 hedge, 不用被動 |
| Punctuation Rules | em dash 每 500 字最多 1 個, 驚嘆號每 1,000 字最多 1 個, 鼓勵分號 |
| What To Do Instead | 具體, 數字, 真實名稱, 摩擦與混亂, 縮寫, "less obvious word" |
| Accuracy and Honesty | 不捏造數據, 引文, 軼事 |
| Formatting Rules | 社群, email, DM 不用 markdown header 與粗體 |
| Self-Check | 11 題交付前自查 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 觸發準確度 | 觸發詞列得完整 | "any writing task" 會套用到所有寫作, 且要求靜默套用 | 過廣 |
| 改寫品質與事實保真 | 有明文禁止捏造 | 同時要求具體數字, 名稱, 時間 | 規則衝突 |
| 證據與授權 | README 列研究來源名稱 | 無連結, 無 LICENSE 檔, plugin repo 404 | 不透明 |
| 維護活躍度 | 結構簡單 | 6 commits, 2026-04 後無更新 | 停滯 |

### 觸發準確度

- 證據: `SKILL.md:3` "Activates on any writing task — tweets, emails, articles, bios, captions, reports, copy, messages, LinkedIn posts, cover letters, README files"; `SKILL.md:122` "Apply all rules silently. Never mention them."
- 優勢: 想要"所有輸出都套用"的人不需要點名.
- 劣勢: README, commit message, 技術文件也會被套上社群文體規則 (例如鼓勵 "Let sentences be ugly sometimes"); 靜默套用讓使用者看不到哪條規則改了文字.
- 結論: 不適合常駐.

### 改寫品質與事實保真

- 證據: `SKILL.md:70` "Never invent anecdotes"; `SKILL.md:76` "Never invent data, studies, or statistics"; `SKILL.md:58` "Use actual numbers"; `SKILL.md:66` "Ground text in real moments — 'last Tuesday,' 'at 2am'"; `SKILL.md:20` 不可連續三句同長度; `SKILL.md:42` em dash 上限.
- 優勢: 數字化規則易於人工檢查.
- 劣勢: 使用者沒提供素材時, 具體化規則與禁止捏造規則互斥, 模型如何取捨未定義.
- 結論: 有素材時可用, 無素材時風險高.

### 證據與授權

- 證據: `README.md:9` 列 "Carnegie Mellon (2025), Wikipedia's Signs of AI Writing page, Buffer's 52M post analysis" 但只有名稱; repo 檔案清單只有 README, `.gitignore`, `SKILL.md`, `banned-words.md`; `gh api repos/jalaalrd/founder-toolkit` 回 404 (2026-12-03).
- 優勢: 只有 Wikipedia 頁面可公開查證.
- 劣勢: 其餘研究無法追溯; 授權只在 README 一行文字.
- 結論: 引用或 fork 前先向作者確認授權.

### 維護活躍度

- 證據: 6 commits, last push 2026-04-18, 2 open issues + PR (2026-12-03 via GitHub API).
- 優勢: 檔案少.
- 劣勢: 安裝文件指向不存在的 marketplace repo, 無人修正.
- 結論: 停滯.

## 細節 (Details)

```bash
cp -r skills/anti-ai-slop-writing ~/.claude/skills/
```

- README 也建議直接把 `SKILL.md` 貼進 ChatGPT / Claude.ai 對話開頭當約束.
- 語言: 只有英文規則.
- 本機現況: 未安裝 (2026-12-03 `ls` 確認).

## 相關參考 (References)

- [no-ai-slop](no-ai-slop.md) — 同樣禁止捏造, 但以最小修改為原則, 沒有具體化與禁止捏造的衝突
- [humanizer](humanizer.md), [stop-slop](stop-slop.md), [skill-deslop](skill-deslop.md) — 以改寫既有草稿為主
- [slopkit](slopkit.md) — 自辦 benchmark 給本 skill 65/100 (最低)
- [soundshuman](soundshuman.md), [humanizer-skill (Aboudjem)](humanizer-skill.md), [anti-slop (elithrar)](anti-slop.md), [unslop (mshumer)](unslop.md), [Text Anti-Slop Writing Assistant](text-anti-slop-writing-assistant.md)
- [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
