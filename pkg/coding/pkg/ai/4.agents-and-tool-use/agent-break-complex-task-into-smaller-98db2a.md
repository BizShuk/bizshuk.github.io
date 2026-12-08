---
id: 4.agents-and-tool-use-agent-break-complex-task-into-smaller-98db2a
topic: 4.agents-and-tool-use
title: "How does an agent break a complex task into smaller subtasks"
asked_at: []
source_section: "Agents and Tool Use"
source_url: "https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864"
source_line: "1-1"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-22
---

# How does an agent break a complex task into smaller subtasks

## Question

How does an agent break a complex task into smaller subtasks

## Answer

### 1. 任務拆解策略 (Decomposition Strategies)
- **Plan-and-Solve / Least-to-Most Prompting**：要求模型在執行任何動作前，先以條列或 DAG (有向無環圖) 形式輸出高階分解計畫，明確標註子任務間的前後相依性 (Dependencies)。
- **階層式任務網路 (Hierarchical Task Networks, HTN)**：將頂層抽象目標拆解為複數個中間目標 (Milestones)，各中間目標再遞迴拆解為可被具體工具執行的原子動作 (Atomic Actions)。
- **Sub-goal Generation with Preconditions**：每個子任務需明確定義前置條件 (Preconditions) 與驗收標準 (Postconditions / Exit Criteria)。

### 2. 結構化計畫表示法 (Structured Plan Representations)
- 生產環境中通常強制模型以結構化格式 (JSON / YAML) 輸出計畫物件：
  ```json
  [
    {"id": "task_1", "description": "Search repo for auth middleware", "depends_on": []},
    {"id": "task_2", "description": "Extract token validation logic", "depends_on": ["task_1"]},
    {"id": "task_3", "description": "Write integration test for expired tokens", "depends_on": ["task_2"]}
  ]
  ```
- 執行引擎 (Harness) 根據 `depends_on` 進行拓撲排序 (Topological Sort)，獨立任務可併發執行，相依任務依序推進。

### 3. 遞迴子 Agent 派發 (Subagent Delegation)
- 當某個子任務涉及獨立領域或龐大資料量時，主 Agent (Lead Agent) 不在自身 Context 中直接執行，而是派發具備專屬 Context 與精簡工具集的 Subagent。
- Subagent 執行完畢後僅回傳高階摘要或最終產物，阻斷中間雜訊污染主 Agent 的 Context Window。

## Sources

- LinkedIn: Surinder B. (Gen AI Developer) — *The Most Repeated AI Agent Questions in AI Engineer Interviews* (`pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`)

## Source

- Local assets: `pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`
- Reference post: https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864
