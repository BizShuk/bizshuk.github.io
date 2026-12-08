---
id: 4.agents-and-tool-use-multi-agent-system-actually-justified-over-5f830d
topic: 4.agents-and-tool-use
title: "When is a multi-agent system actually justified over a single well-designed agent"
asked_at: []
source_section: "Agents and Tool Use"
source_url: "https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864"
source_line: "1-1"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-22
---

# When is a multi-agent system actually justified over a single well-designed agent

## Question

When is a multi-agent system actually justified over a single well-designed agent

## Answer

### 1. 真正具備正當性的場景 (When Multi-Agent is Justified)
- **嚴格的安全與權限邊界 (Hard Security & Permission Isolation)**：
  - 範例：客服 Agent (可接觸公開網路與使用者輸入) 與 帳務轉帳 Agent (可接觸核心資料庫與金流 API)。
  - 若合併為單一 Agent，一旦遭遇 Prompt Injection，攻擊者可直接濫用轉帳工具；將其拆分為多個 Agent 並設置嚴格的 API 權限閘門，能落實最小權限原則 (Least Privilege)。
- **工具數量龐大且衝突 (Tool Count Exceeds Cognitive Capacity)**：
  - 當工具超過數十種時，單一 LLM 的注意力會被工具 Schema 稀釋，導致工具選擇準確率劇烈下降。按領域拆分為專屬 Agent (如 DB Agent、GitHub Agent、Jira Agent) 可大幅精簡各 Agent 的 Context 與 Tool 空間。
- **獨立的 Context Window 隔離 (Context Segregation)**：
  - 複雜任務中不同子任務會產生大量不同領域的中間日誌，拆分 Agent 可避免無關雜訊相互干擾並防止單一 Context 溢出。
- **異質化模型組合 (Heterogeneous Model Stacks)**：
  - 規劃者使用高推理能力的 Frontier 模型 (如 Claude 3.7 Sonnet / GPT-4o)，執行者使用輕量便宜模型 (如 Claude 3.5 Haiku / GPT-4o-mini)，在架構層實現成本最佳化。

### 2. 不應採用 Multi-Agent 的反模式 (When It Is an Anti-Pattern)
- **線性循序任務 (Sequential Workflows)**：若任務本質是一步接一步的固定流程，使用確定性 Workflow 遠比 Multi-Agent 穩定、便宜且快速。
- **過早最佳化與組織映射**：僅因為人類團隊有「工程師、PM、QA、設計師」角色，就直覺地在系統中模擬 4 個 Agent 互相聊天討論。這會導致嚴重的 Token 浪費、無窮對話循環與極低的可靠度。
- **結論**：**Single Agent with Great Tools & Harness is the Default**。只有當單一 Agent 在 Context、權限或工具容量遇到不可逾越的物理瓶頸時，才引入 Multi-Agent。

## Sources

- LinkedIn: Surinder B. (Gen AI Developer) — *The Most Repeated AI Agent Questions in AI Engineer Interviews* (`pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`)

## Source

- Local assets: `pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`
- Reference post: https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864
