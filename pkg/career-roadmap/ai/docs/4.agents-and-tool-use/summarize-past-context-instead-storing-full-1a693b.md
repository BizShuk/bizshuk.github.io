---
id: 4.agents-and-tool-use-summarize-past-context-instead-storing-full-1a693b
topic: 4.agents-and-tool-use
title: "When would you summarize past context instead of storing it in full"
asked_at: []
source_section: "Agents and Tool Use"
source_url: "https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864"
source_line: "1-1"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-22
---

# When would you summarize past context instead of storing it in full

## Question

When would you summarize past context instead of storing it in full

## Answer

### 1. 應執行摘要的時機 (When to Summarize)
- **接近 Context Window 上限**：當對話或任務輪次累積，即將突破模型有效注意力窗口或硬性限制時。
- **成本與延遲優化 (Cost & Latency Thresholds)**：輸入 Token 數量直接決定每輪 API 的費用與 首字延遲 (TTFT, Time-To-First-Token)。在長達 50 輪的會話中，每輪重複發送 100k Token 的成本極為高昂。
- **任務已進入全新階段 (Phased Transitions)**：例如前期的「資訊調研與架構規劃」階段已結案，進入「程式碼實作」階段。此時前期的冗長搜尋歷程已無保留價值，僅需其產出的結論規格摘要。

### 2. 摘要帶來的風險與代價 (Risks & Degradation)
- **精確細節丟失 (Loss of Precision)**：摘要極易抹除關鍵細節，如特定 UUID、精確變數名、微小的邊界條件、未被模型察覺但後續有用的錯誤日誌行號。
- **電話遊戲效應 (Telephone Game / Cascading Hallucination)**：若連續進行多次遞迴摘要 (對摘要進行再摘要)，幻覺與偏見會被層層放大，導致原始語意嚴重漂移。
- **額外延遲與開銷**：執行摘要本身需要一次額外的 LLM 呼叫，增加延遲與運算成本。

### 3. 最佳實踐：混合摘要策略 (Hybrid Compaction Strategy)
- **原始與摘要共存 (Anchor + Summary)**：
  - 最近 $N$ 輪（例如近 5~10 輪）對話保留 100% 原始對話與工具回傳。
  - 更早之前的對話壓縮為結構化摘要。
- **關鍵實體鎖定 (Pinned Entities)**：將專案路徑、API 金鑰名稱、確定不變的環境常數固定於專屬 System Context 區塊，禁止被 Summarizer 壓縮或修改。

## Sources

- LinkedIn: Surinder B. (Gen AI Developer) — *The Most Repeated AI Agent Questions in AI Engineer Interviews* (`pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`)

## Source

- Local assets: `pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`
- Reference post: https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864
