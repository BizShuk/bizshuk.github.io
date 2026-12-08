---
id: 4.agents-and-tool-use-control-cost-agent-can-call-tools-b96ce2
topic: 4.agents-and-tool-use
title: "How do you control cost when an agent can call tools repeatedly"
asked_at: []
source_section: "Agents and Tool Use"
source_url: "https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864"
source_line: "1-1"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-22
---

# How do you control cost when an agent can call tools repeatedly

## Question

How do you control cost when an agent can call tools repeatedly

## Answer

### 1. 模型分級路由 (Model Tiering & Cascading)
- 遵循「高思考用大模型，日常執行用小模型」：
  - 初始目標分析與重大決策：調用頂級模型 (Claude 3.7 Sonnet / GPT-4o)。
  - 工具參數填寫、文字抽取與單元判斷：路由至低延遲輕量模型 (Claude 3.5 Haiku / GPT-4o-mini)，成本可降低 80%~90%。

### 2. 工具輸出截斷與前處理 (Tool Payload Compression)
- 工具回傳的原始 Payload 往往極為龐大 (如包含數萬字無關資料的 JSON 或 HTML)。
- **Harness 側防禦**：在將工具結果回傳給 LLM 之前，先透過傳統程式碼進行資料清理 (過濾無關欄位、截斷長陣列、HTML 轉 Markdown)，嚴格控制注入 Context 的 Token 數量。

### 3. 語意快取與結果重複使用 (Semantic Caching)
- 對於唯讀型工具呼叫 (如網頁搜尋、文件檢索、靜態資料庫查詢)，建立以工具名稱與正規化參數為 Key 的快取層 (Redis / SQLite)。
- 相同或語意高度相似的工具調用直接命中快取，無需重新呼叫下游付費 API 或消耗運算資源。

### 4. 階層式熔斷閥值 (Hierarchical Circuit Breakers)
- **步數上限**：單一工作階段限制最多 $N$ 步工具調用 (例如 15 步)。
- **累積成本預算**：設定每 Session 最大花費金額上限 (例如 $0.50 USD)。一旦接近預算，強制發起降級策略 (Graceful Degradation)，終止非必要探勘並產出既有資訊的最佳推論。

## Sources

- LinkedIn: Surinder B. (Gen AI Developer) — *The Most Repeated AI Agent Questions in AI Engineer Interviews* (`pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`)

## Source

- Local assets: `pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`
- Reference post: https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864
