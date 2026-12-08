---
id: 4.agents-and-tool-use-retry-logic-doesn-cause-duplicate-side-cb5c5f
topic: 4.agents-and-tool-use
title: "How do you design retry logic that doesn't cause duplicate side effects, like sending an email twice"
asked_at: []
source_section: "Agents and Tool Use"
source_url: "https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864"
source_line: "1-1"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-22
---

# How do you design retry logic that doesn't cause duplicate side effects, like sending an email twice

## Question

How do you design retry logic that doesn't cause duplicate side effects, like sending an email twice

## Answer

### 1. 工具性質的二元劃分 (Idempotent vs Non-Idempotent Separation)
- **唯讀/冪等工具 (Idempotent Tools)**：例如資料庫查詢、向量檢索、狀態讀取。可安全使用標準指數退避 (Exponential Backoff with Jitter) 進行自動重試。
- **變更/非冪等工具 (Side-Effect / Non-Idempotent Tools)**：例如寄信、扣款、呼叫外部 Webhook。絕對禁止在缺乏冪等保護下直接盲目重試。

### 2. 冪等鍵機制 (Idempotency Keys)
- 為每次具副作用的操作生成唯一的、確定性的冪等識別碼：
  $$\text{IdempotencyKey} = \text{Hash}(\text{SessionID} + \text{PlanStepID} + \text{ActionName} + \text{ParamsHash})$$
- 呼叫下游 API 時在 Header 帶入該 Key。若下游服務先前已成功接收並處理過該 Key，直接回傳歷史快取結果，而不重複執行實際動作 (例如不重複寄出郵件)。

### 3. 兩階段提交與暫存確認 (Two-Phase Execution / Staged Actions)
- **Stage 1 (Drafting / Staging)**：Agent 呼叫 `draft_email` 或 `stage_transaction`，將操作寫入暫存草稿區，取得 `draft_id`。此步驟可安全重試。
- **Stage 2 (Commit / Execution)**：Agent 或外部系統呼叫 `commit_action(draft_id)`。在 Commit 之前由狀態機檢查該 Draft 是否已處於 `COMMITTED` 狀態，若是則直接跳過。

### 4. 狀態帳本與先行日誌 (Write-Ahead State Ledger)
- 執行前在內部資料庫將任務標記為 `PENDING_EXECUTION`。
- 若遭遇網路逾時或連線中斷，重試前的首要步驟**不是再次送出**，而是呼叫**查詢端點 (Status Inquery)** 確認上一筆請求是否已在遠端成功落地；確認未落地後方可再次發起。

## Sources

- LinkedIn: Surinder B. (Gen AI Developer) — *The Most Repeated AI Agent Questions in AI Engineer Interviews* (`pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`)

## Source

- Local assets: `pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`
- Reference post: https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864
