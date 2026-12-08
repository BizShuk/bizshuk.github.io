---
id: 4.agents-and-tool-use-handle-task-where-plan-needs-change-fd667e
topic: 4.agents-and-tool-use
title: "How do you handle a task where the plan needs to change mid-execution based on a tool's result"
asked_at: []
source_section: "Agents and Tool Use"
source_url: "https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864"
source_line: "1-1"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-22
---

# How do you handle a task where the plan needs to change mid-execution based on a tool's result

## Question

How do you handle a task where the plan needs to change mid-execution based on a tool's result

## Answer

### 1. 動態重新規劃迴圈 (Dynamic Replanning Loop)
- 在 Multi-Step Agent 的架構中，計畫並非靜態合約，而是**動態假說 (Living Hypothesis)**。
- 每個工具執行完畢後，執行環境需提供回饋節點 (Reflection Step)，將當前觀察 (Observation) 與原訂計畫比對，觸發模型評估：「當前觀察是否符合預期？原訂後續計畫是否仍有效？」

### 2. 計畫狀態機與無效化處理 (Plan Invalidation & Pruning)
- 維護子任務狀態：`PENDING`、`IN_PROGRESS`、`COMPLETED`、`FAILED`、`INVALIDATED`。
- 若工具回傳異常或關鍵前置假設破滅 (例如：預期要修改的 API endpoint 已廢棄)，將依賴該前提的後續任務標記為 `INVALIDATED`。
- 呼叫 Replanning Prompt，將「已完成成果」、「失敗原因與觀察」、「剩餘有效目標」送入模型，要求生成分支計畫 (Alternative Branch)。

### 3. 避免震盪與死循環 (Oscillation & Thrashing Prevention)
- **嘗試歷史紀錄 (Attempt History / Dead-end Tracking)**：在 Context 中明確保留「已嘗試過且失敗的方案」清單，嚴禁模型重新採用已失敗的同類策略。
- **重試預算與回退門檻 (Backoff & Fallback)**：單一子目標允許局部修正 2~3 次；若持續受阻，立即升級為全局重規劃或向使用者發起確認 (Human-in-the-Loop)。

## Sources

- LinkedIn: Surinder B. (Gen AI Developer) — *The Most Repeated AI Agent Questions in AI Engineer Interviews* (`pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`)

## Source

- Local assets: `pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`
- Reference post: https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864
