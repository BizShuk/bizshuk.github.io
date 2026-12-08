---
id: 4.agents-and-tool-use-decides-agent-stops-returns-final-answer-ecba24
topic: 4.agents-and-tool-use
title: "What decides when an agent stops and returns a final answer instead of calling another tool"
asked_at: []
source_section: "Agents and Tool Use"
source_url: "https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864"
source_line: "1-1"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-22
---

# What decides when an agent stops and returns a final answer instead of calling another tool

## Question

What decides when an agent stops and returns a final answer instead of calling another tool

## Answer

### 1. 模型層決策 (Model-Level Decision)
- **終止 Token 與輸出格式**：在標準 Function Calling 協定 (如 OpenAI / Anthropic API) 中，模型推論時會根據目前上下文自主決定輸出一般文字 (Natural Language Content) 或是工具呼叫結構 (Tool Calls)。
- 當模型評估目前累積的觀察 (Observations) 與工作記憶已足以滿足使用者給定的目標時，它不會發出 `tool_calls` 物件，而是直接生成最終回覆文字，此時 API 回傳的 `finish_reason` 通常為 `"stop"`，而非 `"tool_calls"`。
- **Stop Sequences 與格式標記**：在 ReAct 架構下，系統提示詞規範特定格式 (如 `Thought:`, `Action:`, `Final Answer:`)。當模型輸出 `Final Answer:` 標記時，執行環境即識別為終止訊號並攔截後續執行。

### 2. 執行環境的剛性約束 (Runtime Harness Guardrails)
- **最大迭代次數 (Max Turns / Iterations)**：為防止模型陷入反覆呼叫工具的死循環，Harness 必須配置硬上限 (例如 `max_iterations = 25`)。一旦超過門檻，強制終止並要求模型產出降級結論或回報逾時。
- **Token 與成本預算熔斷 (Budget Circuit Breaker)**：累積消耗 Token 或 API 費用超過門檻時強制中斷。
- **重複動作檢測 (Stagnation Detection)**：若連續 $N$ 輪發出相同參數的工具呼叫或相同的觀察回饋，Harness 主動介入中斷。

### 3. 獨立評估節點 (Evaluator / Critic Node)
- 在進階架構 (如 Actor-Critic 或 Plan-and-Solve) 中，會配置獨立的 Verifier/Judge 節點。該節點以單獨的 Prompt 驗證產出是否達到驗收標準 (Acceptance Criteria)。若未達標則拒絕終止並給予反饋；若達標則批准終止。

## Sources

- LinkedIn: Surinder B. (Gen AI Developer) — *The Most Repeated AI Agent Questions in AI Engineer Interviews* (`pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`)

## Source

- Local assets: `pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`
- Reference post: https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864
