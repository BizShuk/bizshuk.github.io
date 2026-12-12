# archify

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/tt-a1i/archify |
| Type | `skill` |
| Author / License | `tt-a1i` / `Apache-2.0` (保留歷史 `MIT` 授權於 `LICENSE-MIT`) |
| Stats | 108,300 stars (`108.3k`), 7,500 forks (`7.5k`), 240 watching, 185 open issues, 199 open PRs, 3,358 commits, `v3.3.5` (2026-12-12 via GitHub web) |
| Noted | 2026-12-12 |
| Brief | 將想法, 問題或程式碼庫轉為離線互動式 HTML 圖表或單頁技術解說的 Agent Skill, 支援 10 種圖表, 架構診斷與 1080p 故事影片匯出 |

## 摘要 (Summary)

`tt-a1i/archify` 是目前社群規模最大的架構視覺化 Agent Skill (`108.3k` stars, `200K+` installs), 支援 10 種系統圖表, 四種風格的「單頁互動解說 (One-page Explainer)」, 多語言程式碼庫靜態架構診斷 (`Architecture Diagnosis`), PR/MR 變更圖解 (`archify-pr`), 以及 1080p 60fps 導覽影片匯出. 最大優勢是**產出為完全獨立的單一離線 HTML 檔**, 且節點與結論可綁定真實 Git commit 與原始碼行號; 最大限制是 Skill 本體與功能持續膨脹 (`3,358` commits), 並預設啟用背景版本檢查通知 (可透過環境變數關閉). 適合`系統架構梳理, 程式碼庫交接, PR 技術審查與互動式一頁簡報` (`強烈建議採用`).

## 它是什麼 (What is it)

超越單純畫 Mermaid 的視覺化工作流, 把自然語言或整個 Git repo 轉成可點擊, 可切換深淺色與可匯出的互動式 HTML 作品:

| 核心能力 | 說明 |
| --- | --- |
| 10 種互動圖表 | 支援系統架構, 流程, 時序, 資料流, 生命週期等圖表與路徑高亮 / 上下游追蹤分享卡 (`1200×630` PNG) |
| 單頁互動解說 (`Explainer`) | 結論先行 + 每面板一題, 步驟文字與圖表節點連動高亮, 支援編號來源引用 |
| 架構診斷 (`Code Analysis`) | 內建於 Skill (免額外安裝), 掃描 JS/TS, Python, Java, Go, Rust, C/C++ 的循環依賴, 緊耦合模組與熱點 (含 Atlas 2D/3D 視圖) |
| Story 影片與 `archify-pr` | 為圖表加上時間軸字幕並錄製 1080p 60fps WebM/MP4; `archify-pr` 自動為重大 PR diff 附上圖解 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 產出可攜性與證據綁定 | 單一離線 HTML 檔免裝套件即可開啟; 支援綁定真實 commit 與行號 (`SRC n`) | 產出大量動態 HTML/Canvas 程式碼, 複雜度高於純 Mermaid 文字 | 分享與簡報體驗極佳 |
| 隱私與更新檢查行為 | 無需上傳程式碼至外部服務; 已提供 `ARCHIFY_UPDATE_CHECK_DISABLED=1` | 預設會發送請求檢查穩定版 manifest (僅暴露 IP 與時間, 無專案資料) | 可控但注重完全零外連者需手動關閉 |
| 程式碼庫診斷與多語言支援 | 內建 JS/TS/Py/Java/Go/Rust/C/C++ 解析器且已 vendor 進 Skill | `未 clone 原始碼逐行檢視`, 跨 repo 大型專案解析精準度待實測 | 免費附帶架構健檢很有價值 |
| 生態系與維護活躍度 | 支援 Claude Code, Codex, Cursor, OpenCode, Copilot, Devin; `v3.3.5` 高頻迭代 | 185 open issues / 199 open PRs; README 含多組模型聚合商贊助連結 | 目前最活躍的架構繪圖 skill |

### 產出可攜性與證據綁定

- 證據: GitHub README (2026-12-12) 說明產出為 self-contained HTML, 支援 PNG/WebP/JPG 長圖與 PDF 列印; 實作「Evidence-backed Architecture」時節點標記 `SRC n` 並鎖定單一 commit.
- 優勢: 收件人無需安裝任何工具即可在瀏覽器點擊節點看原始碼與路徑追蹤, 且採用原子寫入 (`finalize` 保留最後一個通過驗證的檔案).
- 劣勢: `未 clone 原始碼逐行檢視` `viewer/` 與 `archify/bin/archify.mjs` 細節; 內建外部地圖或網頁連結仍需網路開啟.
- 結論: 技術文件與架構審查的高價值產出格式.

### 隱私與更新檢查行為

- 證據: README `Quick start` (2026-12-12) 揭露 Archify 預設每 24 小時檢查一次固定 manifest, 僅含一般 HTTP IP 與時間, 不傳送版本, Agent, 專案資料或 prompt; 可設 `ARCHIFY_UPDATE_CHECK_DISABLED=1` 與 `ARCHIFY_UPDATE_NOTICE_DISABLED=1` 停用.
- 優勢: 透明度高, 明確告知網路行為與停用環境變數.
- 劣勢: 對嚴格隔離環境仍需主動加上環境變數或 `[archify explainer: on-demand]` / `[archify pr: on-demand]` 規則避免過於主動彈出建議.
- 結論: 建議團隊導入時統一設定關閉自動更新檢查與主動彈窗.

## 細節 (Details)

- **安裝指令 (指定單一或多個 Agent)**:
  ```sh
  npx -y skills@latest add https://archify.si --skill archify --skill archify-pr --agent claude-code --global --copy --yes
  ```
- **純試用 (不安裝)**: `npx skills use tt-a1i/archify@archify --agent codex`
- **常用規則開關**: 在 `~/.claude/CLAUDE.md` 加入 `[archify explainer: on-demand]` 與 `[archify pr: on-demand]` 避免日常對話頻繁觸發.
- **本機現況**: 尚未安裝於本機 (`未 clone 原始碼逐行檢視`).

## 相關參考 (References)

- [architecture-diagram](architecture-diagram.md) — 同目錄下的架構圖繪製 skill
- [diagram-design](diagram-design.md) — 同目錄下的圖表設計規範 skill
- [excalidraw](excalidraw.md) — 手繪風格 Excalidraw 圖表生成 skill
- [GitHub Repository: tt-a1i/archify](https://github.com/tt-a1i/archify)
