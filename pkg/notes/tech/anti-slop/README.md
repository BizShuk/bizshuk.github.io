# anti-slop

反 AI slop 的 skill 與工具. 子目錄依`產出類型`分 (`coding/`, `design/`, `writing/`); 本檔另依`輸入來源 (input)`分類, 決定一份內容該交給哪個工具.

## 輸入來源類型 (Input Types)

| Input | 輸入的狀態 | 工具的任務 | 選工具的判準 |
| --- | --- | --- | --- |
| `AI output` | AI 產出, 本身就帶 slop (套話, 公式化結構, 模板視覺, 缺證據的程式碼) | 去除 slop, 優化語氣與設計; 允許較大幅度改寫, 也包含在生成當下就套規則 | pattern 覆蓋廣, 改寫力道足, 有機械驗證 (lint, 分數, 截圖檢查) |
| `Human output` | 人寫且已優化過的成品, 語氣與取捨是作者刻意的 | 守住原稿: AI 協助編修時不引入 slop, 不改平語氣, 不加入未經證實的內容 | 有最小修改, 保留語氣, 禁止捏造, 或只報告不改寫的模式 |

- `適用`: 工具的設計目標涵蓋此 input.
- `有條件`: 只有特定模式或搭配特定設定時可用, 條件寫在依據欄.
- `不適用`: 工具不處理此 input, 或套用後會傷害原稿.

## 工具對照 (Tool Matrix)

### coding

| 工具 | `AI output` | `Human output` | 依據 |
| --- | --- | --- | --- |
| [anti-slop (dmmulroy)](coding/anti-slop.md) | 適用 | 適用 | Oxlint 規則對所有程式碼一視同仁; 對 AI 是擋下缺型別證據的寫法, 對人寫的 codebase 是 CI gate, 防止 agent 的 commit 把 slop 帶進來 |

### design

| 工具 | `AI output` | `Human output` | 依據 |
| --- | --- | --- | --- |
| [hallmark](design/hallmark.md) | 適用 | 有條件 | 主場景是從零建頁 (生成時 gate); description 明訂不對既有設計動手, 人做的頁面只建議用 `/hallmark audit` (只報告) |
| [impeccable](design/impeccable.md) | 適用 | 有條件 | 目標是 AI 生成介面; 人做的頁面用 Rust detector (`impeccable detect`, 確定性規則, 可接 CI) 與 `audit` / `critique` 守門, `bolder` / `distill` 等改寫指令會改動作者的設計 |
| [taste-skill](design/taste-skill.md) | 適用 | 不適用 | 生成新官網並以 Stop hook 擋收尾; 筆記明列不適用既有 design system 的產品 UI |
| [unslop (heydamir)](design/unslop.md) | 適用 | 有條件 | 專改 `vibecoded UI`; 人做的畫面可只跑 audit 不改 ("Audit this screen ... but don't edit yet"), skill 規則也寫明不因"想不一樣"改動已經好的畫面 |

### writing

| 工具 | `AI output` | `Human output` | 依據 |
| --- | --- | --- | --- |
| [no-ai-slop](writing/no-ai-slop.md) | 適用 | 適用 | 預設 minimum effective edit, 保留作者語氣, 禁止新增 claim / example / stat / opinion; `Detect` 模式只標 pattern 不改寫 |
| [anti-slop (elithrar)](writing/anti-slop.md) | 有條件 | 適用 | 定位是輕手編輯者, 有 `What to keep` 與"作者能辯護就保留"判準, 最適合守人寫的稿; 重度 slop 的 AI 稿小幅修改可能改不乾淨 (`推論`) |
| [slopkit](writing/slopkit.md) `slopbeth` | 適用 | 適用 | 鎖定事實 + evidence boundary + `preservation_check.py` 比對改寫前後事實, 兩種 input 都守得住 |
| [slopkit](writing/slopkit.md) `slopgent` | 適用 | 不適用 | 只管 agent 自己的回報與 "done" 宣告, 不處理人寫的文字 |
| [humanizer-skill (Aboudjem)](writing/humanizer-skill.md) | 適用 | 有條件 | 人寫的稿只建議用 `detect` 或分數 gate (`--fail-above`); `rewrite` 會換成 5 種 voice 之一, `Soul Injection` 會加感官細節, 需搭 `compare --check-facts` 擋事實遺失 |
| [soundshuman](writing/soundshuman.md) | 適用 | 有條件 | `sloplint score / scan` 只報告, 可當人寫文件 repo 的 pre-commit / CI gate; `humanize` skill 與 `sloplint fix` 會改寫 |
| [humanizer (blader)](writing/humanizer.md) | 適用 | 不適用 | 目標就是讓 AI 寫的 prose 像作者本人; `v4.0.0` 改為"在空泛處加入具體細節", 套在人寫的稿上有加入未經證實內容的風險 |
| [stop-slop](writing/stop-slop.md) | 適用 | 不適用 | 規則絕對 (刪所有副詞, 每句要人類主詞, 禁 em dash), 無例外與事實保真條款, 會把有個性的文字改平 |
| [skill-deslop](writing/skill-deslop.md) | 適用 | 不適用 | 承襲 stop-slop 的絕對規則且無禁止捏造條款; 人寫的論文只建議拿 `tropes.md` 當 checklist 自查 |
| [anti-ai-slop-writing](writing/anti-ai-slop-writing.md) | 適用 | 不適用 | 生成時約束 ("Activates on any writing task"), 不改寫既有草稿 |
| [text-anti-slop-writing-assistant](writing/text-anti-slop-writing-assistant.md) | 適用 | 不適用 | Pattern Removal 處理 AI 用詞; `personality injection` 會加入觀點, 套在人寫的稿上有污染風險 (`推論`, 來源 repo 404, 僅依頁面描述) |
| [unslop (mshumer)](writing/unslop.md) | 適用 | 不適用 | 輸入是自己模型生成的樣本, 統計出"下次避免什麼"的 profile 供生成時使用; 不處理既有文字 |

## 選用建議 (Recommendation)

- `AI output` 的文字: 先用 [no-ai-slop](writing/no-ai-slop.md); 需要 CI gate 時加 [soundshuman](writing/soundshuman.md) 的 `sloplint`.
- `Human output` 的文字: 用 [anti-slop (elithrar)](writing/anti-slop.md) 或 [no-ai-slop](writing/no-ai-slop.md) 的 `Detect` 模式; 改寫型 skill (`humanizer`, `stop-slop`, `skill-deslop`) 不要套在人寫的稿上.
- `Human output` 的設計與程式碼: 只用報告型或確定性檢查 (`impeccable detect`, `/hallmark audit`, Oxlint), 不用重建型指令.
