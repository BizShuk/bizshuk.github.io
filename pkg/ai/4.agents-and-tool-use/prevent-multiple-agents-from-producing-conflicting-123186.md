---
id: 4.agents-and-tool-use-prevent-multiple-agents-from-producing-conflicting-123186
topic: 4.agents-and-tool-use
title: "How do you prevent multiple agents from producing conflicting or redundant results"
asked_at: []
source_section: "Agents and Tool Use"
source_url: "https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864"
source_line: "1-1"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-22
---

# How do you prevent multiple agents from producing conflicting or redundant results

## Question

How do you prevent multiple agents from producing conflicting or redundant results

## Answer

### 1. 明確的領域劃分與單一所有權 (Single Ownership & Partitioning)
- **職責單一原則**：每個 Agent 在系統中必須有嚴格的責任範圍 (Domain Boundaries)。例如：檔案編輯任務中，Agent A 僅擁有後端 API 目錄寫入權限，Agent B 僅擁有前端目錄寫入權限。
- **讀寫資源鎖定 (Resource Locking)**：在共享狀態或外部資源 (如 Git Branch、資料庫 Row) 引入分散式鎖 (Distributed Lock / Mutex)。當 Agent A 正在修改某資源時，Agent B 必須等待或轉為唯讀。

### 2. 集中式任務註冊表與去重 (Centralized Task Registry & Deduplication)
- 維護全域任務看板 (Task Registry)：
  - 記錄所有進行中 (In-flight) 與已完成 (Completed) 的子任務簽章。
  - 簽章比對：新子任務在分派前先計算語意與參數雜湊；若發現已有相似任務在執行或已完成，直接引用現成結果，避免重複派發相同的搜尋或運算任務。

### 3. 仲裁者與共識節點 (Arbiter / Judge Pattern)
- 當多個平行 Agent 針對同一問題給出不同方案時 (例如 Ensemble 或雙盲代碼審查)：
  - 配置獨立的 **Arbiter (仲裁者)** Agent。
  - Arbiter 擁有預先設定的判決準則 (Evaluation Rubric) 與測試套件 (Test Suite)，透過執行客觀的單元測試或規則引擎來決定採納哪一方的產出，而非讓 Agent 之間無休止爭辯。

### 4. 樂觀並行控制與合併衝突機制 (Optimistic Concurrency & Merge Conflict Resolution)
- 借鏡 Git 流程：平行工作的 Agent 在各自的虛擬工作區 (Worktree / Sandbox) 操作。
- 最終合併至主狀態時，透過確定性程式碼進行 Diff 檢查；若偵測到語意或檔案層級的衝突，將衝突區域打包為專屬的「衝突排除子任務」，由專門的 Resolver Agent 處理。

## Sources

- LinkedIn: Surinder B. (Gen AI Developer) — *The Most Repeated AI Agent Questions in AI Engineer Interviews* (`pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`)

## Source

- Local assets: `pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`
- Reference post: https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864
