# claude-seo

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/AgriciDaniel/claude-seo> |
| Type | `skill` |
| Author / License | Daniel Agrici (`AgriciDaniel`) / `MIT` |
| Stats | 35,500 stars (`35.5k`), 4,600 forks (`4.6k`), 176 watching (2026-12-12 via GitHub web) |
| Noted | 2026-12-12 |
| Brief | 專為 Claude Code 設計的全方位 SEO 稽核與執行技能套件, 涵蓋 29 個 sub-skills, 20 個 sub-agents 與 11 個即時資料擴充介面 |

## 摘要 (Summary)

`AgriciDaniel/claude-seo` 是主打「10 到 15 分鐘跑完完整網站 SEO 稽核」的免費 MIT Claude Code 外掛 (`35.5k` stars), 內建 `29` 個 sub-skills, `20` 個 sub-agents 與 `11` 個選配即時 SEO 資料擴充. 最大優勢是覆蓋範圍極新且極深——除了傳統技術 SEO, E-E-A-T, Schema, 本地/電商/多語系 SEO 外, 還納入 **GEO/AEO (AI 搜尋能見度)** 與 **Agent Readiness** (`Lighthouse Agentic Browsing`, `WebMCP`, `llms.txt`), 並能直接輸出 PDF / HTML / Excel 報告; 最大限制是結構龐大 (`29` + `20` 元件), 且即時資料依賴外部 Google API 或付費 SEO 擴充. 適合`專職 SEO 顧問, 內容站長與需要深度技術 SEO 稽核報告的團隊` (`建議採用`; 若僅需輕量文案與 CRO 可先看 `marketingskills`).

## 它是什麼 (What is it)

將全站 SEO 稽核與執行拆解成多代理協作管線, 並可透過 `/seo` 系列指令與 `FLOW` 框架觸發:

| 模組層級 | 數量 / 內容 | 核心用途 |
| --- | --- | --- |
| Sub-skills | 29 個 | 涵蓋技術 SEO, E-E-A-T, Schema 標記, GEO/AEO, Agent Readiness (`WebMCP`, `llms.txt`), 外鏈, 在地/電商/跨國 SEO |
| Sub-agents | 20 個 | 分工平行執行抓取, 頁面診斷與多維度評分 |
| 選配即時資料擴充 | 11 個 | 串接 Google APIs 等即時搜尋與流量數據 (`未知` 全部 11 家擴充清單, `未 clone 原始碼逐行檢視`) |
| 報告輸出 | PDF / HTML / Excel | 將 10–15 分鐘稽核結果彙整為可直接交付客戶的格式 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 領域深度與前瞻性 | 納入 `GEO/AEO`, `WebMCP`, `llms.txt` 與 Lighthouse Agentic Browsing | 架構龐大 (29 sub-skills + 20 sub-agents), 學習與 Token 消耗較高 | 目前最貼近 AI 搜尋時代的 SEO skill |
| 報告與交付能力 | 支援 PDF, HTML 與 Excel 商業報告直接產出 | `未 clone 原始碼逐行檢視` 報告模板與圖表品質 | 對接案顧問或內部匯報極實用 |
| 擴充性與資料依賴 | 核心 MIT 免費; 11 個即時資料擴充為選配 (optional) | 無外部即時資料擴充時, 部分流量/外鏈指標仍受限 (`推論`) | 基礎架構健檢免付費, 深度數據看擴充 |
| 維護與版本節奏 | 積極更新 (`v1.9.6+` 引入 FLOW 框架與安全強化), `35.5k` stars | 跨版升級 (`/seo flow sync`) 需留意本地 prompt lockfile 同步 | 社群與作者維護動能強 |

### 領域深度與前瞻性

- 證據: GitHub repo 簡介 (2026-12-12) 明確列出 29 sub-skills + 20 sub-agents, 包含 `GEO/AEO`, `Lighthouse Agentic Browsing`, `WebMCP`, `llms.txt` 與 Google APIs.
- 優勢: 不只檢查傳統 `<meta>` 與 `sitemap.xml`, 還直接針對 AI Agent 瀏覽相容性與 AI 搜尋引用做診斷.
- 劣勢: `未 clone 原始碼逐行檢視` 29 個 sub-skills 的實作細節與 20 個 sub-agents 的並行 Token 耗用量.
- 結論: `技術 SEO 與 GEO/AEO 的首選專精套件`.

### 報告與交付能力

- 證據: GitHub repo 簡介 (2026-12-12) 與作者 `v1.9.6` 更新說明 (2026-04-26), 支援 `PDF/HTML/Excel` 報告輸出與 `FLOW` 41 個提示詞框架.
- 優勢: 一次執行即可產出客戶可讀的文件, 省去手動整理試算表的時間.
- 劣勢: 完整全站稽核耗時 10–15 分鐘, 較適合定期診斷而非每次改扣都跑 (`推論`).
- 結論: 非常適合作為上線前或季度 SEO 體檢工具.

## 細節 (Details)

- **安裝指令 (Claude Code)**:

  ```sh
  claude /install github:AgriciDaniel/claude-seo
  ```

- **本機現況**: 尚未安裝於本機 (`未 clone 原始碼逐行檢視`).

## 相關參考 (References)

- [marketingskills](../marketingskills.md) — 涵蓋 CRO, 文案, 廣告與基礎 SEO 的全端行銷技能包 (較偏成長與轉換)
- [seo-skills](seo-skills.md) — 跨 10 宿主, 零依賴 Python stdlib 運算, 18 語系市場門戶與 CI 門禁的長期營運 SEO / GEO 工作台
- [GitHub Repository: AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo)
