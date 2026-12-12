# architecture-diagram

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/Cocoon-AI/architecture-diagram-generator/blob/main/architecture-diagram/SKILL.md> |
| Type | `skill` |
| Author / License | Cocoon AI (`hello@cocoon-ai.com`) / MIT |
| Stats | 7,694 stars, 589 forks, last push 2026-05-13, latest release `1.1` (2026-05-09) (2026-12-07 via GitHub API) |
| Noted | 2026-12-07 |
| Brief | 給 AI Agent 的深色系架構圖產生器 skill: 依固定色彩與排版規範產出含內嵌 SVG 與 PNG/PDF 匯出列的可獨立開啟 HTML 檔 |

## 摘要 (Summary)

- 它是什麼: 由 `SKILL.md` (177 行) 與 `resources/template.html` (434 行) 構成的純文件 skill, 沒有任何 script 或 MCP 相依, 引導模型手寫內嵌 SVG 產出深色系單檔 HTML 架構圖.
- 最大優勢: 視覺設計系統具體 (7 種語意配色, `#020617` 格線背景, 遮罩箭頭圖層與間距規則), 且產出檔內建 `⋯` 匯出工具列 (Copy / PNG / PDF, 並以 SRI hash 鎖定 CDN script), 零本機安裝即可分享給任何人用瀏覽器檢視.
- 最大限制: 沒有程式碼解析流程或自動化排版引擎, 元件座標與連線全靠模型手算 SVG, 也缺少 headless browser 截圖與重疊檢查機制; `resources/template.html` 本身的範例還違反 `SKILL.md` 規範 (Legend 放在 Region 邊界內, 箭頭畫在方塊之後且缺遮罩底框).
- 適用與不適用情境: 適合快速產出對外簡報, 文件展示或提案用的高對比 HTML/SVG 架構圖; 不適合需要後續在白板工具二次拖拉編輯, 或期待自動從大型 codebase 精確反向解析拓樸的情境.
- 與同類筆記差異: 相較同目錄的 [excalidraw.md](excalidraw.md) 輸出可再編修的 `.excalidraw` JSON 並依賴 Playwright MCP + `esm.sh` 匯出圖片, 本技能輸出定稿展示導向的單檔 HTML/SVG 並內建免裝環境的 Copy/PNG/PDF 匯出列, 且明確列出 codebase 分析流程較簡略.
- 建議 `採用`: 零執行風險, MIT 授權且產出視覺完整度高, 適合納入 `skill` 庫作為 "簡報級單檔 HTML 架構圖" 專用選項; 實際產圖後建議在瀏覽器目視檢查座標重疊再交付.

## 它是什麼 (What is it)

解決的問題: LLM 直接畫架構圖時常產出配色混亂, 箭頭穿過文字, 缺少匯出按鈕或無法直接分享的圖表. 本 skill 提供一套固定暗色設計規範與 HTML 範本, 讓 Agent 輸出可直接在瀏覽器開啟與匯出 PNG/PDF 的單檔文件.

| 元件 | 角色 |
| --- | --- |
| `architecture-diagram/SKILL.md` | YAML frontmatter (`name`, `description`) 與設計規範: 7 種元件語意色盤, JetBrains Mono 字體, SVG 圖層遮罩, 40px 垂直間距, Legend 外置規則與匯出列規格 |
| `architecture-diagram/resources/template.html` | 基礎 HTML 範本: `#020617` 深色 CSS, 預設 `viewBox="0 0 1000 680"` SVG, 3 張摘要卡片 (`cards`), footer 與 `html2canvas` / `jsPDF` 匯出 script |
| `architecture-diagram.zip` | 供 Claude.ai 上傳的打包檔, 與 `architecture-diagram/` 內容完全一致 (`diff` 驗證無差異) |
| `examples/*.html` & `examples/images/*.png` | 3 份參考成果 (`aws-serverless`, `microservices`, `web-app`) 與截圖, 僅供展示與對照 |

使用方式: 使用者提供系統架構文字描述 (或先請其他工具摘要 codebase 後貼入) -> Agent 讀取 `SKILL.md` 與 `resources/template.html` -> 依需求調整 SVG `viewBox`, 元件 `<rect>`/`<text>`, 連線 `<line>`/`<path>`, 3 張摘要卡片與 footer -> 寫出單一 `.html` 檔供瀏覽器開啟.

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 觸發準確度 | `description` 181 字元符合 Claude 200 字元規範, 涵蓋 5 個明確圖表領域 | 無中文觸發詞, 僅 `description` 單一欄位且未區分 "可編輯草圖" 與 "單檔 HTML 簡報圖" | 英文語境觸發精準, 多個畫圖 skill 並存時建議手動指定 |
| 輸出與架構解析能力 | 色盤, 間距, 圖層遮罩與匯出工具列規格明確, 3 份 `examples/` 視覺一致度高 | 無 codebase 解析步驟, 全靠 LLM 手算 SVG 座標且無視覺迴圈檢核; `template.html` 與 `SKILL.md` 有 2 處規則矛盾 | 擅長視覺定稿輸出, 複雜拓樸的座標正確性仰賴人工覆核 |
| 相依套件與安全邊界 | skill 本體無 script, 無外部 API 呼叫與工具權限宣告; 產出檔 CDN script 皆附 SRI hash | 產出 HTML 依賴 3 個外部網路資源 (Google Fonts 與 jsdelivr); 離線環境下 Copy/PNG/PDF 與字型失效 | 本機安全風險極低, 內網/完全離線分享前須知匯出限制 |
| 跨 Agent 可攜性與維護活躍度 | 標準 `SKILL.md` + `resources/` 結構, MIT 授權, 7,694 stars, v1.1 已對齊 Claude 官方規範 | 無 `plugin.json` 或 `npx skills` 設定; 2026-05-13 後無新 commit, repo 未見維護動態約 7 個月 | 可直接複製資料夾至主流 Agent 使用, 短期無須擔心規格過時 |

### 觸發準確度

- 證據: `architecture-diagram/SKILL.md:1-4` frontmatter 僅含 `name: architecture-diagram` 與 `description` (`Create polished dark-themed architecture diagrams as self-contained HTML+SVG files. Use when the user asks for system, infrastructure, cloud, security, or network topology diagrams.`, 以 Python `len()` 實測 181 字元). GitHub Release `1.1` 說明已刻意將 `description` 壓縮至 200 字元內以符合 Anthropic 規範.
- 優勢: 觸發語境明確鎖定 `system`, `infrastructure`, `cloud`, `security`, `network topology` 5 類架構圖, 且點明輸出格式為 `HTML+SVG`, 不易在一般程式碼開發或流程圖 (`process-flow`) 時誤觸.
- 劣勢: `SKILL.md` 沒有列出繁體中文觸發關鍵字, 也未標明與草圖白板類 skill 的適用邊界; 若本機同時安裝多種畫圖 skill, 使用者僅說 "畫一張系統架構圖" 時路由結果屬 `推論`, 未實測.
- 結論: 英文環境觸發範圍精準, 與同類 diagram skill 並存時建議在 prompt 中指名輸出 `HTML` 或直接呼叫 skill 名稱.

### 輸出與架構解析能力

- 證據:
  - 生成機制: 不使用 Mermaid, D2, draw.io 或 Excalidraw, 而是由模型直接修改 `resources/template.html` (`SKILL.md:159-168`) 產出 inline SVG + embedded CSS (`SKILL.md:170-175`).
  - 視覺規範: `SKILL.md:14-35` 定義 7 類語意色彩 (Frontend cyan `#22d3ee`, Backend emerald `#34d399`, Database violet `#a78bfa`, AWS/Cloud amber `#fbbf24`, Security rose `#fb7185`, Message Bus orange `#fb923c`, External/Generic slate `#94a3b8`) 與字級 (12px/9px/8px/7px).
  - 防遮蔽與排版規則: `SKILL.md:59-67` 要求箭頭先於元件繪製並以不透明底框 `fill="#0f172a"` 遮罩半透明元件背後的連線; `SKILL.md:77-111` 規定元件標準高度 60px, 垂直最小間距 40px, 並將 `Legend` 置於所有邊界框下方至少 20px.
  - 範本矛盾點: `template.html:281-298` 把箭頭畫在元件 (`template.html:223-274`) 之後且未放 `#0f172a` 底框; `template.html:303-325` 將 `Legend` (`y=70..186`) 放在 `AWS Region` 邊界 (`y=40, height=620`, `template.html:233`) 內部, 與 `SKILL.md:97-111` 衝突. 不過 `examples/*.html` 3 份成品皆有正確套用 `#0f172a` 底框並將 `Legend` 放在邊界外 (`examples/microservices.html:102-135, 211`).
  - 架構解析與驗證缺口: `SKILL.md:1-177` 全文無 codebase 掃描或檔案讀取步驟 (實際解析依賴使用者先照 `README.md:33-41` 請 AI 整理文字描述再輸入); 全 repo 亦無 Playwright / 截圖比對 / 座標重疊檢查 script (`find` 結果僅見 `SKILL.md` 與 `template.html`).
- 優勢: 相較純文字 Mermaid, 本 skill 對視覺層次, 配色對比與卡片摘要有極強約束力, 且明確警告 `html2canvas` 處理 `<foreignObject>` 不穩定而限定只用標準 `<svg>` 圖元與 `<text>` (`SKILL.md:134`).
- 劣勢: 複雜系統 (例如超過 15 個節點或跨多區網格) 需要模型自行計算大量 SVG `x`/`y` 座標, 因缺乏自動化排版演算法與瀏覽器渲染後檢核 (visual verification gate), 模型一次產出仍可能發生標籤裁切或斜線穿過文字 (`推論`, 未實測).
- 結論: 視覺呈現與簡報感突出, 但本質是 "文字轉精緻排版 SVG" 而非 "程式碼架構分析工具", 複雜架構產出後需人工開啟瀏覽器確認版面.

### 相依套件與安全邊界

- 證據:
  - 檔案組成: `architecture-diagram/` 僅有 `SKILL.md` 與 `resources/template.html` 兩個靜態文字檔, 無 `scripts/`, 無可執行檔, frontmatter 無 `allowed-tools` 或權限要求 (`SKILL.md:1-4`).
  - 外部連線與 SRI: `template.html:7-9` 載入 `fonts.googleapis.com` (JetBrains Mono) 與兩支 `cdn.jsdelivr.net` 函式庫 (`html2canvas@1.4.1`, `jspdf@2.5.2`), 兩支 JS 皆固定版號並附 `integrity="sha384-..."` 與 `crossorigin="anonymous"` (`SKILL.md:125-128`).
  - 瀏覽器執行行為: `template.html:376-432` 的 inline `<script>` 僅處理 `copyAsImage`, `downloadPNG`, `downloadPDF` 三個按鈕事件 (`scale: 2`, `pad = 32`, `SKILL.md:122, 134`), 無任何資料回傳或追蹤請求.
- 優勢: Agent 執行期完全不跑外部程式也不呼叫遠端 API, 無供應鏈執行風險; 產出的 HTML 在受 CDN 託管腳本載入時亦具備 SRI 防竄改保護.
- 劣勢: 若目標環境處於嚴格內網或離線狀態, Google Fonts 與 jsdelivr 無法載入, 畫面的 Copy / PNG / PDF 匯出按鈕將失敗 (`✗ Failed`), 且 `navigator.clipboard.write` 在部分非 HTTPS 來源可能受限 (`SKILL.md:134` 亦註記需 user gesture 與 secure context).
- 結論: 安裝與執行階段安全性極高, 適合直接信任採用; 僅需留意離線開啟 HTML 時匯出功能會退化.

### 跨 Agent 可攜性與維護活躍度

- 證據:
  - 格式與打包: 採 `architecture-diagram/{SKILL.md, resources/template.html}` 目錄結構, 與 Anthropic `SKILL.md` 規範及主流 Agent (`Claude.ai`, `Claude Code`, `Antigravity` 等) 相容; 無 `.claude-plugin/plugin.json` 或 `marketplace.json` (`README.md:171-203` 僅提供 zip 上傳與 `unzip -d ~/.claude/skills/` 手動複製).
  - 社群與更新紀錄: GitHub API (2026-12-07) 顯示 7,694 stars, 589 forks, 2 open issues, MIT License (`LICENSE:1-21`). Commit 紀錄顯示 2025-12-22 建庫, 2026-05-09 釋出 v1.1 (`Built-in Export Toolbar`, 精簡 frontmatter 與加入 SRI), 2026-05-13 最後一次 push (於 `README.md:263-265` 補充姊妹作 `process-flow-diagram-generator` 連結).
- 優勢: 完全不依賴特定 CLI 工具或平台專有擴充欄位, 跨 Claude Code, Codex, Antigravity 與 Claude.ai 網頁版皆可直接搬移; MIT 授權與高星數代表設計規範經大量社群驗證.
- 劣勢: `2026-05-13` 後近 7 個月未再有更新, 且缺少 `npx skills` 或 plugin registry manifest 方便一鍵更新版本; 本機檢查 `~/.claude/skills/` 與 `~/.gemini/antigravity-cli/skills/` 目前皆未安裝此 skill.
- 結論: 可攜性極佳且不鎖定單一平台; 規範本身屬穩定靜態知識, 低維護頻率不影響短期使用.

## 細節 (Details)

- 安裝指令 (Claude Code / 本機 Agent 共用結構):
  ```bash
  # 僅需以下兩個檔案
  architecture-diagram/
  ├── SKILL.md
  └── resources/
      └── template.html
  ```
  - 全域安裝可解壓 `architecture-diagram.zip` 至 `~/.claude/skills/` 或複製 `architecture-diagram/` 至工作區 `.agents/skills/`.
- 規模與預設常數 (皆為原始碼讀得, `未實測` 實際渲染效果):
  - `SKILL.md`: 177 行, frontmatter `description` 181 字元.
  - `resources/template.html`: 434 行, 預設 SVG `viewBox="0 0 1000 680"`, `min-width: 900px`, 匯出 `scale: 2` (2x HiDPI PNG) 與 `pad = 32` px.
- 本機現況: 截至 `2026-12-07`, `~/.claude/skills/` 與 `~/.gemini/antigravity-cli/skills/` 均尚未安裝 `architecture-diagram`.
- 使用注意事項:
  - 若自行微調 `template.html` 或以此為基底改版, 建議修正範本內 `Legend` 位於 `AWS Region` 邊界內的衝突並補齊 `#0f172a` 遮罩底框, 避免模型模仿錯誤位置.
  - 需要流程順序圖 (step-by-step workflow) 時, 作者另有同一套視覺語言的姊妹 skill [process-flow-diagram-generator](https://github.com/Cocoon-AI/process-flow-diagram-generator) (`README.md:265`).

## 相關參考 (References)

- 同目錄 (`skill/diagram/`) 姊妹架構圖 skill 筆記: [excalidraw.md](excalidraw.md) (產出可再於白板編修的 `.excalidraw` JSON, 但匯出 PNG/SVG 需綁定 Playwright MCP 與公網 `esm.sh`).
- 同目錄 (`skill/diagram/`) 多圖種 skill 筆記: [diagram-design.md](diagram-design.md) (54 種 editorial 風格圖, 附幾何檢查 script 與品牌 profile, context 成本較高).
- 官方 Repo: [Cocoon-AI/architecture-diagram-generator](https://github.com/Cocoon-AI/architecture-diagram-generator)
- 姊妹作 (時序/流程圖): [Cocoon-AI/process-flow-diagram-generator](https://github.com/Cocoon-AI/process-flow-diagram-generator)
- Release v1.1 (Export Toolbar & Security SRI 說明): [Release 1.1](https://github.com/Cocoon-AI/architecture-diagram-generator/releases/tag/1.1)
