---
id: 4.agents-and-tool-use-difference-workflow-agent-1cbade
topic: 4.agents-and-tool-use
title: "What's the difference between a workflow and an agent"
asked_at: []
source_section: "Agents and Tool Use"
source_url: "https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864"
source_line: "1-1"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-22
---

# What's the difference between a workflow and an agent

## Question

What's the difference between a workflow and an agent

## Answer

### 1. 控制流決定權 (Control Flow Authority)
- **Workflow (工作流 / Prompt Chaining / DAG)**：控制流是由工程師在程式碼中硬編碼 (Hardcoded) 的**有向無環圖 (DAG)** 或**有限狀態機 (FSM)**。LLM 僅作為特定節點的處理單元 (例如文字分類、資訊抽取、摘要生成)。流程走向、重試路徑與條件分支均由程式邏輯嚴格定義。
- **Agent (智慧體)**：控制流是由 LLM 在執行期**動態決定 (Dynamically Determined)**。系統只給定可用工具集、環境約束與最終目標，每一步該呼叫什麼工具、以什麼參數呼叫、何時轉向、何時終止，均由模型自主推論。

### 2. 確定性與可預測性 (Determinism vs Flexibility)
- **Workflow**：高確定性、高可靠度、低延遲與可精確預估的 Token 成本。除 LLM 節點的文字生成變異外，整個執行路徑完全可重現、易於單元測試與監控。
- **Agent**：高度靈活、能處理非結構化且預先無法窮舉所有路徑的複雜任務。但代價是不確定性 (Non-determinism)、潛在的無限迴圈風險、延遲不可預測以及成本難以事先估算。

### 3. 生產環境落地的權衡法則 (Production Trade-offs)
- 業界共識 (如 Anthropic *Building Effective Agents* 指南)：**盡可能從 Workflow 開始**。只有當任務的狀態分支極度發散、無法以傳統條件分支或狀態機覆蓋時，才引入 Agentic 自主迴圈。
- 複合架構 (Router / Orchestrator Pattern)：實務上常以確定性 Workflow 作為主幹外層，在局部的彈性探勘節點嵌入小型 Agent 處理開放式子任務。

## Sources

- LinkedIn: Surinder B. (Gen AI Developer) — *The Most Repeated AI Agent Questions in AI Engineer Interviews* (`pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`)

## Source

- Local assets: `pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`
- Reference post: https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864
