# 規格文件：Heap / Priority Queue 演算法梯次演進 (Scheduling Simulation & Greedy Resource Allocation)

- 日期：2026-09-23
- 狀態：Approved
- 目標：以 **Heap / Priority Queue（堆積與優先隊列）** 為核心資料結構，從 Easy 到 Hard 建立完整的 6 題進階題庫，覆蓋排程模擬、資源置換、門檻過濾到比例約束的最佳化演算法演進。

---

## 1. 架構全景與進階演進 (Architecture Overview & Progression)

```mermaid
flowchart TD
    subgraph Easy["Level: Easy (基礎堆操作與屬性排序)"]
        E1["LC 1046: Last Stone Weight<br/>Max-Heap 兩兩對撞消減<br/>O(N log N) / O(N)"]
        E2["LC 506: Relative Ranks<br/>PriorityQueue 原始索引綁定與獎牌映射<br/>O(N log N) / O(N)"]
    end

    subgraph Medium["Level: Medium (多結構協同與動態貪婪置換)"]
        M1["LC 621: Task Scheduler<br/>Max-Heap 頻次排程 + FIFO 隊列冷卻<br/>O(N) / O(1)"]
        M2["LC 1642: Furthest Building You Can Reach<br/>Min-Heap 梯子大額預留 + 磚塊小額置換<br/>O(N log L) / O(L)"]
    end

    subgraph Hard["Level: Hard (雙階過濾與比率約束最佳化)"]
        H1["LC 502: IPO<br/>資本門檻排序過濾 + Max-Heap 利潤最大化<br/>O(N log N + K log N) / O(N)"]
        H2["LC 857: Minimum Cost to Hire K Workers<br/>薪資品質比率排序 + Max-Heap 品質滑動剔除<br/>O(N log N + N log K) / O(K)"]
    end

    Easy --> Medium --> Hard
```

---

## 2. 題目詳細規格與拆解 (Question Specifications)

### 2.1 Easy 題目

#### 1. LeetCode 1046 - Last Stone Weight
- **目錄**：`easy/leetcode/last_stone_weight/`
- **Frontmatter**：
  ```yaml
  ---
  platform: leetcode
  level: easy
  number: LC-1046
  time_complexity: easy O(N x N) -> hard O(N log N)
  space_complexity: easy O(1) -> hard O(N)
  ---
  ```
- **核心概念**：最大堆物理碰撞模擬。每次從堆中抽取最大兩顆石頭，計算差額，若大於零則重新入堆，直到堆中剩餘元素不大於一個。
- **使用元件**：`ds.MaxHeap[int]`
- **檔案組織**：
  - `stone_smash.go`: 碰撞模擬核心邏輯
  - `last_stone_weight.go`: Entry point 函式 `LastStoneWeight(stones []int) int`
  - `last_stone_weight_test.go`: 測試案例
  - `example.go`: 整合調用與預期輸出
  - `main.go`: 支援 `-example` 旗標的命令列入口

#### 2. LeetCode 506 - Relative Ranks
- **目錄**：`easy/leetcode/relative_ranks/`
- **Frontmatter**：
  ```yaml
  ---
  platform: leetcode
  level: easy
  number: LC-506
  time_complexity: easy O(N x N) -> hard O(N log N)
  space_complexity: easy O(N) -> hard O(N)
  ---
  ```
- **核心概念**：帶原始索引自定義結構體之優先隊列。運動員分數入堆排序，依序出堆並按前三名（Gold, Silver, Bronze）或名次序號回填字串切片。
- **使用元件**：`ds.PriorityQueue[athleteScore]`
- **檔案組織**：
  - `rank_assigner.go`: 獎牌與名次映射器
  - `relative_ranks.go`: Entry point 函式 `FindRelativeRanks(score []int) []string`
  - `relative_ranks_test.go`: 測試案例
  - `example.go`: 整合調用
  - `main.go`: 命令列入口

---

### 2.2 Medium 題目

#### 3. LeetCode 621 - Task Scheduler
- **目錄**：`medium/leetcode/task_scheduler/`
- **Frontmatter**：
  ```yaml
  ---
  platform: leetcode
  level: medium
  number: LC-621
  time_complexity: easy O(Time x 26) -> hard O(N)
  space_complexity: easy O(1) -> hard O(1)
  ---
  ```
- **核心概念**：冷卻時間限制下的 CPU 任務排程。利用 Max-Heap 始終優先調度剩餘頻次最高的任務；執行後若頻次仍大於零，則送入帶有解鎖時間戳的 FIFO Queue；時間片推進時檢查冷卻隊列並重新放回 Max-Heap。
- **使用元件**：`ds.MaxHeap[int]` + `cooldownQueue` (自定義 struct 或 slice)
- **檔案組織**：
  - `cooldown_tracker.go`: 冷卻隊列與時間推進管理
  - `scheduler.go`: 任務調度排程核心
  - `task_scheduler.go`: Entry point 函式 `LeastInterval(tasks []byte, cooldownInterval int) int`
  - `task_scheduler_test.go`: 測試案例
  - `example.go`: 整合調用
  - `main.go`: 命令列入口

#### 4. LeetCode 1642 - Furthest Building You Can Reach
- **目錄**：`medium/leetcode/furthest_building_you_can_reach/`
- **Frontmatter**：
  ```yaml
  ---
  platform: leetcode
  level: medium
  number: LC-1642
  time_complexity: easy O(N x L) -> hard O(N log L)
  space_complexity: easy O(1) -> hard O(L)
  ---
  ```
- **核心概念**：雙重資源的動態貪婪置換。預設所有攀爬落差皆由「梯子」承擔並推入 Min-Heap；當堆積元素數量超過梯子總數時，將當前最小的落差從堆頂彈出，改由「磚塊」支付；一旦磚塊耗盡且無法再前進，即為最遠可達建築。
- **使用元件**：`ds.MinHeap[int]`
- **檔案組織**：
  - `resource_allocator.go`: 梯子/磚塊動態置換分配器
  - `furthest_building_you_can_reach.go`: Entry point 函式 `FurthestBuilding(heights []int, brickCount int, ladderCount int) int`
  - `furthest_building_you_can_reach_test.go`: 測試案例
  - `example.go`: 整合調用
  - `main.go`: 命令列入口

---

### 2.3 Hard 題目

#### 5. LeetCode 502 - IPO (Capital Maximization)
- **目錄**：`hard/leetcode/ipo/`
- **Frontmatter**：
  ```yaml
  ---
  platform: leetcode
  level: hard
  number: LC-502
  time_complexity: easy O(K x N) -> hard O(N log N + K log N)
  space_complexity: easy O(1) -> hard O(N)
  ---
  ```
- **核心概念**：雙階過濾與滾動資本最大化。所有專案依所需最低資本由小到大排序；每輪決策前，將所有當前資本可解鎖之專案利潤推入 Max-Heap；每次從堆頂取出最大利潤注入資本。重複最多 K 次。
- **使用元件**：`ds.MaxHeap[int]`
- **檔案組織**：
  - `project_pool.go`: 專案門檻排序與合格專案轉移池
  - `ipo.go`: Entry point 函式 `FindMaximizedCapital(maxProjectCount int, initialCapital int, profits []int, capital []int) int`
  - `ipo_test.go`: 測試案例
  - `example.go`: 整合調用
  - `main.go`: 命令列入口

#### 6. LeetCode 857 - Minimum Cost to Hire K Workers
- **目錄**：`hard/leetcode/minimum_cost_to_hire_k_workers/`
- **Frontmatter**：
  ```yaml
  ---
  platform: leetcode
  level: hard
  number: LC-857
  time_complexity: easy O(N^2) -> hard O(N log N + N log K)
  space_complexity: easy O(N) -> hard O(K)
  ---
  ```
- **核心概念**：單價比率約束下的最小薪資團隊。依每個工人的 `wage/quality` 比率遞增排序；固定當前最高比率為基準時，總支出 = `基準比率 * sum(quality)`。為最小化總支出，利用大小為 K 的 Max-Heap 維護目前選定工人的 quality 總和，當滑動到更大比率時剔除 quality 最高的工人。
- **使用元件**：`ds.MaxHeap[int]`
- **檔案組織**：
  - `worker_group.go`: 工人比率排序與品質維護池
  - `minimum_cost_to_hire_k_workers.go`: Entry point 函式 `MincostToHireWorkers(quality []int, wage []int, requiredWorkerCount int) float64`
  - `minimum_cost_to_hire_k_workers_test.go`: 測試案例
  - `example.go`: 整合調用
  - `main.go`: 命令列入口

---

## 3. 共用資料結構套件依賴 (Shared DS Integration)

全題庫統一依賴：
```go
import ds "coding/pkg/data_structure"
```
使用結構：
- `ds.MaxHeap[T cmp.Ordered]`
- `ds.MinHeap[T cmp.Ordered]`
- `ds.PriorityQueue[T any]`

所有實作需滿足：
1. 嚴格禁止單字母無意義命名（如 `n`, `c`, `x`, `u`, `v`），一律採用語意明確之名稱（如 `workerCount`, `requiredWorkerCount`, `initialCapital`, `cooldownInterval` 等）。
2. 每題包含完整 Mermaid 架構與流程圖。
3. 支援 `main.go` `-example` 旗標與 default `all` 範例執行。

---

## 4. 驗證準則 (Verification Criteria)

1. **靜態分析**：`go vet ./...` 零錯誤與零 warning。
2. **單元測試**：`go test -v ./...` 所有題目測試 100% 通過。
3. **範例運行**：各題 `go run ./...` 能正常輸出範例結果。
4. **專案導覽同步**：更新 `coding/README.md`，新增 6 題條目。
