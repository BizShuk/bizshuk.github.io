# excalidraw

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/ooiyeefei/ccc/tree/main/skills/excalidraw> (目標檔 `skills/excalidraw/SKILL.md`) |
| Type | `skill` |
| Author / License | ooiyeefei / MIT (`2026-12-07 via GitHub API`) |
| Stats | `ooiyeefei/ccc` 509 stars, 59 forks, 2 open issues, last push `2026-11-12`; `skills/excalidraw` last commit `e58b7fd` (`2026-02-15`); latest release `未知` (GitHub API 回 `404 Not Found`) (`2026-12-07 via GitHub API`) |
| Noted | 2026-12-07 |
| Brief | 純 Markdown 提示詞技能: 讓 Coding Agent 分析程式碼後手寫 `.excalidraw` JSON 架構圖, 並可選用 Playwright MCP + `esm.sh` 匯出 PNG/SVG |

## 摘要 (Summary)

- 它是什麼: `ooiyeefei/ccc` (`ccc-skills`) 內的純文件架構圖技能 (8 個 Markdown 檔, 共 1,631 行, 無任何可執行腳本), 引導 Agent 分析 codebase 後直接輸出 `.excalidraw` JSON, 並可選透過 Playwright MCP 轉出 PNG/SVG.
- 最大優勢: 精準整理了手寫 raw Excalidraw JSON 的關鍵踩坑 (`diamond` 禁用, 雙元素 label, 90 度 elbow 箭頭三屬性, 多箭頭錯開公式), 且可透過 `@excalidraw/utils` 直接匯出圖檔而不必手動上傳 excalidraw.com.
- 最大限制: 沒有真正可執行的檢查腳本與視覺自我驗證迴圈 (Visual QA Loop), 座標與排版全靠模型心算; 匯出步驟綁定 Claude Code Playwright MCP 工具名, 並從公網 `esm.sh` 動態載入套件及在工作目錄起 `python3 -m http.server`.
- 與同類筆記差異: 相較同目錄的 [architecture-diagram.md](architecture-diagram.md) 產出不可再拖拉編輯的單檔深色 HTML/SVG (自帶 `html2canvas`/`jsPDF` 匯出列且零外部 MCP 相依), 本技能產出可在白板工具繼續編修的 `.excalidraw` JSON, 但需額外透過 Playwright MCP + `esm.sh` + 本機 HTTP server 轉出 PNG/SVG.
- 建議 `觀望`: 建議僅取用其 `.excalidraw` JSON 與箭頭計算規則作為參考規範, 暫不直接整包採用; 因缺乏確定性驗證與視覺覆核, 匯出管線耦合特定 MCP 且有 CDN/本機 server 安全疑慮, 加以該技能已近 10 個月未更新, 宜先與 [architecture-diagram.md](architecture-diagram.md) 比較後再決定導入或改寫.

## 它是什麼 (What is it)

解決的問題: LLM 直接生成 `.excalidraw` JSON 時常出現標籤消失 (誤用 JS API 的 `label` 屬性), 菱形連線錯位 (`diamond` 圓角偏移), 箭頭變曲線或懸空未貼邊等問題. 本技能透過 `SKILL.md` 與 6 份 `references/*.md` 把這些格式限制與佈局模板寫進指令中.

| 檔案 | 角色 | 行數 |
| --- | --- | --- |
| `skills/excalidraw/SKILL.md` | 主入口: frontmatter, 4 條核心硬規則, 7 步工作流, 預設色票與檢查清單 | 279 |
| `skills/excalidraw/README.md` | 安裝指令 (`ccc-skills@ccc`), 功能摘要與輸出目錄說明 | 76 |
| `skills/excalidraw/references/json-format.md` | Excalidraw JSON 外殼, 禁用 `diamond` 理由, `boundElements` + `containerId` 雙元素規範 | 210 |
| `skills/excalidraw/references/arrows.md` | 90 度 elbow 屬性, 邊緣公式, 演算法偽代碼, 多箭頭錯開公式, 綁定與標籤定位 | 288 |
| `skills/excalidraw/references/colors.md` | 預設, AWS, Azure, GCP, Kubernetes 色票表與圖型建議 | 91 |
| `skills/excalidraw/references/examples.md` | 完整 3-Tier JSON 範例, 垂直/水平/Hub-and-Spoke 座標模板與元件數量上限建議 | 381 |
| `skills/excalidraw/references/validation.md` | Pre-flight 檢查演算法偽代碼, Checklist 與常見錯誤修正表 | 182 |
| `skills/excalidraw/references/export.md` | 透過 `python3 -m http.server` + Playwright MCP + `esm.sh` 匯出 SVG/PNG 流程 | 124 |

使用方式 (7 步流程): `Glob`/`Grep`/`Read` 分析專案元件 (`SKILL.md:108-123`) -> 套用網格佈局 (`SKILL.md:125-139`) -> 產出形狀與文字元素 (`SKILL.md:141-149`) -> 計算邊緣與 elbow 箭頭 (`SKILL.md:151-159`) -> 選加虛線群組 (`SKILL.md:161-165`) -> 依 `validation.md` 心算檢查並寫檔 (`SKILL.md:167-171`) -> 詢問使用者後透過 Playwright MCP 匯出 PNG/SVG (`SKILL.md:173-181`).

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 觸發準確度 | 明確鎖定 `.excalidraw` 生成與轉 PNG/SVG, frontmatter 乾淨 | `architecture diagrams` 與同類繪圖 skill 重疊, 無中文觸發詞與 slash command | 指定 `.excalidraw` 時準確, 並存同類 skill 時需點名 |
| 輸出與渲染管線 | 精準避開 raw JSON 常見格式坑, 可直出官方同款 SVG/PNG | 無執行期驗證腳本與視覺 QA 迴圈, `validation.md` 與箭頭錯開規則有矛盾 | 規範文件有價值, 自動化可靠性受限於模型算數 |
| 相依套件與安全邊界 | 產 `.excalidraw` 零腳本, 零網路, 零憑證; 匯出釘住 `@excalidraw/utils@0.1.2` | 匯出依賴公網 `esm.sh` 無 SRI, 且在工作目錄開 `0.0.0.0:8765` HTTP server | 純產 JSON 很安全, 匯出流程需先收緊邊界 |
| 跨 Agent 可攜性與維護活躍度 | `MIT` 授權且採標準 `SKILL.md` + `references/`, 知識可整份移植 | 匯出耦合 Claude Code Playwright MCP 工具名, 技能本體已近 10 個月未更新 | 適合移植為參考文件, 不宜原樣跑跨 Agent 自動化 |

### 觸發準確度

- 證據: `skills/excalidraw/SKILL.md:1-4` frontmatter 僅含 `name: excalidraw` 與 `description`, 涵蓋 `create architecture diagrams`, `system diagrams`, `visualize codebase structure`, `generate excalidraw files`, `export excalidraw diagrams to PNG or SVG`, `convert .excalidraw files to image formats`. `SKILL.md:14-19` 與 `README.md:218-223` 僅提供英文範例提示語. `.claude-plugin/marketplace.json:47-66` 顯示 `ccc-skills` 僅註冊 `./skills/excalidraw` 技能目錄, 未像 `streak` 另外提供 `./commands/*.md` slash command.
- 優勢: 當需求明確提到 `excalidraw` 或 `.excalidraw` 轉圖檔時訊號很強; frontmatter 無平台專有欄位 (`effort`, `context` 等), 不易在跨工具載入時被拒 (`推論`).
- 劣勢: `create architecture diagrams` 與 `system diagrams` 範圍較寬, 若本機同時安裝其他架構圖 skill 且使用者未指名格式, 容易產生觸發競爭 (`推論`, 未實測); 完全未收錄繁體中文/中文觸發詞 (如 "架構圖", "系統架構").
- 結論: 單獨針對 `.excalidraw` 工作流時可用, 與同類圖表 skill 共存時建議明確以名稱喚起.

### 輸出與渲染管線

- 證據:
  - 格式防呆: `SKILL.md:34-89` 與 `references/json-format.md:35-145` 明定 4 項關鍵修正: 禁用 `type: "diamond"` (改以珊瑚色 `#ffa8a8`/`#c92a2a` 與橘色 `#ffd8a8`/`#e8590c` 矩形區分); 標籤必拆形狀 `boundElements` + 獨立 `text` (`containerId`), 禁用 `label` 屬性; elbow 箭頭必設 `roughness: 0`, `roundness: null`, `elbowed: true`; 箭頭起訖點須落在邊緣公式座標.
  - 驗證與迴圈缺失: `references/validation.md:12-70` 僅為偽代碼 (`FUNCTION validateDiagram`), 無任何 `.py` / `.mjs` / `.sh` 驗證腳本; `SKILL.md:173-181` 與 `references/export.md:10-106` 在匯出 SVG/PNG 後直接結束與清理, 未要求模型 `Read` 匯出圖檔做視覺檢查 (Visual QA Loop), 僅在 `export.md:114` 假設產出與 excalidraw.com 一致.
  - 規格瑕疵: `references/validation.md:58-69` 的 `findShapeNear` 只比對四邊中點 (預設 `tolerance=15`), 但 `references/arrows.md:154-178` 要求多條箭頭沿邊寬 `20%-80%` 錯開 (在寬 `200px` 元件上偏離中點達 `60px`), 依偽代碼判讀兩者相互衝突 (`推論`); `references/export.md:39,65` 直接以 JS template literal `` const excalidrawJson = `EXCALIDRAW_JSON_HERE`; `` 內嵌 JSON, 若標籤含反引號或 `${...}` 將破壞語法 (`推論`).
  - 規模上限: `references/examples.md:365-376` 建議單圖超過 50 個元素就拆檔 (`未實測` 模型一次生成 25-50 個元素與對應 `x`/`y`/`width`/`height`/`baseline` 的真實錯誤率, `未知`).
- 優勢: 深入且準確地整理了 raw `.excalidraw` JSON 與前端編輯器行為的落差, 並支援透過 `@excalidraw/utils` 本地瀏覽器無頭渲染成向量 SVG 與 PNG, 不必使用者手動匯入官網.
- 劣勢: 整個 "佈局 -> 算座標 -> 驗證" 流程全部停留在 prompt 層級, 缺乏確定性幾何檢查與 "生圖 -> 看圖 -> 修正" 視覺迴圈, 複雜系統圖容易發生文字超出框線或線段遮擋 (`推論`).
- 結論: `references/json-format.md` 與 `references/arrows.md` 是極佳的規格參考, 但整體產出品質仍取決於模型單次空間推算能力.

### 相依套件與安全邊界

- 證據:
  - 程式碼與憑證: `skills/excalidraw/` 共 8 個 `.md` 檔, 無任何可執行 script 或憑證需求; `SKILL.md` 未宣告 `allowed-tools`, 流程中指示使用 `Glob`, `Grep`, `Read` (`SKILL.md:120-123`) 與 `Write` (`references/export.md:57`).
  - 匯出相依與外部呼叫: `references/export.md:5-8,16-24,42,68,90-106` 需 `Python 3`, Bash (`base64 -d`, `kill`), 以及 Playwright MCP (`browser_navigate`, `browser_run_code`, `browser_close`). 瀏覽器內透過 `await import('https://esm.sh/@excalidraw/utils@0.1.2')` 從公網 CDN 動態載入程式碼 (`export.md:121` 註明 `esm.sh CDN must be reachable`).
  - 本機 HTTP 服務風險: `references/export.md:17,105` 在當前目錄執行 `python3 -m http.server 8765 &` 並在最後 `kill $SERVER_PID`; 該指令未帶 `--bind 127.0.0.1` 也未切換至空目錄 (`推論`: 若中途出錯未清理 PID, 會以 `0.0.0.0:8765` 持續對同網段暴露工作目錄內的程式碼與敏感檔).
- 優勢: 只產 `.excalidraw` 時完全離線, 無任何腳本執行面或密鑰暴露風險; 匯出路徑有釘住套件版本 `0.1.2`.
- 劣勢: 匯出步驟須連外網下載 `esm.sh` 模組且無 Subresource Integrity (SRI) 校驗; 在 repo 根目錄直接起 `0.0.0.0` HTTP server 只為了湊 HTTP origin 的作法過於粗糙.
- 結論: 純 JSON 生成可安心使用; 若要跑 PNG/SVG 匯出, 應改為本機安裝 `@excalidraw/utils` 或 `--bind 127.0.0.1 --directory <empty_dir>` 後才啟用.

### 跨 Agent 可攜性與維護活躍度

- 證據:
  - 跨 Agent 相容性: 透過 `.claude-plugin/marketplace.json:43-58` 以 Claude Code plugin (`ccc-skills`) 形式分發; `SKILL.md:21,120-123` 使用 Claude Code 專屬工具與敘述 (`Claude Code will`, `Glob`, `Grep`, `Read`); `SKILL.md:179` 與 `references/export.md:7` 硬性指定 Playwright MCP 工具名稱 `browser_navigate`, `browser_run_code`, `browser_close`. 反觀本機 Antigravity 環境設定的是 `playwright-cli` skill 而非這三個 MCP tool, Codex 亦未必掛載同名 Playwright MCP (`推論`).
  - 維護紀錄: `gh api` 查詢顯示母 repo `ooiyeefei/ccc` 截至 `2026-12-07` 有 509 stars 且最近一次 push 為 `2026-11-12`, 但 `skills/excalidraw/` 的 8 筆 commit 集中在 `2025-12-10` 至 `2025-12-15` (7 筆) 與 `2026-02-15` (`e58b7fd`, 新增 Playwright 匯出), 之後已近 10 個月無任何更新.
  - 相關動向與品管: repo 沒有建立 GitHub Release (`404 Not Found`), `skills/excalidraw/` 內無自動化測試 (對照同 repo `skills/scribe/tests/` 已有測試); open issue `#21` (`2026-10-16`) 顯示作者後來在 `htmldrop` 外部 CLI 實作了新版 Excalidraw 編輯與 local stdio MCP 預覽 SVG 工作流, 並未回補至 `skills/excalidraw/`.
- 優勢: `MIT` 授權寬鬆, 且結構在 `3117fd2` 重構後已符合 progressive disclosure (`SKILL.md` 279 行 + `references/`), 易於閱讀與改寫移植.
- 劣勢: 匯出段高度耦合 Claude Code + Playwright MCP; 技能本身長期停更且缺版本標籤與測試, 日後與新版 Excalidraw schema 或 `@excalidraw/utils` 相容性存在漂移風險 (`推論`).
- 結論: 適合當作領域知識庫移植, 若要跨 Claude Code / Codex / Antigravity 長期維運則需自行接手維護與替換匯出層.

## 細節 (Details)

- 安裝 (Claude Code plugin):

  ```bash
  /plugin marketplace add ooiyeefei/ccc
  /plugin install ccc-skills@ccc
  ```

- 規模統計 (2026-12-07 檢視 clone HEAD `ae02ad0`): `skills/excalidraw/` 共 8 個 `.md` 檔, 合計 `1,631` 行 (`SKILL.md` 279 行 + `README.md` 76 行 + `references/` 6 檔 1,276 行), 0 個 script 檔.
- 匯出前置需求 (選用 PNG/SVG 時): `Python 3`, 可連通 `https://esm.sh/@excalidraw/utils@0.1.2` 的網路環境, 以及已設定 Playwright MCP (`browser_navigate`, `browser_run_code`, `browser_close`).
- 本機現況 (`2026-12-07`): `~/.claude`, `~/.agents`, `~/.codex`, `~/.gemini` 皆查無 `excalidraw` 相關 skill 檔 (尚未安裝); 本機具備 `Python 3.11.14`, 瀏覽器自動化目前採 `playwright-cli` skill.
- 取證方式: 以 `gh api` 查詢 repo metadata, release 與 commit 歷史, 並 `git clone --depth 1` 至 `/tmp/eb-ccc` 只讀檢視 (未執行任何下載程式, 檢視後已清除 `/tmp/eb-ccc`). 實際生成圖檔品質與觸發衝突屬 `未實測`.

## 相關參考 (References)

- 同目錄相關筆記: [architecture-diagram.md](architecture-diagram.md) (單檔深色 HTML + 內嵌 SVG 簡報架構圖技能, 零 script/MCP 相依)
- 同目錄相關筆記: [diagram-design.md](diagram-design.md) (54 種單檔 HTML/SVG 定稿圖, 附幾何檢查 script, 可匯入 `.excalidraw` 重畫)
- 上游技能定義: [ooiyeefei/ccc - skills/excalidraw/SKILL.md](https://github.com/ooiyeefei/ccc/blob/main/skills/excalidraw/SKILL.md)
- 上游儲存庫與外掛清單: [ooiyeefei/ccc](https://github.com/ooiyeefei/ccc), [.claude-plugin/marketplace.json](https://github.com/ooiyeefei/ccc/blob/main/.claude-plugin/marketplace.json)
- 相關動態參考: [ooiyeefei/ccc Issue #21 (Update HTML Drop skill for history, Excalidraw and MCP)](https://github.com/ooiyeefei/ccc/issues/21)
