---
id: 4.agents-and-tool-use-multiple-agents-communicate-hand-off-work-9e3181
topic: 4.agents-and-tool-use
title: "How do multiple agents communicate and hand off work to each other"
asked_at: []
source_section: "Agents and Tool Use"
source_url: "https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864"
source_line: "1-1"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-22
---

# How do multiple agents communicate and hand off work to each other

## Question

How do multiple agents communicate and hand off work to each other

## Answer

### 1. 通訊拓撲結構 (Communication Topologies)
- **星狀監督模式 (Hub-and-Spoke / Supervisor Pattern)**：
  - 核心：中央主管 Agent (Supervisor) 負責所有任務分配與結果整合。
  - 流程：Agent A 永遠不直接與 Agent B 對話；A 完成後回報給 Supervisor，Supervisor 評估後再分派給 B。適合嚴格層級化管轄。
- **點對點交接模式 (Peer-to-Peer / Swarm / Explicit Handoff)**：
  - 核心：Agent 透過特殊的工具呼叫（如 `transfer_to_flight_agent(booking_id)`）直接將對話主控權交接給另一個 Agent。
  - 流程：如同客服轉接，當前 Agent 退出迴圈，目標 Agent 接管 Context 並繼續對話。
- **黑板架構模式 (Blackboard / Shared State Machine)**：
  - 核心：所有 Agent 圍繞一個全域共享的狀態物件 (如 LangGraph State)。
  - 流程：Agent 之間不直接收發文字訊息，而是透過讀取與寫入共享狀態庫的特定欄位完成協作。

### 2. 交接合約與狀態序列化 (Handoff Contracts & Context Passing)
- 交接時嚴禁將整個對話 Context 毫無過濾地全部轉發。
- **標準交接資料封包 (Handoff Payload)** 應包含：
  1. `task_id` 與全域目標。
  2. `current_status`：已完成的實體資訊與結論。
  3. `artifacts`：檔案路徑或生成的資料物件引用。
  4. `next_action_instructions`：交接給對方的具體期待。

## Sources

- LinkedIn: Surinder B. (Gen AI Developer) — *The Most Repeated AI Agent Questions in AI Engineer Interviews* (`pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`)

## Source

- Local assets: `pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`
- Reference post: https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864
