# diagram-design

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/cathrynlavery/diagram-design> |
| Type | `skill` (同時以 Claude Code / Codex / Factory / Qoder plugin 發佈) |
| Author / License | Cathryn Lavery (LittleMight) / MIT |
| Stats | 80,243 stars, 5,569 forks, 24 open issues, 23 open PRs, 253 merged PRs, last commit `bba73a8` (2026-12-06), plugin `2.6.194`, 無 GitHub release 與 tag (2026-12-08 via GitHub API) |
| Noted | 2026-12-08 |
| Brief | 給要`發佈`圖表的人: 讓 Agent 依一套 editorial 設計規範手寫單檔 HTML + inline SVG, 涵蓋 54 種圖, 並附幾何檢查 script |

## 摘要 (Summary)

- 它是什麼: 以 `SKILL.md` 為 router, 搭配 73 份 `references/`, 251 個 `assets/` 檔與 11 支 Python script 的繪圖 skill; 圖仍由模型手寫 SVG 座標, 沒有自動排版引擎.
- 最大優勢: 有可執行的檢查迴圈. `self_check.py` 與 `verify_geometry.py` 會指出哪個方塊或箭頭出錯, 並給出要移動幾 px, 再接 PNG 目視步驟; 同目錄另外兩個 skill 都沒有這一層.
- 最大限制: 檢查通過不等於畫面正確. 已知漏判仍開著 (#572, #580), 官方 architecture 範例本身就有標籤壓在箭頭線上; 另外 Antigravity 只載入 `SKILL.md` 本文前 24,000 bytes, 範本起手, 修正迴圈, PNG 目視與匯入匯出步驟都讀不到 (#589).
- 適用: 部落格, 簡報, 提案用的定稿圖, 需要套品牌色, 或把既有 Mermaid / draw.io / Excalidraw / PlantUML 重畫成可發佈版本. 不適用: 跟著 repo 頻繁改版的文件圖 (作者自己建議用 Mermaid), 需要拖拉編輯的白板圖, 超過 9 個節點又不想拆圖的情境.
- 與同類差異: 比 [architecture-diagram.md](architecture-diagram.md) 涵蓋更多圖種 (54 種), 並有品牌設定與機械檢查, 代價是每次載入的 context 大很多; 比 [excalidraw.md](excalidraw.md) 多了驗證能力, 但輸出無法在白板上續編.
- 建議 `採用` (限 Claude Code): MIT, 檢查 script 只用 Python 標準庫, 本機已有 Playwright 套件; 交付前仍要看過 PNG. Antigravity 端 `觀望`, 等 #589 解決.

## 它是什麼 (What is it)

解決的問題: 模型懂內容但缺少版面品味, 產出千篇一律的圓角方塊圖. 作者把取捨寫成規則: 強調色只給 1-2 個元素, 1px 細線, 無陰影, 座標落在 4px grid, 能刪就刪 (`README.md:253-257`, `SKILL.md:35-46`).

| 元件 | 角色 |
| --- | --- |
| `skills/diagram-design/SKILL.md` | 403 行的 router: 風格設定關卡, 選圖表, anti-patterns, 6 條連線規則, 複雜度預算, 交付前檢查 |
| `references/type-*.md` | 每種圖一份版面文法, 選定後才載入 |
| `references/style-guide.md`, `profiles.md`, `onboarding.md` | 色彩與字型 token, 具名品牌 profile, 從網站 / skill / 資料夾擷取品牌 |
| `assets/` | light / dark / full / motion / terminal 範本與各圖種範例 |
| `scripts/self_check.py`, `verify_geometry.py` | 檢查單檔安全性, 無障礙標記, 文字寬度, viewBox, 方塊重疊, 箭頭穿越 |
| `scripts/*_extract.py` (4 支) | 解析 draw.io, Mermaid, Excalidraw, PlantUML, 只取內容後重畫 |
| `scripts/export_{svg,png,pdf}.py` | 匯出; PNG 與 PDF 需要 Playwright |
| `scripts/mcp_server.py` | 選用的 stdio MCP server, 提供 `check` / `render` / `export`; 安裝 skill 不會自動啟動 (`README.md:631`) |

使用流程 (`SKILL.md:17-31`, `:148-152`, `:325-333`):

1. 首次使用時若風格仍是預設值, 先停下來問要不要套品牌.
2. 選圖種並載入對應 reference, 先說明計畫 (圖種, 尺寸, 會刪什麼) 再畫.
3. 複製範本, 改寫 SVG.
4. 跑兩支檢查 script, 依訊息修到沒有 finding.
5. 輸出暫存 PNG 目視, 最多重畫兩次, 最後過交付檢查表.

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 版面正確性的驗證能力 | 兩支檢查 script 給出具體修正量, 另有 PNG 目視步驟 | 標籤撞節點, 標籤壓線, 文字超出 viewBox 會漏判 | 同目錄最強, 仍需人看 PNG |
| 觸發與 context 成本 | description 列出全部圖種, 細節按需載入 | 畫一張架構圖約讀 87-106 KB; 與 `mermaid` skill 觸發詞重疊 | 適合定稿圖, 隨手圖太重 |
| 跨 Agent 可攜性 | 多個 host 有原生 manifest 或安裝說明 | Antigravity 截斷 `SKILL.md`, 缺建圖流程, PNG 目視與匯入匯出 | Claude Code 可用, `agy` 先等 |
| 安全邊界與對外連線 | 檢查與匯入只用標準庫, 無遙測, 匯入內容視為不可信資料 | 輸出預設連 Google Fonts; 問題回報會碰 GitHub, 隱私文件未提 | 風險低, 敏感圖改用 system fonts |
| 繁體中文支援 | 有專節規定字型, 寬度與最小字級 | 中文標籤較佔空間, 已知漏判較容易發生在長標籤 | 可用, 中文圖更要目視 |

### 版面正確性的驗證能力

- 證據:
  - `verify_geometry.py:1-66` 說明檢查範圍: 標籤底板被後畫的節點蓋住, 斜線, 箭頭貼邊, 端點太靠近角落, 箭頭共線, 方塊部分重疊, 箭頭穿過不相關方塊. 每個 finding 附名稱與 px 數.
  - `SKILL.md:331-332` 把檢查與 PNG 目視列為建圖步驟, 並要求至少指出一個缺陷或逐項說明為何不適用; 沒有 Playwright 時必須註明未經目視.
  - Issue [#572](https://github.com/cathrynlavery/diagram-design/issues/572) (open): 沒有方塊墊底的標籤撞進相鄰節點, 兩支檢查都回報通過.
  - Issue [#580](https://github.com/cathrynlavery/diagram-design/issues/580) (open): 文字超出 viewBox 會通過; 沒有箭頭 marker 的連線不檢查 (對應 `verify_geometry.py:444`); 字寬用單一常數 `0.60` (`self_check.py:70`), 也會誤報正常標籤.
  - 官方範例實例: `assets/example-architecture.html:93` 的虛線箭頭在 `y=288`, `:99` 的 `RESP` 標籤底板範圍是 `y=278-290`, 直接蓋住箭頭, 違反 `SKILL.md:231` 的 6-10px 間距規則. 官方截圖 `docs/screenshots/architecture.png` 看得到線段與箭頭被切掉, 同圖的 `Pages · cache` 也與浮水印 `01` 重疊.
  - `docs/adr/0005-label-geometry-is-verified.md` 明說檢查器不評估標籤與線的間距, 該規則只留在檢查表.
- 優勢: 錯誤訊息可直接照做, Agent 不看圖也能修掉一部分問題; repo 有 61 支 `test-*.py` 與 44 支 `verify-*.py` 維護這些規則.
- 劣勢: 檢查以形狀尺寸推測什麼是節點或標籤, 超出假設就漏掉.
- 結論: 把 script 當第一道過濾, PNG 目視才是放行依據.

### 觸發與 context 成本

- 證據:
  - `SKILL.md:3` 的 description 為 1,006 字元 (以 Python 計算), 列出全部圖種; `docs/adr/0004-skill-md-byte-cap-and-trigger-rich-description.md` 記錄這是刻意選擇, 因為刪掉圖種名稱就失去觸發線索.
  - `SKILL.md` 36,119 bytes. 畫架構圖時, 加上 `type-architecture.md` (10,485), `style-guide.md` (20,856), `primitives-core.md` (13,125), `layout-budget.md` (6,028) 共 86,613 bytes; 再讀 `output-spec.md` (19,340) 為 105,953 bytes. 由檔案大小加總, 未實測 token 數.
  - 圖種 reference 大小差異大: `type-flowchart.md` 1,367 bytes, `type-line.md` 43,216 bytes.
- 優勢: 全部 `references/` 約 868 KB, 但只載入選定的部分; `SKILL.md:54-61` 也寫明什麼情況不該畫圖.
- 劣勢: description 沒有中文觸發詞; 與本機 `default:mermaid` 都涵蓋 flowchart, sequence, ER, gantt, 只說「畫一張流程圖」時會選到哪個 `未知`, 未實測.
- 結論: 要定稿圖時指名 `diagram-design`, 文件內嵌圖指名 `mermaid`.

### 跨 Agent 可攜性

- 證據:
  - repo 內有 `.claude-plugin/`, `.codex-plugin/`, `.factory-plugin/`, `.qoder-plugin/`; `README.md:49-232` 另列 Copilot, Cursor, Pi, Kiro, OpenCode 等安裝方式.
  - Issue [#589](https://github.com/cathrynlavery/diagram-design/issues/589) (open, 2026-12-06): Antigravity CLI `1.5.25` 只載入本文前 24,000 bytes. 對 `bba73a8` 自行計算, 本文為 35,030 bytes, 截斷點在 `SKILL.md:299`, 因此 §10 建圖步驟, §11 匯入, §12 輸出規格與 §13 全部讀不到; §9 檢查表裡的兩支檢查指令 (`SKILL.md:294-295`) 在截斷點之前, 仍會載入. 本機 `agy` 正好是 `1.5.25`.
  - Claude Desktop 上傳限 200 個檔案, 需先用 `scripts/build-claude-skill-zip.py` 產生精簡 ZIP (`README.md:76-82`).
- 優勢: 各 host 共用同一份 skill, 沒有分叉版本.
- 劣勢: `SKILL.md` 上限訂在 40,000 bytes (ADR 0004), 高於 Antigravity 的限制; 提案者已有縮到約 23.1 KB 的分支, 維護者尚未回覆是否接受.
- 結論: Claude Code 可直接用; `agy` 上仍看得到檢查指令, 但少了範本起手, 反覆修正與 PNG 目視的流程, 等 #589 解決.

### 安全邊界與對外連線

- 證據:
  - 逐檔掃描 11 支 script 的 import: 只有 `export_png.py` 與 `export_pdf.py` 需要第三方套件 (Playwright); 只有 `report_issue.py` 會執行外部程式 (`gh`).
  - `assets/template.html:7` 載入 Google Fonts; `PRIVACY.md:22` 說明開啟檔案的人會把 IP 與瀏覽器資訊送給 Google. `style-guide.md:104-118` 提供 `system` 字型模式, 不發任何請求.
  - `report_issue.py:406` 在產生草稿時就用標題關鍵字查詢 GitHub issue, 早於使用者同意送出. 真正建立 issue 需要 `--submit`; 「先問使用者」只寫在 `SKILL.md:400`, script 本身不把關, 且設定 `DIAGRAM_DESIGN_AUTO_REPORT=1` 會略過詢問.
  - `PRIVACY.md` 全文未提到這條 GitHub 路徑 (生效日 2026-10-01, 功能在 2026-12-01 的 #569 加入).
  - `onboarding.md` 在連線品牌網站前要求使用者再次確認, 並把抓回的內容當作不可信資料; `SKILL.md:343` 對匯入檔案有同樣規定.
  - Issue [#582](https://github.com/cathrynlavery/diagram-design/issues/582) 回報的 99 筆相依套件 advisory 位於 `.github/ci/` 的 lockfile, 不在安裝的 skill 內.
- 優勢: 沒有 server, 帳號或遙測 (`PRIVACY.md:7`); 回報內容會遮蔽路徑, email, secret 與 IPv4, 圖檔只送檔名.
- 劣勢: 以本機已登入的 `gh` 身分公開發 issue, 標題與描述仍可能帶出專案資訊 (`推論`).
- 結論: 可信任使用; 不要設定 `DIAGRAM_DESIGN_AUTO_REPORT`, 內部架構圖指定 system fonts.

### 繁體中文支援

- 證據: `style-guide.md:147-167` 有 Traditional Chinese 專節: 字型接 `Noto Sans TC` / `PingFang TC`, 標題接 `Noto Serif TC`, 全形字與全形標點一律算 1em, 中文最小 12px, 箭頭標籤改用 12px sans 並把底板加高到 16px. `assets/template.html:7` 的字型連結已含兩套 Noto TC.
- 優勢: 規則具體, 不必自己補字型; 簡體字型則不在預設連結內 (`style-guide.md:167`).
- 劣勢: 中文箭頭標籤底板為 16px 高, 但 `verify_geometry.py:82-85` 只把 8-14px 高的矩形視為標籤底板, 因此中文箭頭標籤被節點蓋住時可能不會被抓到 (`推論`, 由規範與程式常數比對得出, 未實測).
- 結論: 中文圖可用, 箭頭標籤盡量維持英文短詞, 中文標籤逐一目視.

## 細節 (Details)

- 安裝 (Claude Code plugin, 含 slash commands):

  ```text
  /plugin marketplace add cathrynlavery/diagram-design
  /plugin install diagram-design@diagram-design
  ```

- 只裝 skill 本體: `npx skills add cathrynlavery/diagram-design`.
- 複雜度預算 (`SKILL.md:243-255`): 每張圖最多 9 個節點, 12 條箭頭, 2 個強調色元素; 匯入時選 `faithful` 可到 24 個節點.
- 品牌設定: 存在 `~/.diagram-design/profiles/`, 專案以 `.diagram-design` 檔指定. 直接改安裝目錄內的 `style-guide.md` 會在更新時被蓋掉 (`README.md:209`).
- 更新節奏: 2026-11-08 至 2026-12-08 共 104 個 commit, 其中 52 個是自動版號. 沒有 tag 可固定版本, 安全修正只進 `main` 最新 commit (`SECURITY.md:3-7`); 要固定行為就自行記下 commit SHA.
- 規模: `skills/` 6.5 MB, repo checkout 60 MB (含 `.git`).
- 本機現況 (2026-12-08): `~/.claude`, `~/.agents`, `~/.codex`, `~/.gemini` 前 6 層查無此 skill, `~/.diagram-design` 不存在. Python `3.11.14`, Playwright `1.60.0` 與 Chromium 快取已存在; 兩者版本是否相符 `未知`, 未啟動測試.
- 取證方式: `git clone --depth 1` 後只讀, 未執行 repo 內任何程式. 實際產圖品質, token 用量與觸發準確度皆未實測; stars 成長來源 `未知`, 未列入採用理由.

## 相關參考 (References)

- 同目錄筆記: [architecture-diagram.md](architecture-diagram.md) (深色單檔 HTML 架構圖, 只有兩個檔案, 輸出自帶匯出按鈕), [excalidraw.md](excalidraw.md) (可續編的 `.excalidraw` JSON)
- 設計取向對照: 本 skill 把深色底加 cyan / purple 光暈與全面使用 JetBrains Mono 列為 AI slop (`SKILL.md:162-163`), 後者正是 [architecture-diagram.md](architecture-diagram.md) 採用的字型
- [官方網站](https://diagramdesign.dev), [範例 Gallery](https://cathrynlavery.github.io/diagram-design/)
- [CHANGELOG](https://github.com/cathrynlavery/diagram-design/blob/main/CHANGELOG.md), [PRIVACY.md](https://github.com/cathrynlavery/diagram-design/blob/main/PRIVACY.md)
- 待追蹤: [#589 Antigravity 截斷](https://github.com/cathrynlavery/diagram-design/issues/589), [#580 檢查漏判與誤判](https://github.com/cathrynlavery/diagram-design/issues/580), [#572 標籤撞節點](https://github.com/cathrynlavery/diagram-design/issues/572)
