# Slopkit (`ehmo/slopkit`)

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/ehmo/slopkit> |
| Type | `skill` x2 (`slopbeth` 改寫要交付的文字, `slopgent` 規範 agent 自己的回覆) + Node installer (`bin/slopkit.js`) + Python / PowerShell 驗證 script |
| Author / License | ehmo / MIT |
| Stats | 117 stars, 9 forks, 0 open issues, 1 commit (歷史已壓平), last push 2026-07-22, 無 GitHub release, `version: 1.4.1` (`skills/slopbeth/SKILL.md:3`) (2026-12-03 via GitHub API) |
| Noted | 2026-12-03 |
| Brief | 把 agent 產生的兩種文字分開處理: 交付物 (README, postmortem, release note) 用 `slopbeth` 去 slop 且不掉事實; agent 對使用者的回報用 `slopgent` 保持"實際跑了什麼"的誠實與 action-first |

## 摘要 (Summary)

- `slopkit` 是這批 writing skill 中唯一處理`agent 自己的回覆`的套件: `slopgent` 讓 "Fixed the auth bug, everything should work now" 這類回報改成"改了哪一行, 沒跑哪些測試, 下一步指令".
- 最大優勢是`證據與保真工具`: `slopbeth` 附 35 支 script (Python + PowerShell 雙版), 包含 `preservation_check.py` (改寫前後事實比對), `orwell_lint.py`, `cadence_score.py`; hard rules 禁止把空泛效益改寫成具體但無來源的 claim.
- 最大限制是`社群驗證薄`: 117 stars, 單一 commit, benchmark 由作者自建語料與小型盲評 panel 打分, README 自承"不是通用優勢的證明".
- 與 [humanizer](humanizer.md) 的差異: 事實邊界更嚴 (evidence-bound mode), 並提供可重跑的檢查 script; 與 [no-ai-slop](no-ai-slop.md) 相比更重 (多 runtime 依賴).
- 建議 `觀望`: `slopgent` 的概念 (誠實回報驗證範圍) 與本 workspace 的 `verification-before-completion` 方向一致, 值得試讀; 安裝前留意 `install-plugin codex` 會刪除同名舊目錄.

## 它是什麼 (What is it)

| | `slopbeth` | `slopgent` |
| --- | --- | --- |
| 管轄 | 要編輯或發布的文字 | agent 的狀態回報, 解釋, "done" 宣告 |
| 啟用 | 一般 skill 觸發 (`description` 含 AI slop, humanizing, detector-facing validation) | `disable-model-invocation: true`, 需手動開, 說 "stop slopgent" 才關 |
| Runtime | Node + Python, 另有 PowerShell 7 版 | Python (memory helper 用 Node) |
| 規模 | `SKILL.md` 67 行 + 5 份 references + 35 支 script + benchmarks | `SKILL.md` 103 行 + benchmarks/judge |

`slopbeth` 流程 (`skills/slopbeth/SKILL.md:11-23`): 分類任務 -> 分開 brief 與 artifact (不要把"這篇不要變成說教"這種指示印進輸出) -> 鎖定事實 (名稱, 數字, 日期, URL, 引文) -> 設定 evidence boundary -> 以 cluster 而非單字診斷 -> 依序改寫 (Orwell 六規則當預設) -> 有檔案時跑 script 驗證 -> 先輸出改寫.

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 改寫品質與事實保真 | evidence-bound mode, `preservation_check.py` | 規則多, 依賴模型讀對 references | 同類最嚴 |
| 可驗證性 | 35 支 script, 自建 88-case 語料與 judge rows | benchmark 為作者自辦, 樣本小 | 可重跑但非獨立評測 |
| 安全邊界 | script 無網路呼叫 | installer 寫入多個 agent 目錄並 `rm -rf` 同名舊安裝 | 用前讀 installer |
| 維護活躍度 | 版本號 1.4.1, CI workflow 存在 | 1 commit, 2026-07-22 後無 push | 低 |

### 改寫品質與事實保真

- 證據: `skills/slopbeth/SKILL.md:16` evidence-bound mode ("faster decisions", "better alignment" 等空泛效益要變成 proof gap 或提問); Hard rules 禁止加入無來源的 owner, 日期, metric, 流程承諾, 以及 "auditable", "secure" 等品質標籤; "Over-editing already strong human text is a failure".
- 優勢: 明確點出"brief 與 artifact 混在一起"這種實務常見錯誤 (把指示句印進成品).
- 劣勢: 5 份 references 依任務載入, 選錯就漏規則 (`推論`).
- 結論: 對事實敏感的文件 (postmortem, release note) 最合適.

### 可驗證性

- 證據: `skills/slopbeth/scripts/` 35 個檔案 (例如 `deslop_lint.py`, `orwell_lint.py`, `preservation_check.py`, `density_report.py`, `semantic_drift.py`); README benchmark: slopbeth 99/100, [humanizer](humanizer.md) 84, [skill-deslop](skill-deslop.md) 72, [stop-slop](stop-slop.md) 68, [anti-ai-slop-writing](anti-ai-slop-writing.md) 65; slopgent 4.96/5 vs baseline 1.11.
- 優勢: script 輸出 JSON, 可接 CI; SKILL 明說 "The scripts report signals. They do not decide."
- 劣勢: README `[!WARNING]` 自承語料為建構案例, panel 小; `[!NOTE]` 自承 slopgent 對其他誠實型系統的領先 0.28 未達預先登記的 0.30 門檻.
- 結論: benchmark 只能當作者自評; script 本身可重用.

### 安全邊界

- 證據: `grep` 全部 `.py` / `.js` 只有 `bin/slopkit.js` 與 `install_smoke.py` 使用 `child_process` / `subprocess`, 無 `urllib` / `requests` / `fetch`; `bin/slopkit.js:436-442` 在 `install-plugin codex` 時 `fs.rmSync` 刪除 `~/.agents/skills/<skill>` 與 `~/.codex/skills/<skill>`; `bin/slopkit.js:407` 改寫 `~/.agents/plugins/marketplace.json`.
- 優勢: 驗證 script 不連網.
- 劣勢: installer 會動多個 agent 家目錄設定 (Codex, Claude Code, Hermes, OpenClaw, OpenCode, Pi); 刪除範圍只限 `slopbeth` / `slopgent` 同名目錄.
- 結論: 偏好手動複製 `skills/slopbeth` 或 `skills/slopgent`.

### 維護活躍度

- 證據: 1 commit, last push 2026-07-22, 0 open issues, 117 stars (2026-12-03 via GitHub API); `.github/workflows/` 有 CI.
- 優勢: 有 CONTRIBUTING 與 Discord.
- 劣勢: 單一壓平 commit, 看不到演進歷史.
- 結論: 小眾, 需自行承接.

## 細節 (Details)

```bash
npx github:ehmo/slopkit install            # 偵測已存在的 agent 目錄並安裝兩個 skill
npx github:ehmo/slopkit install-plugin claude
# 或 Claude Code marketplace
/plugin marketplace add ehmo/slopkit
/plugin install slopbeth@slopkit
```

- `plugins/` 是 `skills/` 的 plugin 版複本.
- 語言: 規則與 script 皆以英文為對象.
- 本機現況: 未安裝 (2026-12-03 `ls` 確認); 依 skill 規則只讀未執行任何 script.

## 相關參考 (References)

- [humanizer](humanizer.md) — benchmark 中的主要對手
- [no-ai-slop](no-ai-slop.md) — 同樣強調保留語氣, 但純 prompt
- [soundshuman](soundshuman.md), [humanizer-skill (Aboudjem)](humanizer-skill.md) — 另外兩個帶 CLI 的 writing skill
- [stop-slop](stop-slop.md), [skill-deslop](skill-deslop.md), [anti-ai-slop-writing](anti-ai-slop-writing.md), [anti-slop (elithrar)](anti-slop.md), [unslop (mshumer)](unslop.md), [Text Anti-Slop Writing Assistant](text-anti-slop-writing-assistant.md)
- [slopbeth BENCHMARKS.md](https://github.com/ehmo/slopkit/blob/main/skills/slopbeth/BENCHMARKS.md)
