# Heap / Priority Queue 梯次演進實作計畫 (Implementation Plan)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 在 `coding/` 模組中建立以 Heap / Priority Queue 為核心的由淺入深 6 題進階題庫（涵蓋 Easy, Medium, Hard 各 2 題），完成完整元件拆解、Mermaid 架構圖、單元測試、整合範例與命令列入口。

**Architecture:** 依循 `solving-coding-questions` 規範，每題獨立目錄，底層引用 `pkg/data_structure` 共用堆積結構（`ds.MaxHeap`、`ds.MinHeap`、`ds.PriorityQueue`），遵循單一職責原則將資料結構維護、業務調度與進入點分離，並提供可獨立編譯執行的 `main.go` 與 `example.go`。

**Tech Stack:** Go 1.22+, `container/heap`, `cmp`, `coding/pkg/data_structure` (`ds`)

## Global Constraints

- **Coding Standard**: 嚴禁無意義單字母命名（禁止使用 `n`, `c`, `x`, `u`, `v`, `k`, `m` 等），變數與參數名稱必須具備領域語意。
- **Directory Layout**: `<level>/<tag>/<question>/`，其中 `tag` 為 `leetcode`。
- **Package Name**: 題目目錄下所有 `.go` 檔案一律使用 `package main`。
- **Frontmatter**: `README.md` 開頭必須包含 YAML frontmatter（`platform`, `level`, `number`, `time_complexity`, `space_complexity`）。
- **Diagrams**: 流程與架構圖一律使用 Mermaid 代碼塊，嚴禁 ASCII art。
- **Dependencies**: 引用共用堆積套件 `import ds "coding/pkg/data_structure"`，不得手刻重複的 heap 邏輯。

---

### Task 1: LC-1046 Last Stone Weight (Easy)

**Files:**
- Create: `easy/leetcode/last_stone_weight/README.md`
- Create: `easy/leetcode/last_stone_weight/stone_smash.go`
- Create: `easy/leetcode/last_stone_weight/last_stone_weight.go`
- Create: `easy/leetcode/last_stone_weight/last_stone_weight_test.go`
- Create: `easy/leetcode/last_stone_weight/example.go`
- Create: `easy/leetcode/last_stone_weight/main.go`

**Interfaces:**
- Consumes: `ds.NewMaxHeap[int]() *ds.MaxHeap[int]`
- Produces: `LastStoneWeight(stoneWeights []int) int`, `NewStoneSmasher(stoneWeights []int) *StoneSmasher`

- [ ] **Step 1: 建立目錄與撰寫題目拆解文件 `README.md`**

包含 YAML frontmatter、Problem（含 Mermaid 碰撞流程圖）、Data Structures、Solving Direction、Sub-problems、Composition（含 Mermaid 組件圖）與 Edge Cases。

- [ ] **Step 2: 撰寫測試案例 `last_stone_weight_test.go`**

撰寫 Table-driven tests 測試單一石頭、空石頭、全相等等案例。

- [ ] **Step 3: 實作碰撞模擬核心 `stone_smash.go` 與進入點 `last_stone_weight.go`**

實作 `StoneSmasher` 結構體，利用 `ds.MaxHeap[int]` 每次彈出前兩大石頭並計算差額重新推入堆中。

- [ ] **Step 4: 實作整合示例 `example.go` 與命令列入口 `main.go`**

撰寫 `Example_integration()` 並標註 `// Output:` 預期結果，`main.go` 支援 `-example` 旗標。

- [ ] **Step 5: 驗證並提交**

執行：`go test -v ./easy/leetcode/last_stone_weight/...` 與 `go run ./easy/leetcode/last_stone_weight/...`，確認無誤後提交：
`git add easy/leetcode/last_stone_weight && git commit -m "feat(easy): add leetcode 1046 last stone weight"`

---

### Task 2: LC-506 Relative Ranks (Easy)

**Files:**
- Create: `easy/leetcode/relative_ranks/README.md`
- Create: `easy/leetcode/relative_ranks/rank_assigner.go`
- Create: `easy/leetcode/relative_ranks/relative_ranks.go`
- Create: `easy/leetcode/relative_ranks/relative_ranks_test.go`
- Create: `easy/leetcode/relative_ranks/example.go`
- Create: `easy/leetcode/relative_ranks/main.go`

**Interfaces:**
- Consumes: `ds.NewPriorityQueue[athleteScore](less)`
- Produces: `FindRelativeRanks(athleteScores []int) []string`, `NewRankAssigner(scores []int) *RankAssigner`

- [ ] **Step 1: 建立目錄與撰寫題目拆解文件 `README.md`**

定義 `athleteScore`（包含 `score` 與 `originalIndex`），說明利用自定義比較器的 PriorityQueue 降序排列。

- [ ] **Step 2: 撰寫測試案例 `relative_ranks_test.go`**

涵蓋 1 人、3 人、5 人以上以及獎牌名稱映射測試。

- [ ] **Step 3: 實作名次分配器 `rank_assigner.go` 與進入點 `relative_ranks.go`**

建立 `RankAssigner`，依序出堆並針對前三名回填 `"Gold Medal"`, `"Silver Medal"`, `"Bronze Medal"`，其餘回填名次字串。

- [ ] **Step 4: 實作整合示例 `example.go` 與命令列入口 `main.go`**

撰寫 `Example_integration()` 驗證索引回填順序與名次，`main.go` 支援 `-example` 旗標。

- [ ] **Step 5: 驗證並提交**

執行：`go test -v ./easy/leetcode/relative_ranks/...` 與 `go run ./easy/leetcode/relative_ranks/...`，確認無誤後提交：
`git add easy/leetcode/relative_ranks && git commit -m "feat(easy): add leetcode 506 relative ranks"`

---

### Task 3: LC-621 Task Scheduler (Medium)

**Files:**
- Create: `medium/leetcode/task_scheduler/README.md`
- Create: `medium/leetcode/task_scheduler/cooldown_tracker.go`
- Create: `medium/leetcode/task_scheduler/scheduler.go`
- Create: `medium/leetcode/task_scheduler/task_scheduler.go`
- Create: `medium/leetcode/task_scheduler/task_scheduler_test.go`
- Create: `medium/leetcode/task_scheduler/example.go`
- Create: `medium/leetcode/task_scheduler/main.go`

**Interfaces:**
- Consumes: `ds.NewMaxHeap[int]()`
- Produces: `LeastInterval(tasks []byte, cooldownInterval int) int`, `NewTaskScheduler(...)`

- [ ] **Step 1: 建立目錄與撰寫題目拆解文件 `README.md`**

說明 Max-Heap（可用頻次）與 FIFO Queue（冷卻中任務）的協調機制與 Mermaid 時序圖。

- [ ] **Step 2: 撰寫測試案例 `task_scheduler_test.go`**

測試案例包含相同任務重複冷卻、冷卻間隔為 0、以及任務豐富無需閒置等多種場景。

- [ ] **Step 3: 實作冷卻管理器 `cooldown_tracker.go`、調度核心 `scheduler.go` 與進入點 `task_scheduler.go`**

時間推進時，若冷卻佇列頭部到期則釋放回 Max-Heap；每次時鐘週期貪婪從 Max-Heap 選取最高頻任務執行。

- [ ] **Step 4: 實作整合示例 `example.go` 與命令列入口 `main.go`**

輸出各步驟的執行任務與時間週期，`main.go` 支援 `-example`。

- [ ] **Step 5: 驗證並提交**

執行：`go test -v ./medium/leetcode/task_scheduler/...` 與 `go run ./medium/leetcode/task_scheduler/...`，確認無誤後提交：
`git add medium/leetcode/task_scheduler && git commit -m "feat(medium): add leetcode 621 task scheduler"`

---

### Task 4: LC-1642 Furthest Building You Can Reach (Medium)

**Files:**
- Create: `medium/leetcode/furthest_building_you_can_reach/README.md`
- Create: `medium/leetcode/furthest_building_you_can_reach/resource_allocator.go`
- Create: `medium/leetcode/furthest_building_you_can_reach/furthest_building_you_can_reach.go`
- Create: `medium/leetcode/furthest_building_you_can_reach/furthest_building_you_can_reach_test.go`
- Create: `medium/leetcode/furthest_building_you_can_reach/example.go`
- Create: `medium/leetcode/furthest_building_you_can_reach/main.go`

**Interfaces:**
- Consumes: `ds.NewMinHeap[int]()`
- Produces: `FurthestBuilding(buildingHeights []int, brickCount int, ladderCount int) int`, `NewResourceAllocator(...)`

- [ ] **Step 1: 建立目錄與撰寫題目拆解文件 `README.md`**

說明貪婪預留（梯子入 Min-Heap）與動態磚塊置換（超額彈出最小爬升差）的策略設計。

- [ ] **Step 2: 撰寫測試案例 `furthest_building_you_can_reach_test.go`**

測試無落差前進、純梯子、純磚塊、磚塊不足提前終止等邊界。

- [ ] **Step 3: 實作資源分配器 `resource_allocator.go` 與進入點 `furthest_building_you_can_reach.go`**

逐棟建築遍歷，記錄爬升差，Min-Heap 超出梯子數量時彈出堆頂自磚塊扣除，磚塊小於零時回傳當前建築索引。

- [ ] **Step 4: 實作整合示例 `example.go` 與命令列入口 `main.go`**

展示梯子分配與磚塊置換歷程，`main.go` 支援旗標。

- [ ] **Step 5: 驗證並提交**

執行：`go test -v ./medium/leetcode/furthest_building_you_can_reach/...` 與 `go run ./medium/leetcode/furthest_building_you_can_reach/...`，確認無誤後提交：
`git add medium/leetcode/furthest_building_you_can_reach && git commit -m "feat(medium): add leetcode 1642 furthest building"`

---

### Task 5: LC-502 IPO (Hard)

**Files:**
- Create: `hard/leetcode/ipo/README.md`
- Create: `hard/leetcode/ipo/project_pool.go`
- Create: `hard/leetcode/ipo/ipo.go`
- Create: `hard/leetcode/ipo/ipo_test.go`
- Create: `hard/leetcode/ipo/example.go`
- Create: `hard/leetcode/ipo/main.go`

**Interfaces:**
- Consumes: `ds.NewMaxHeap[int]()`
- Produces: `FindMaximizedCapital(maxProjectCount int, initialCapital int, projectProfits []int, projectCapitals []int) int`

- [ ] **Step 1: 建立目錄與撰寫題目拆解文件 `README.md`**

說明資本排序門檻過濾 + Max-Heap 動態解鎖利潤的雙階設計與 Mermaid 狀態流轉。

- [ ] **Step 2: 撰寫測試案例 `ipo_test.go`**

包含初始資本無法啟動任何專案、專案數量少於 K、利潤滾動增長等極端情境。

- [ ] **Step 3: 實作專案池 `project_pool.go` 與進入點 `ipo.go`**

將專案依門檻資本升序排序，透過雙指針將符合當前資本的專案利潤推入 Max-Heap，每輪提取堆頂增加資本。

- [ ] **Step 4: 實作整合示例 `example.go` 與命令列入口 `main.go`**

展示資本滾動擴充與專案選取流程，`main.go` 支援 `-example` 旗標。

- [ ] **Step 5: 驗證並提交**

執行：`go test -v ./hard/leetcode/ipo/...` 與 `go run ./hard/leetcode/ipo/...`，確認無誤後提交：
`git add hard/leetcode/ipo && git commit -m "feat(hard): add leetcode 502 ipo"`

---

### Task 6: LC-857 Minimum Cost to Hire K Workers (Hard)

**Files:**
- Create: `hard/leetcode/minimum_cost_to_hire_k_workers/README.md`
- Create: `hard/leetcode/minimum_cost_to_hire_k_workers/worker_group.go`
- Create: `hard/leetcode/minimum_cost_to_hire_k_workers/minimum_cost_to_hire_k_workers.go`
- Create: `hard/leetcode/minimum_cost_to_hire_k_workers/minimum_cost_to_hire_k_workers_test.go`
- Create: `hard/leetcode/minimum_cost_to_hire_k_workers/example.go`
- Create: `hard/leetcode/minimum_cost_to_hire_k_workers/main.go`

**Interfaces:**
- Consumes: `ds.NewMaxHeap[int]()`
- Produces: `MincostToHireWorkers(workerQualities []int, workerWages []int, requiredWorkerCount int) float64`

- [ ] **Step 1: 建立目錄與撰寫題目拆解文件 `README.md`**

數學建模推導：固定當前員工為最高 ratio，總薪資為 `ratio * sum(quality)`。利用大小為 K 的 Max-Heap 維護最小 quality 總和。

- [ ] **Step 2: 撰寫測試案例 `minimum_cost_to_hire_k_workers_test.go`**

精確浮點數比對（誤差範圍小於 1e-5），覆蓋各類工人組合與極端 ratio 分佈。

- [ ] **Step 3: 實作工人管理池 `worker_group.go` 與進入點 `minimum_cost_to_hire_k_workers.go`**

按 ratio 排序，滑動掃描並維護大小為 K 的 Max-Heap，當滿員時計算並更新全域最小支出。

- [ ] **Step 4: 實作整合示例 `example.go` 與命令列入口 `main.go`**

輸出各工人比率掃描與淘汰過程，`main.go` 支援旗標。

- [ ] **Step 5: 驗證並提交**

執行：`go test -v ./hard/leetcode/minimum_cost_to_hire_k_workers/...` 與 `go run ./hard/leetcode/minimum_cost_to_hire_k_workers/...`，確認無誤後提交：
`git add hard/leetcode/minimum_cost_to_hire_k_workers && git commit -m "feat(hard): add leetcode 857 minimum cost to hire k workers"`

---

### Task 7: 專案導覽同步與全域驗證 (Project Sync & Global Verification)

**Files:**
- Modify: `README.md`

- [ ] **Step 1: 更新 `coding/README.md`**

在 `easy/leetcode/`、`medium/leetcode/`、`hard/leetcode/` 目錄樹中註冊新增的 6 道題目說明。

- [ ] **Step 2: 全專案驗證**

執行全域靜態分析與單元測試：
```bash
go vet ./...
go test -v ./...
go build ./...
```
確認 100% 通過且無任何警告或錯誤。

- [ ] **Step 3: 提交變更**

`git add README.md && git commit -m "docs: register heap progression question modules in readme"`
