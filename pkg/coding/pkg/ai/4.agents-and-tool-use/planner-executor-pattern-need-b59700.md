---
id: 4.agents-and-tool-use-planner-executor-pattern-need-b59700
topic: 4.agents-and-tool-use
title: "What's the planner-executor pattern, and when do you need it"
asked_at: []
source_section: "Agents and Tool Use"
source_url: "https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864"
source_line: "1-1"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-22
---

# What's the planner-executor pattern, and when do you need it

## Question

What's the planner-executor pattern, and when do you need it

## Answer

### 1. 架構模式解構 (Architectural Anatomy)
- **Planner (規劃者)**：
  - 職責：專注於宏觀戰略。接收高階目標，分析現狀，將複雜任務分解為具備相依性與驗收標準的子步驟清單 (DAG / Plan)。
  - 運作：通常**不直接掛載大量操作型工具**，僅使用強推理模型進行架構性推論，產出乾淨結構化的執行計畫。
- **Executor (執行者)**：
  - 職責：專注於微觀戰術。接收 Planner 分派的單一具體子任務，掛載該任務所需的具體工具，在受約束的局部 Context 中執行工具呼叫並產出結果。
  - 運作：通常採用更快、更經濟的模型，迅速完成單步執行並回傳狀態。
- **Re-planner / Orchestrator (反思協調器)**：
  - 收集 Executor 的執行成果與失敗反饋，更新總體計畫，決定下一步是否繼續派發或重新規劃。

### 2. 何時真正需要 Planner-Executor (When Do You Need It)
- **長程跨步驟任務 (Long-Horizon Tasks)**：單一 ReAct Agent 在進行超過 10 步的操作時，極易發生「目標漂移 (Goal Drift)」，在探索中間細節時遺忘原始大目標。
- **高成本工具執行前置審查**：在觸發不可逆或高運算成本的操作前，需要讓使用者或審核模組看見完整計畫並進行審批。
- **計算與 Token 成本分層**：避免在每一步微小的終端機指令執行時都使用昂貴的旗艦模型，將思考 (Thinking) 與動作 (Acting) 在模型等級解耦。

## Sources

- LinkedIn: Surinder B. (Gen AI Developer) — *The Most Repeated AI Agent Questions in AI Engineer Interviews* (`pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`)

## Source

- Local assets: `pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`
- Reference post: https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864
