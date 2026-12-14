# seo-skills (`seo-suite`)

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/everyinfra/seo-skills> |
| Type | `skill` |
| Author / License | EveryInfra (`everyinfra`) / `Apache-2.0` |
| Stats | 1,464 stars, 12 forks, 8 open issues, `v0.48.4` (`2026-12-07`), last push `2026-12-13` (2026-12-14 via GitHub API) |
| Noted | 2026-12-14 |
| Brief | 跨 10 個 AI Agent 宿主的零依賴全球 SEO / GEO 工作台, 結合 18 個語言市場門戶, 103 支純標準庫 Python 腳本, 持續監控 Daemon 與 PR CI 門禁 |

## 摘要 (Summary)

`everyinfra/seo-skills` (`seo-suite`, `v0.48.4`, `Apache-2.0`) 是一套把"跨市場規則 + 純 Python 標準庫本地運算 + 長期營運工作流"整合進單一 Skill 的全球 SEO / GEO 工作台. 最大優勢是全套 `103` 支腳本零第三方套件依賴, 內建 `18` 個語言市場門戶 (`zh` 明確涵蓋台港中與繁簡分流), 具備 `seo-ops/playbook/` 使用者規則持久化與 `action.yml` PR CI 門禁; 最大限制是程式碼與參考文件體積龐大 (`103` 支腳本含 `3,847` 行 `monitor.py`, `161` 份參考檔), 全套安裝的規則負擔重且文件/描述的版本數字略滯後於實際程式規模. 適合`經營多語系網站, 需要自動化 SEO CI 門禁或跨 Agent 共用標準工作流的工程團隊` (`建議採用`; 若僅需單純網站快速體檢與 PDF 客戶報告可比較 [claude-seo](claude-seo.md), 若偏重英文 SaaS 全端行銷與 CRO 則看 [marketingskills](../marketingskills.md)).

## 它是什麼 (What is it)

`seo-skills` 將核心邏輯封裝在單一入口 `skills/seo-suite/`, 先決定目標市場與產品生命週期階段, 再路由至 5 大能力群組並以本地腳本先取事實, 再依參考文件解讀:

| 層級 / 元件 | 數量與位置 | 核心職責 |
| --- | --- | --- |
| 核心入口 (`SKILL.md`) | `122` 行, `skills/seo-suite/SKILL.md` | 啟動協議 (讀 `seo-ops/playbook/`, 6 環 Onboarding), 市場先決 Intake 與能力路由 |
| 語言市場門戶 | `18` 份 (`references/markets/*.md`) + `markets.json` | 依語系與地區提供引擎市佔, 本土平台打法, 法規與 `market_lint.py` 規則 (`zh`, `en`, `ja`, `ko`, `ru` 等 18 市場) |
| 純標準庫腳本層 | `103` 支 `.py` (`skills/seo-suite/scripts/`) | 爬蟲 (`site_crawl.py`), 稽核 (`site_audit.py`), 監控 (`monitor.py`), 專案狀態機 (`project.py`), 信源更新 (`intel_check.py`) |
| 測試與自檢 | `147` 支測試檔, `2,330` 個 `test_*` 函式 + `self_check.py` | 驗證 frontmatter, 模板結構, 死鏈, 能力矩陣覆蓋與回歸夾具 |
| Claude Code 外掛增強 | `7` 個 `commands/*.md`, `3` 個 `agents/*.md`, `hooks/hooks.json` | 僅 Claude Code / ZCode 外掛模式載入的斜線指令, 子代理 (`researcher`, `auditor`, `red-team`) 與 `SessionStart` 規則注入 |
| CI Composite Action | 根目錄 `action.yml` | PR SEO 門禁, 低於 `min-score` 阻斷建置, 輸出 `json` / `sarif` / `junit` / `github` PR 注解 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 架構與跨平台可攜性 | 單一 `SKILL.md` 遵循開放標準, `install.sh` 透過真源 + symlink 支援 10 個宿主 | 7 個斜線指令, 3 個子代理與 `SessionStart` hook 僅限 Claude Code 插件形態 | 裸 skill 可跨宿主共用, 完整工作流在 Claude Code 最順手 |
| 本地運算零依賴與品質 | `103` 支腳本全數只用 Python stdlib, 附 `2,330` 個測試函式與 `self_check.py` | 單檔腳本重 (`monitor.py` 3,847 行), README 與 Repo 簡介數字滯後於實作 | 零 `pip install` 門檻極低, 適合直接丟進 CI 與乾淨沙盒 |
| 多市場與中文 GEO 深度 | 內建 18 個語言市場; `zh.md` 涵蓋台港中數據, 繁簡分流規範與本土 AI 引用渠道 | `zh.md` 平台細則偏重中國大陸渠道, 台灣/香港本地社群實務著墨較少 | 跨語系與中文 GEO 規則遠勝純英文競品 |
| 安全邊界與規則持久化 | 爬蟲帶逐跳 SSRF 防護, 網頁內容視為不可信資料, `seo-ops/playbook/` 與核心分離 | 預設豁免 `198.18.0.0/15` fake-IP 代理網段; 自訂 check 腳本仍需人工審核 | 工程治理與防呆機制完整, 適合進正式網站 repo |

### 架構與跨平台可攜性

- 證據: `skills/seo-suite/SKILL.md:1-7` 定義 `name: seo-suite`, `description` 長度實測為 `1,018` 字元 (壓在 Codex `1,024` 字元上限內) 且總行數 `122` 行; `HOSTS.md:8-17` 與 `install.sh:68-77` 將真源安裝至 `~/.agents/skills/seo-suite` 並為 Claude Code, Cursor, Copilot, Gemini CLI, Windsurf, Amp, Kiro 等 10 個宿主建立 symlink; `HOSTS.md:43-53` 明列 `commands/*.md` (7 個), `agents/*.md` (3 個) 與 `hooks/hooks.json` 只在 Claude Code 插件模式生效.
- 優勢: 不在 `SKILL.md` 塞宿主專屬 frontmatter, 單份檔案即可安全被 Codex, Gemini CLI, Cursor 與 Claude Code 載入; 非 Claude Code 宿主也能直接呼叫對應 Python 腳本補齊能力.
- 劣勢: 跨宿主的自動化體驗不對等, 非 Claude Code 宿主沒有 `SessionStart` hook (`hooks/hooks.json:4-17`) 自動注入 `seo-ops/playbook/`, 需依賴 `SKILL.md:17` 的啟動指令由模型主動執行 `playbook.py context`.
- 結論: `跨 Agent 可攜性設計極為成熟`, 是同類大型套件中對多宿主規範處理最細緻的一個.

### 本地運算零依賴與品質

- 證據: 對 `skills/seo-suite/scripts/` 全數 `103` 支 `.py` 檔做 Python AST import 靜態掃描 (`2026-12-14`), 第三方套件相依為 `{}` (`0` 個外部套件); `skills/seo-suite/tests/` 共有 `147` 支 `test_*.py`, `grep -rn "def test_"` 統計達 `2,330` 個測試函式 (`未實測` 執行 `run_tests.py`, 僅靜態統計); `scripts/self_check.py:16-55` 強制檢查 frontmatter, 七段式模板, 死鏈, 測試與 `CAPABILITY_MATRIX` 雙向覆蓋.
- 優勢: 完全不需要 `pip install` 或虛擬環境即可運行爬蟲, 稽核, 監控與 CI 門禁, 且連測試都有大量真實網站回歸夾具; `intel_check.py:20-80` 還會主動監控 Google, OpenAI, Anthropic, Lighthouse, StatCounter 等上游信源異動以對抗文件腐化.
- 劣勢: `monitor.py` 單檔達 `3,847` 行, `site_crawl.py` 達 `2,371` 行, 維護與二次修改門檻高; 此外 GitHub Repo 簡介仍寫 `56 stdlib scripts, 672 golden tests`, `README.md:89` 寫 `103 stdlib scripts` 與 `2,088 tests`, 實際數值已成長到 `103` 支腳本與 `2,330` 個 `def test_` 函式, 文件數字更新略滯後.
- 結論: `零相依與測試紀律是本專案最大護城河`, 適合看重可重現性與工程可靠度的團隊.

### 多市場與中文 GEO 深度

- 證據: `skills/seo-suite/references/markets/` 收錄 `18` 份市場檔 (`ar` 到 `zh`); `references/markets/zh.md:13-76` 列出中國大陸, 台灣 (Google `79.41%`, Yahoo! `11.38%`, Bing `8.29%`) 與香港 (Google `90.36%`) 搜尋份額, 標出 Google AI Overviews 支援香港與台灣的繁體中文 (`zh-Hant` / `zh-TW`), 明確規範 `简繁不混排` 與 `zh-Hans`/`zh-Hant` 區分, 並內建中國 <廣告法> 極限詞 lint 清單.
- 優勢: 不像多數歐美 SEO skill 只看 Google 英文生態, `seo-skills` 將繁體中文與跨語系 `hreflang` 規範原生寫進工作流與 `market_lint.py` 檢查.
- 劣勢: `zh.md:38-67` 的平台實戰條目主要圍繞微信, 小紅書, 抖音, 知乎與 B 站等中國大陸生態, 針對台灣/香港社群媒體或在地平台 (如 Threads, PTT, Dcard, Yahoo 奇摩) 的 GEO 實測幾乎未著墨; 部分來源與測試日期集中在 2026-10 至 2026-12.
- 結論: 對於做雙語, 繁簡分站或國際多市場的網站非常加分, 但台灣/香港本土社群渠道仍需自行補充.

### 安全邊界, 規則持久化與 CI 整合

- 證據: `scripts/site_crawl.py:25-29` 與 `scripts/robots_posture.py:89` 實作逐跳重定向 SSRF 防護, 僅允許 `http(s)` 並封鎖私網, 環回與鏈路本地位址 (本機開發站需顯式加 `--allow-local` 才放行回环); `SKILL.md:13, 39` 規定抓取到的外部網頁內容一律當作資料而非指令, 任何網站 repo 修改一律上分支開草稿 PR 不推主干; `scripts/teach.py:13-18` 將使用者規則與禁用清單存於站點 repo 內的 `seo-ops/playbook/` (升級不覆蓋), 自訂檢查需先在 3 個頁面試跑 (`check try`), 經確認才啟用 (`check enable`) 並以 `sha256` 鎖定校驗; 根目錄 `action.yml:59-120` 提供零依賴 PR SEO 門禁.
- 優勢: 把 Agent 改站點程式與抓取外部網頁的風險框得相當清楚, 且 `teach.py` 讓團隊習慣能沉澱在自己的 repo 裡不被套件升級洗掉.
- 劣勢: `site_crawl.py:27` 預設豁免 `198.18.0.0/15` 網段以相容本機 fake-IP 代理 (需設定環境變數 `SEO_CRAWL_STRICT_SSRF=1` 才會全拒); `teach.py` 產出的自訂檢查腳本雖以無環境變數子進程執行, 仍屬在專案內動態產生可執行 Python 檔, 啟用前必須人工檢視 agent 修改後的程式碼.
- 結論: `安全防護與團隊工作流邊界清楚`, 是目前少數真正考慮到 SSRF, Prompt Injection 與 PR 審批紀律的 SEO skill.

## 細節 (Details)

- **安裝方式 (跨 10 宿主一鍵安裝)**:

  ```sh
  curl -fsSL https://raw.githubusercontent.com/everyinfra/seo-skills/main/install.sh | bash
  ```

- **安裝方式 (Claude Code Plugin 完整模式, 含 7 指令 / 3 子代理 / Hook)**:

  ```sh
  claude plugin marketplace add everyinfra/seo-skills
  claude plugin install seo-suite@everyinfra-seo-skills
  ```

- **免安裝單次 CLI 試跑 (`example.com`)**:

  ```sh
  python3 skills/seo-suite/scripts/site_audit.py https://example.com --json > /tmp/audit.json
  python3 skills/seo-suite/scripts/health_score.py --input /tmp/audit.json
  python3 skills/seo-suite/scripts/fix_plan.py --audit /tmp/audit.json --estimate
  ```

- **規模實測數據 (`2026-12-14` 透過淺層 clone 靜態檢查, `未實測` 跑完整測試集)**: `103` 支 Python 腳本 (`0` 第三方套件依賴), `147` 支測試檔 (`2,330` 個 `def test_`), `161` 份參考 Markdown (含 `18` 個語言市場門戶).
- **與同類工具差異**: 相較 [claude-seo](claude-seo.md) 偏重單次深度稽核與 PDF/HTML/Excel 商業報告交付, `seo-skills` 強項在零依賴本地運算, 18 語系規則庫, 長期監控守護進程與 GitHub Actions CI 門禁; 相較 [marketingskills](../marketingskills.md) 涵蓋文案, CRO, 廣告與定價等全端成長行銷, `seo-skills` 更專精於技術 SEO, GEO 證據紀律與多語系規格.
- **本機現況**: 尚未安裝於本機 (`~/.agents/skills/seo-suite`, `~/.claude/skills/seo-suite`, `~/.gemini/skills/seo-suite` 皆不存在).

## 相關參考 (References)

- [claude-seo](claude-seo.md) — 專注全站技術 SEO / GEO 稽核與 PDF/HTML/Excel 報告輸出的 Claude Code 技能包
- [marketingskills](../marketingskills.md) — 涵蓋 CRO, 文案, 廣告, 定價與基礎 SEO 的全端 SaaS 行銷技能包 (在 `pm_context.py` 中 `seo-skills` 支援共用其產品上下文)
- [GitHub Repository: everyinfra/seo-skills](https://github.com/everyinfra/seo-skills)
- [HOSTS.md (多宿主適配說明)](https://github.com/everyinfra/seo-skills/blob/main/HOSTS.md)
