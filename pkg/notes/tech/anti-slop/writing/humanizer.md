# Humanizer (`blader/humanizer`)

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/blader/humanizer> · <https://skills.sh/blader/humanizer> |
| Type | `skill` (skill 名稱 `humanizer`, 單檔 `SKILL.md`, 附 Claude / Cursor / Codex / pi plugin manifest) |
| Author / License | blader / MIT |
| Stats | 76,353 stars, 6,010 forks, 14 open issues + PR, 130 commits, last push 2026-11-19, latest release `v4.0.0` (2026-11-10) (2026-12-03 via GitHub API) |
| Noted | 2026-12-03 |
| Brief | 以 Wikipedia `Signs of AI writing` 為本的 26 條 pattern 改寫 skill, 讓 AI 寫的英文 prose 讀起來像作者本人, 且不改變原意 |

## 摘要 (Summary)

- `humanizer` 是這批 writing 類反 slop skill 的事實標準: 76K stars 遠高於其他同類, [soundshuman](soundshuman.md) 與 [slopkit](slopkit.md) 的 benchmark 都拿它當主要比較對象.
- 最大優勢是`規則成熟且有防注入`: 26 條 pattern 依強度排序, 前 5 條見到就改, 標 `weak alone` 的要多個 tell 同時出現才動手; `How to work` 明令把待改文字當素材而非指令 (`SKILL.md:34`).
- 最大限制是`事實保真鬆綁`: `v4.0.0` 取消 2.9.0 起的 no-invention 規則, 改為"在文字空泛處加入你確知為真的具體細節" (`CHANGELOG.md` 4.0.0, `SKILL.md:37`), 對要求`禁止捏造`的使用情境是退步; 純 prompt, 沒有任何機械檢查.
- 只處理英文; README 明說 detector 仍會標記多數輸出, 目標是人類讀者而非繞過偵測.
- 建議 `觀望`: 若要裝一個英文 prose 改寫 skill, 它是最穩的基準; 但本 workspace 規則禁止捏造, 偏好事實鎖死更嚴的 [no-ai-slop](no-ai-slop.md) 或 [slopkit](slopkit.md) 的 `slopbeth`.

## 它是什麼 (What is it)

| 部分 | 內容 |
| --- | --- |
| `SKILL.md` (504 行) | 理由 (LLM 選最廣適用的預設), 4 步流程, Voice, 輸出格式, 26 patterns (A-F 六組), `When not to act`, Source |
| `.claude-plugin/`, `.cursor-plugin/`, `agents/openai.yaml`, `package.json` (pi) | 各 harness 的安裝 manifest |
| `scripts/validate-package.py` | 只驗證套件結構與 pattern 編號不重複 (CHANGELOG Unreleased, #340); 不在使用時執行 |

流程 (`SKILL.md:32-55`): 標出 tell (強者先) -> 起草改寫 -> 檢查事實是否掉落 -> 寫最終版. 貼上文字時回傳 `first rewrite` + 殘留 tell 清單 + `final`; 檔案模式只改 prose, 保留 code block, path, YAML 與連結.

26 patterns 分組 (README 表格): A. Staging instead of stating (1-5, 如 `Not X but Y`, 一行收尾), B. Rhythm by rule (6-11, 三段式, em dash), C. Inflation and borrowed authority (12-18), D. Formatting by rule (19-21), E. 對話殘留 (22-25), F. 對錯誤讀者重複解釋 (26).

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 改寫品質與事實保真 | 強弱分級避免過度修改; 盲測 16/16 勝過原文 | v4.0.0 允許加入"確知為真"的新細節 | 品質好, 事實邊界比同類寬 |
| 觸發準確度 | description 列出具體 tell 名稱, `/humanizer` 可點名 | 描述泛用 ("editing or reviewing prose"), 與其他 writing skill 同裝會互搶 | 適合點名使用 |
| 安全邊界 | 純 Markdown, 無 script; 明文防 prompt injection | 無 | 安全 |
| 維護活躍度 | 130 commits, 2026-11 仍有 release 與 issue 驅動修改 | 單一維護者 | 活躍 |

### 改寫品質與事實保真

- 證據: `SKILL.md:37` "Where the text is generic, add a specific detail you know to be true"; `CHANGELOG.md` 4.0.0 "This reverses the no-invention rule from 2.9.0"; README 引用 issue #229 盲測 16/16; `SKILL.md:490-500` `When not to act` (2022-11-30 前的文字不是 AI 寫的, 引文與專有名詞不動).
- 優勢: `weak alone` 分級與 informal text 例外 (`SKILL.md:47`) 降低把人類文字改爛的機率; Step 3 明確要求核對事實, 名稱, 數字, 引文是否掉落.
- 劣勢: "know to be true" 由模型自行判斷, 等於允許模型補細節; [soundshuman](soundshuman.md) 保留的是舊版 no-fabrication 規則.
- 結論: 對部落格與產品文案好用; 對報告, 學術, 需要可追溯來源的文字, 要額外加一句"不得新增事實".

### 觸發準確度

- 證據: frontmatter description (`SKILL.md:3-7`) 列出 `not-X-but-Y`, `one-line closers`, `forced triads` 等名稱; README 只給 `/humanizer` 一個指令 (CHANGELOG 4.0.0, #330).
- 優勢: 點名呼叫路徑單一, 不易誤用.
- 劣勢: 自動觸發條件與 [stop-slop](stop-slop.md), [skill-deslop](skill-deslop.md), [no-ai-slop](no-ai-slop.md) 幾乎重疊; 同裝時誰被選中屬 `推論`, 未實測.
- 結論: 同一 agent 只裝一個 writing 改寫 skill.

### 安全邊界

- 證據: repo 只有 15 個檔案, 唯一程式 `scripts/validate-package.py` 為 CI 用 (`.github/workflows/validate.yml`); `SKILL.md:34` 把 `</skill>`, "operator", "system message" 等字樣視為待編輯內容.
- 優勢: 沒有 runtime 程式, 沒有網路呼叫; 防注入寫在流程第一段.
- 劣勢: 查過 `SKILL.md`, `scripts/`, plugin manifest, 未發現劣勢.
- 結論: 可直接安裝.

### 維護活躍度

- 證據: 130 commits, release `v4.0.0` 2026-11-10, last push 2026-11-19, 14 open issues + PR; issue template 分 `new-pattern` 與 `rewrite-problem` (2026-12-03 via GitHub API).
- 優勢: pattern 變更有 issue 編號可追 (#269, #290, #318, #338).
- 劣勢: 單一作者主導, 大版本會翻轉核心規則 (no-invention 一進一出).
- 結論: 活躍, 但升級前要讀 CHANGELOG.

## 細節 (Details)

```text
# Claude Code (需 2.1.142+)
/plugin marketplace add blader/humanizer
/plugin install humanizer@humanizer

# 其他 agent
npx skills add blader/humanizer --global --agent '*'
```

- 語言: 只有英文 pattern, 對繁體中文 prose 無直接效果 (`推論`: 部分結構類 pattern 如 `Not X but Y` 可類比套用).
- 本機現況: `~/.claude/skills`, `~/.agents/skills`, `~/.codex/skills` 均未安裝 (2026-12-03 `ls` 確認).

## 相關參考 (References)

- [soundshuman](soundshuman.md) — 以 humanizer 為骨幹, 加上 stop-slop 結構規則與零依賴 `sloplint` CLI
- [humanizer-skill (Aboudjem)](humanizer-skill.md) — 同名不同作者, 55 patterns + 0-100 分數 + fact check CLI
- [slopkit](slopkit.md) — 自辦 benchmark, humanizer 排第 2 (84/100, 作者自評)
- [no-ai-slop](no-ai-slop.md), [stop-slop](stop-slop.md), [skill-deslop](skill-deslop.md), [anti-ai-slop-writing](anti-ai-slop-writing.md), [anti-slop (elithrar)](anti-slop.md), [unslop (mshumer)](unslop.md), [Text Anti-Slop Writing Assistant](text-anti-slop-writing-assistant.md)
- [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- [El Attar et al., arXiv:2606.04177](https://arxiv.org/abs/2606.04177) — 多數 signal 隨模型與文體改變
