# humanizer-skill (`Aboudjem/humanizer-skill`)

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/Aboudjem/humanizer-skill> · <https://adam-boudjemaa.com/tools/humanizer-skill> |
| Type | `skill` (skill 名稱 `humanizer`, 附 Claude Code plugin) + 選用 Node CLI (`cli/`, package 名 `humanizer-metrics`) |
| Author / License | Adam Boudjemaa / MIT |
| Stats | 337 stars, 47 forks, 0 open issues, 77 commits, last push 2026-11-17, latest release `v0.8.4` (2026-11-17) (2026-12-03 via GitHub API) |
| Noted | 2026-12-03 |
| Brief | 指出草稿哪些字詞像 AI (55 patterns, 0-100 分), 再以 5 種 voice 之一改寫; CLI 可在改寫後比對數字, 日期, 版本, URL 是否遺失 |

## 摘要 (Summary)

- 與 [blader/humanizer](humanizer.md) 同名但不同作者; 定位是"先診斷再改寫"的工具組: `detect` / `rewrite` / `edit` 三模式, `casual` / `professional` / `technical` / `warm` / `blunt` 五種 voice, 另有 `--score`, `--iterate N`, `--openings N` 等參數.
- 最大優勢是`機械化的事實保真`: 零依賴 CLI 的 `compare --check-facts` 會在改寫丟失數字, 日期, 版本, URL 或縮寫時 exit 1 (`cli/index.js:31`), 加上 `--fail-above` CI gate 與 pre-commit hook 文件; 這是同類中最接近"可驗證不捏造"的設計.
- 最大限制是`規則量大且內部張力`: `SKILL.md` 443 行 + 302 行 `patterns.md`; `Soul Injection` 鼓勵 "debugging this at 2am with a cold coffee" 這類感官細節與立場 (`SKILL.md:328-334`), 與 `SKILL.md:110` 的 no-fabrication 規則需要模型自行調和.
- 有一份標為實驗性的中文 pattern 附錄 (`patterns.zh.md`, ZH1-ZH15, 簡體), 作者自承未經母語者校驗.
- 建議 `觀望`: 需要"分數 + 事實比對"雙 gate 時是首選; 純改寫用途 context 成本偏高, 先用 [no-ai-slop](no-ai-slop.md).

## 它是什麼 (What is it)

| 部分 | 內容 |
| --- | --- |
| `skills/humanizer/SKILL.md` (443 行) | 參數解析, 55 patterns (content, language, communication, filler, emerging, craft/forensic), burstiness / perplexity 原則, rewrite craft, voice profiles, 各模式執行, 最終檢查 |
| `references/patterns.md` (302 行) | 每個 pattern 的觸發清單與 before/after |
| `references/patterns.zh.md` (132 行) | 實驗性中文 pattern 附錄 |
| `references/always-on-templates.md` (70 行) | 常駐 prompt 範本 |
| `cli/` (`index.js` + `lib/` 共約 1,160 行) | `score`, `scan`, `compare --check-facts`; 只 require `fs`, `path` 與本地模組 |

frontmatter (`SKILL.md:2-13`): `user-invocable: true`, `allowed-tools: Read, Write, Edit, Grep, Glob, AskUserQuestion`; description 宣稱 "Pure Markdown, zero dependencies, no network calls".

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 改寫品質與事實保真 | no-fabrication 規則 + CLI fact diff | Soul Injection 鼓勵新增感官細節 | 有工具兜底 |
| 可機械驗證 | 0-100 分 + Fix first 清單 + CI exit code | 分數權重為作者設定, 對中文不適用 | 同類最完整 |
| 安全邊界 | `allowed-tools` 限縮, 無網路 | 無 | 安全 |
| 多語支援 | 有中文附錄與 5 種語言 README | 中文附錄未驗證 | 實驗性 |
| 維護活躍度 | 77 commits, 2026-11 仍在發版 | 單一作者 | 活躍 |

### 改寫品質與事實保真

- 證據: `SKILL.md:110` "it may not invent facts, names, dates, numbers, or quotes that are not in the source"; `SKILL.md:330` "Use specific sensory/experiential details... debugging this at 2am with a cold coffee"; `SKILL.md:308` Position engine 要求對意見類文字選一個強立場.
- 優勢: `Concretizer pass` 明說只用來源已有或隱含的具體細節, 缺就標出或詢問.
- 劣勢: voice 與 soul injection 的範例本身就是虛構場景, 模型可能照搬 (`推論`).
- 結論: 搭配 `compare --check-facts` 使用才放心; 但 fact diff 只抓"丟失", 抓不到"新增" (`cli/lib/facts.js` 開頭註解: reports anything the rewrite dropped or altered).

### 可機械驗證

- 證據: README 範例 `before.md` 57/100 -> 6/100; CLI 輸出 lexical 40%, burstiness 28%, repetition 14%, diversity 18% 權重; `cli/index.js:23` `--fail-above`, `cli/index.js:31` `--check-facts`; `docs/pre-commit.md`.
- 優勢: `Fix first` 清單把扣分最多的項目排前面, 可直接當修改順序.
- 劣勢: `npm view humanizer-metrics` 回 404 (2026-12-03), CLI 只能從 repo 以 `node cli/index.js` 執行; 權重沒有校準資料.
- 結論: 本 skill 群中最完整的英文 prose 量測工具.

### 安全邊界

- 證據: `SKILL.md` frontmatter `allowed-tools` 不含 Bash; `cli/lib/facts.js` 註解 "Zero dependencies, no network, no filesystem"; `cli/` 內 `require` 只有 `fs`, `path` 與本地模組.
- 優勢: skill 本身無法執行 shell.
- 劣勢: 查過 frontmatter, `cli/` 全部 require 與 `tools/`, 未發現劣勢.
- 結論: 安全.

### 多語支援

- 證據: `references/patterns.zh.md` 開頭 "本附录（ZH1–ZH15）是作者的临时草稿, 尚未经过中文母语写手校验"; 並指出 burstiness / perplexity 不能直接套用到中文.
- 優勢: 這批 writing skill 中唯一提到中文 tell (四字成語密度, 翻譯腔, 的/了 過度使用).
- 劣勢: 簡體, 未驗證, CLI 分數仍為英文模型.
- 結論: 可當繁體中文寫作 slop 規則的起點素材, 不可直接信任.

### 維護活躍度

- 證據: 77 commits, `v0.8.4` 2026-11-17, 0 open issues (2026-12-03 via GitHub API); 有 CI workflow 與 docs-site.
- 優勢: 版本迭代快.
- 劣勢: 0.x 版本, 參數介面可能再變.
- 結論: 活躍.

## 細節 (Details)

```bash
npx skills add Aboudjem/humanizer-skill -g -a claude-code
# 在 agent 中
/humanizer --file draft.md --voice casual
# CLI (repo 內)
node cli/index.js score examples/blog-post/before.md
```

- README 標示實測過的只有 Codex CLI; Claude Code, Cursor, Gemini CLI, Copilot, OpenCode 為"install tested".
- 本機現況: 未安裝 (2026-12-03 `ls` 確認); 依 skill 規則只讀未執行 CLI.

## 相關參考 (References)

- [humanizer (blader)](humanizer.md) — 同名的主流版本, 26 patterns, 無 CLI
- [soundshuman](soundshuman.md) — 另一個帶 0-100 分數 CLI 的 skill, 規則以 JSON 管理
- [slopkit](slopkit.md) — `preservation_check.py` 是同類的事實比對工具
- [no-ai-slop](no-ai-slop.md), [stop-slop](stop-slop.md), [skill-deslop](skill-deslop.md), [anti-ai-slop-writing](anti-ai-slop-writing.md), [anti-slop (elithrar)](anti-slop.md), [unslop (mshumer)](unslop.md), [Text Anti-Slop Writing Assistant](text-anti-slop-writing-assistant.md)
