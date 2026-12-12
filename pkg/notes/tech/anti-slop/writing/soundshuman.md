# soundshuman (`aashaexo/soundshuman`)

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/aashaexo/soundshuman> |
| Type | `skill` + CLI (skill 名稱 `humanize`, CLI `sloplint`, 附 Claude Code plugin manifest) |
| Author / License | aasha / MIT (GitHub API 顯示 `NOASSERTION`, 因 `LICENSE` 併列三個上游 MIT 版權) |
| Stats | 309 stars, 19 forks, 1 open issue, 2 commits, created 與 last push 同為 2026-08-07, 無 release, `version 1.0.0` (2026-12-03 via GitHub API) |
| Noted | 2026-12-03 |
| Brief | 把 humanizer, stop-slop, brandonwise/humanizer 合成一個改寫 skill, 再加上 JSON rule pack 與零依賴 `sloplint` CLI, 讓文件 repo 能在 pre-commit 與 CI 擋 slop |

## 摘要 (Summary)

- `soundshuman` 是"skill + linter"的合併包: 396 行 `SKILL.md` (41 patterns, 改寫用), 242 行 `rules/slop-rules.json` (3 層詞彙, 38 個 phrase, 20 個 regex), 439 行 `bin/sloplint.js` (只 require `fs`, `path`).
- 最大優勢是`可機械驗證`: `sloplint score / analyze / fix / scan --fail-above` 給出可追溯到規則的 0-100 分數, 可掛 pre-commit 與 CI; rule 是資料不是程式, 改 house rule 是一行 JSON diff.
- 最大限制是`一次性發布`: 只有 2 個 commit 且同日完成, 之後未再更新; README 的 CI 範本用 `npx --yes soundshuman`, 但 npm registry 查無此套件 (2026-12-03 `npm view` 回 404), 照抄會失敗, 也留下被他人搶註的風險 (`推論`).
- 保留上游舊版 humanizer 的 no-fabrication 規則 (`SKILL.md:29`), 比現行 [humanizer](humanizer.md) v4 嚴格.
- 建議 `觀望`: 想要"文件 repo 的 slop lint"時值得 vendor `sloplint.js` + rule pack 自己維護; 不建議當成持續更新的上游依賴.

## 它是什麼 (What is it)

| 來源 | 貢獻 (README `What was taken from where`) |
| --- | --- |
| [blader/humanizer](humanizer.md) | 改寫骨幹: Wikipedia pattern 目錄, voice calibration, no-fabrication, draft -> audit -> final |
| [hardikpandya/stop-slop](stop-slop.md) | 結構類 pattern (false agency, narrator-from-a-distance, binary contrast), 交付前 checklist |
| brandonwise/humanizer | 工具面: 分層詞彙, burstiness / type-token ratio / trigram repetition 統計訊號, 0-100 分數, repo 掃描與 CI gate |
| Aider / ast-grep / Biome | 改寫以 git diff 呈現, rules as data, 事後 pre-commit / CI 防線 |

分數 (README `Scoring, briefly`): 每 100 字 pattern 密度取 log (70%) + 統計均勻度 (30%), 短文本降低信心.

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 可機械驗證 | 零依賴 CLI, 分數可追溯, CI / pre-commit 範本 | CI 範本指向未發布的 npm 套件 | 值得 vendor |
| 改寫品質與事實保真 | 41 patterns + 嚴格 no-fabrication + voice calibration | 合併三家規則, 自身無 benchmark | 規則完整 |
| 安全邊界 | CLI 只讀寫指定檔案, 無網路 | `npx --yes soundshuman` 搶註風險 | 自行 vendor 即安全 |
| 維護活躍度 | MIT, 結構清楚易 fork | 2 commits, 2026-08-07 後無更新 | 視為快照 |

### 可機械驗證

- 證據: `bin/sloplint.js:14-15` 只 require `fs`, `path`; `bin/sloplint.js:343` `fix [file] [-w]`; `rules/slop-rules.json` 的 key 為 `vocabulary` (3 tiers), `phrases` (38), `regex` (20) (2026-12-03 以 Python 讀 JSON 計數); `tests/sloplint.test.js` 90 行; `.github/workflows/slop-check.yml` 跑 `npm test` 與 `scan docs --fail-above 60`.
- 優勢: `fix` 只套用 phrase 表中 `fix` 欄位非 null 的機械替換 (`bin/sloplint.js:243-249`), 改寫交給 skill, 兩者分工清楚.
- 劣勢: 統計訊號 (burstiness 等) 只對英文有意義; 分數門檻 25 / 50 為作者設定, 未附校準資料.
- 結論: 本 skill 中唯一能直接掛在 git hook 的英文 prose linter 之一 (另一個是 [humanizer-skill](humanizer-skill.md) 的 CLI).

### 改寫品質與事實保真

- 證據: `SKILL.md:29` "Never invent facts... must not contain any fact, name, number, date, quote, or citation that isn't in the source text"; `SKILL.md:34-42` voice calibration; `SKILL.md:339-368` false positive 與"人類寫作特徵要保留".
- 優勢: 比 [humanizer](humanizer.md) v4 多了結構類 pattern (14 false agency, 41 narrator-from-a-distance) 並維持禁止捏造.
- 劣勢: 沒有自己的 before/after benchmark, 品質主張來自上游.
- 結論: 規則面是三家的聯集, 適合當參考目錄.

### 安全邊界

- 證據: README CI 範本 `npx --yes soundshuman scan docs --fail-above 50`; `npm view soundshuman` 回 `E404` (2026-12-03).
- 優勢: 本地 `node bin/sloplint.js` 只動指定路徑, 無網路呼叫.
- 劣勢: `npx --yes` 會不經確認執行 registry 上任何同名套件; 目前套件不存在, 一旦被第三方註冊即成供應鏈入口 (`推論`).
- 結論: 不要照抄 CI 範本, 改用 vendored 路徑.

### 維護活躍度

- 證據: 2 commits, created_at 與 pushed_at 皆為 2026-08-07, 1 open issue (2026-12-03 via GitHub API).
- 優勢: 檔案少 (21 個), 讀完即可接手.
- 劣勢: 上游 humanizer 之後的修正 (例如 #318 informal text 例外, #338) 都沒有同步進來.
- 結論: 當作 2026-08 的快照.

## 細節 (Details)

```bash
# Claude Code plugin
/plugin marketplace add aashaexo/soundshuman
/plugin install soundshuman@soundshuman

# CLI (repo 內)
node bin/sloplint.js score draft.md
node bin/sloplint.js scan docs/ --fail-above 50
scripts/install-git-hook.sh 50
```

- `Always-on mode`: README 提供一段可貼進 `CLAUDE.md` 的短版規則 (禁用詞, 禁 em dash, 不得捏造).
- 本機現況: 未安裝 (2026-12-03 `ls` 確認); 依 skill 規則只讀未執行 CLI.

## 相關參考 (References)

- [humanizer](humanizer.md) — 改寫骨幹的上游; 現行 v4 已放寬 no-invention
- [stop-slop](stop-slop.md) — 結構類 pattern 的上游
- [humanizer-skill (Aboudjem)](humanizer-skill.md) — 同樣有 0-100 分數 CLI, 另有 fact diff 與 5 種 voice
- [slopkit](slopkit.md) — 另一個帶 script 驗證的 writing skill, 但偏 benchmark 與保真檢查
- [brandonwise/humanizer](https://github.com/brandonwise/humanizer) — 統計訊號與 CLI 的上游
