# unslop (`mshumer/unslop`)

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/mshumer/unslop> |
| Type | `tool` (Python CLI `unslop.py`) + `skill` (`skills/unslop/SKILL.md`, 教 agent 如何執行這個工具) |
| Author / License | `mshumer` (GitHub profile 未填顯示名稱) / MIT |
| Stats | 575 stars, 37 forks, 5 open issues + PR, 2 commits, created 與 last push 同為 2026-03-18, 無 release (2026-12-03 via GitHub API) |
| Noted | 2026-12-03 |
| Brief | 不靠人工列禁用清單, 而是讓 Claude Code 針對一個 domain 大量生成樣本, 統計模型反覆出現的預設寫法, 產出一份"下次要避免什麼"的 `skill.md` |

## 摘要 (Summary)

- `unslop` 是這批中唯一`以實驗產生規則`的工具: 給一個 domain (例如 "blog writing" 或 "startup SaaS landing pages"), 它跑 `claude -p` 生成 50 份樣本 (visual 模式加 Playwright 截圖), 再讓 Claude 分析重複 pattern, 寫成 `skill.md`, 最後做 before/after 比較.
- 最大優勢是`針對自己的模型與領域`: 規則來自實際樣本而非通用清單; repo 附兩份預先產生的 profile (`profiles/writing.md` 由 100 份樣本產生, `profiles/react-design.md` 由 20 份 HTML 樣本產生), 可直接使用.
- 最大限制是`成本與只綁 Claude Code`: 預設 50 次樣本呼叫 + 分析 + 產生 skill + before/after, 全部透過 `claude -p` (`unslop.py:407`); 分析與 skill 產生步驟以 `--permission-mode acceptEdits` 執行 (`unslop.py:411`), 會在輸出目錄寫檔; 分析品質由同一個模型自評.
- 同時涵蓋 writing 與 design (visual 模式), 依預設 `--type text` 歸在 writing; design 類的同名筆記是 [heydamir/unslop](../design/unslop.md), 兩者無關.
- 建議 `觀望`: `profiles/writing.md` 值得直接讀來補充自己的禁用清單; 要為特定文體 (例如中文技術筆記) 產生 profile 時再在 scratchpad 跑一次, 先用 `--count 10` 控制成本.

## 它是什麼 (What is it)

| 步驟 | 函式 (`unslop.py`) | 內容 |
| --- | --- | --- |
| 1 | `step_generate_prompts` (598) | 依 domain 產生 prompt set (`prompts.json`) |
| 2 | `step_run_samples` (646) | 以 `claude_batch` 平行呼叫 `claude -p` 產生樣本 (`--count` 預設 50, `--concurrency` 預設 5) |
| 3 | `step_render_screenshots` (743) | visual 模式用 Playwright 截圖 |
| 4 | `step_analyze` (789) | 讓 Claude 讀全部樣本寫 `analysis.md` (需計數, 具體) |
| 5 | `step_generate_skill` (870) | 寫出 `skill.md` (以"避免什麼"為主) |
| 6 | `step_before_after` (914) | 同一 prompt 不帶 / 帶 profile 各跑一次比較 |

`skills/unslop/SKILL.md` (40 行) 是給 agent 的操作手冊: clone repo, 建 venv, 選 text / visual, 跑工具, 檢查 `analysis.md` 是否具體, 不夠就重跑或手動重寫分析.

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 規則產生方式 | 實測自己模型的預設, 有 before/after | 分析由同一模型自評, 樣本數決定品質 | 方法新穎 |
| 成本 | `--count`, `--concurrency`, `--model`, `--effort` 可調 | 預設 50+ 次 Claude 呼叫, 分析 timeout 1,800 秒 | 高 |
| 安全邊界 | 只呼叫本機 `claude` CLI | 分析步驟 `acceptEdits` 自動接受寫檔 | 在獨立目錄跑 |
| 維護活躍度 | 程式單檔, 易讀 | 2 commits, 2026-03 後無更新 | 快照 |

### 規則產生方式

- 證據: README `What It Does` 6 步; `profiles/writing.md` 開頭 "Generated from 100 samples"; `profiles/react-design.md` 開頭 "Generated from 20 HTML samples and screenshots", 內容如 "Do not default to the standard SaaS stack: hero -> proof strip or stats -> features -> pricing -> testimonials".
- 優勢: 產出的禁用清單對應實際模型行為, 比通用清單貼近; README `Philosophy` 刻意只寫"避免什麼", 不規定新模板.
- 劣勢: 模型自評自己的 pattern 可能有盲點; `SKILL.md` 自己也預期 analysis 會 "thin or obviously missed repeated patterns" 而需重跑.
- 結論: 適合作為產生 profile 的起點, 人工再審.

### 成本

- 證據: README Options 表: `--count` 50, `--concurrency` 5, `--timeout` 600, `--analysis-timeout` 1800, `--retries` 1; `unslop.py:544` `claude_batch`.
- 優勢: 參數齊全, 可用 `--model sonnet --effort low` 降低成本.
- 劣勢: 每次 run 至少 count + 4 次 Claude 呼叫 (`推論`, 依步驟數估算, 未實測).
- 結論: 先小量試跑.

### 安全邊界

- 證據: `unslop.py:407-423` 組 `["claude", "-p", ...]`, 有 stream handler 時加 `--permission-mode acceptEdits`; `unslop.py:381` 只有 `run_claude_with_updates` (分析與 skill 產生, `:854`, `:898`) 會帶 stream handler; `unslop.py:996` 檢查 `claude` 是否在 PATH.
- 優勢: 不直接呼叫任何 HTTP API, 沿用本機 Claude Code 的認證.
- 劣勢: `acceptEdits` 讓 Claude 在 cwd 內寫檔不需確認; 在專案 repo 內執行會有誤寫風險 (`推論`).
- 結論: 在 scratchpad 的獨立目錄執行.

### 維護活躍度

- 證據: 2 commits, last push 2026-03-18, 5 open issues + PR (2026-12-03 via GitHub API).
- 優勢: 單檔 1,144 行 Python, 依賴只有 Claude Code (+ visual 模式的 Playwright).
- 劣勢: 無更新.
- 結論: 快照; profile 檔案可直接取用.

## 細節 (Details)

```bash
git clone https://github.com/mshumer/unslop.git && cd unslop
python3 -m venv .venv && source .venv/bin/activate
python3 unslop.py --domain "blog writing" --count 10
pip install playwright && playwright install chromium
python3 unslop.py --domain "startup SaaS landing pages" --type visual --count 20 --concurrency 3
```

- 產出目錄 `./unslop-output/` (`skill.md`, `analysis.md`, `prompts.json`, `samples/`, `screenshots/`, `before-after/`).
- 本機現況: 未安裝; 依 skill 規則只讀未執行.

## 相關參考 (References)

- [unslop (heydamir)](../design/unslop.md) — 同名但無關, 是把 vibecoded UI 改有個性的 design skill
- [impeccable](../design/impeccable.md), [hallmark](../design/hallmark.md), [taste-skill](../design/taste-skill.md) — design 類以人工規則 + 機械偵測處理 UI slop
- [humanizer](humanizer.md), [no-ai-slop](no-ai-slop.md) — 通用人工整理的 writing 規則, 可與本工具產生的 profile 互補
- [soundshuman](soundshuman.md), [slopkit](slopkit.md), [humanizer-skill (Aboudjem)](humanizer-skill.md), [stop-slop](stop-slop.md), [skill-deslop](skill-deslop.md), [anti-ai-slop-writing](anti-ai-slop-writing.md), [anti-slop (elithrar)](anti-slop.md), [Text Anti-Slop Writing Assistant](text-anti-slop-writing-assistant.md)
