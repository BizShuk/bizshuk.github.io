---
id: 4.agents-and-tool-use-prevent-memory-from-growing-unbounded-across-769efd
topic: 4.agents-and-tool-use
title: "How do you prevent memory from growing unbounded across a long session"
asked_at: []
source_section: "Agents and Tool Use"
source_url: "https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864"
source_line: "1-1"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-22
---

# How do you prevent memory from growing unbounded across a long session

## Question

How do you prevent memory from growing unbounded across a long session

## Answer

### 1. 上下文滑動視窗與分層淘汰 (Sliding Window with Priority Eviction)
- 設定 Token 警戒線 (例如 Context 上限的 70%)。
- **保留核心骨幹**：始終保留 System Prompt、高階任務目標、全域約束與最近 $N$ 輪的原始對話。
- **淘汰中間雜訊**：優先淘汰較早期輪次的工具呼叫原始輸出 (Raw Tool Outputs)，僅保留該工具調用是否成功的精簡摘要。

### 2. 階層式滾動摘要 (Hierarchical Context Compaction)
- 當 Token 數接近門檻時，啟動**摘要壓縮 (Compaction)**：
  1. 取出最舊的 $K$ 輪對話與中間規劃歷程。
  2. 呼叫摘要模型將其壓縮為結構化「進度檢查點 (Progress Checkpoint)」或「已知事實列表 (Established Facts)」。
  3. 以該壓縮摘要取代原本的 $K$ 輪詳細對話，釋放出數千至數萬個 Token。

### 3. 外顯工作區與外置儲存 (Externalized Scratchpad & File-backed Memory)
- 效法現代 Agent (如 Claude Code、Devin)：
  - 不將龐大程式碼或檔案內容常駐於 Context 記憶中。
  - 將檔案持久化在磁碟或沙盒檔案系統，Agent 僅在需要時透過 `grep`、`view_file` 進行局部的隨選讀取 (On-demand Reading)。
  - 任務進度記錄在磁碟上的 Task List (如 `TODO.md`)，Agent 透過工具讀寫檔案更新狀態，而非全部塞在 Prompt 歷史中。

### 4. 工具輸出截斷與分頁 (Tool Output Truncation & Pagination)
- 在 Harness 攔截工具回傳：若單次 Bash 指令或 API 呼叫輸出超過門檻 (如 200 行或 8KB)，強制進行頭尾截斷並標註 `[Output truncated. Use offset/grep to view more]`，防止單一工具輸出瞬間爆滿 Context。

## Sources

- LinkedIn: Surinder B. (Gen AI Developer) — *The Most Repeated AI Agent Questions in AI Engineer Interviews* (`pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`)

## Source

- Local assets: `pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`
- Reference post: https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864
