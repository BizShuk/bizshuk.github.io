---
platform: leetcode
level: hard
number: LC-502
time_complexity: easy O(K x N) -> hard O(N log N + K log N)
space_complexity: easy O(1) -> hard O(N)
---

# IPO (Capital Maximization)

LeetCode 502, hard, Heap / Priority Queue + Two Pointers. <https://leetcode.com/problems/ipo/>. Business analogy: 創投資本滾動擴張與最優回報決策引擎（Venture Capital Greedy Expansion Engine）——創投基金在 IPO 上市前擁有固定啟動資金 `initialCapital`，可在全市場專案中至多完成 `maxProjectCount` 個專案以極大化資產。每個專案有啟動最低門檻 `capital` 與回報純利潤 `profit`。最優策略為隨資本增長動態解鎖所有可負擔專案，並在每輪決策貪婪挑選回報利潤最高者進行投資。

## Problem

You are given `maxProjectCount` (maximum distinct projects you can complete), `initialCapital` (your initial funds), an integer array `projectProfits` of pure profits, and an integer array `projectCapitals` of minimum capital required to start each project.

Initially, you have `initialCapital` capital. When you finish a project, its pure profit will be added to your total capital.

Pick at most `maxProjectCount` distinct projects to maximize your final capital, and return the final maximized capital.

```go
func FindMaximizedCapital(maxProjectCount int, initialCapital int, projectProfits []int, projectCapitals []int) int
```

Constraints:
- `1 <= maxProjectCount <= 10^5`
- `0 <= initialCapital <= 10^9`
- `len(projectProfits) == len(projectCapitals)`
- `1 <= len(projectProfits) <= 10^5`
- `0 <= projectProfits[i] <= 10^4`
- `0 <= projectCapitals[i] <= 10^9`

Example: `maxProjectCount = 2, initialCapital = 0, projectProfits = [1, 2, 3], projectCapitals = [0, 1, 1]`
- Initially capital = 0: only project 0 (capital 0) can be started. Complete it, capital becomes 0 + 1 = 1.
- Now capital = 1: projects 1 and 2 (capital 1) can both be started. Max profit is project 2 (profit 3). Complete it, capital becomes 1 + 3 = 4.
- Completed 2 projects. Final maximized capital: `4`.

```mermaid
flowchart TD
    Start["初始資本: initialCapital"] --> SortStep["專案依所需資本升序排序: projects[by capital]"]
    SortStep --> LoopStart{"已完成專案 < maxProjectCount ?"}
    LoopStart -->|Yes| Unlock["掃描 projectCursor: 將所有 capitalReq <= currentCapital 之利潤推入 MaxHeap"]
    Unlock --> CheckHeap{"MaxHeap.Len() > 0 ?"}
    CheckHeap -->|No| Finished["無任何可投資專案，提前終止"]
    CheckHeap -->|Yes| Harvest["彈出 MaxHeap 堆頂 (最大利潤)<br/>currentCapital += profit"]
    Harvest --> LoopStart
    LoopStart -->|No| Finished
    Finished --> Result["回傳 final maximized capital"]
```

## 解題口訣

> **口訣:** 專案按啟動資本升序排好, 每輪用指針解鎖所有買得起的專案進 Max-Heap, 再彈出最大利潤滾動放大資本.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `investmentProject` | `{profit: int, capitalRequirement: int}` | 將利潤與資本門檻打包綁定，利於依資本排序與線性掃描 | `O(N)` space |
| `ds.MaxHeap[int]` | 當前資本門檻下所有「已解鎖可投資專案」之利潤 | 每次投資決策必須在所有可行專案中迅速選取利潤最大者 | 插入與彈出 `O(log N)` |
| `ProjectPool` | 封裝專案清單與雙指針解鎖歷程 | 職責分離：維護指針進度與候選堆積同步 | 遍歷 `O(N)` 總體 |

## Solving Direction

- **不變量 (Invariant)**：
  1. `projectCursor` 之前的專案皆已解鎖並將利潤送入 MaxHeap；
  2. `projectCursor` 之後的專案所需資本皆嚴格大於當前 `currentCapital`；
  3. MaxHeap 堆頂始終為當前資本可解鎖之最大純利潤。
- **雙階貪婪解法**：
  1. 將專案陣列按 `capitalRequirement` 升序排序。
  2. 重複進行最多 `maxProjectCount` 次決策：
     - 移動 `projectCursor`，將所有 `capitalRequirement <= currentCapital` 的專案之 `profit` 推入 MaxHeap。
     - 若 MaxHeap 為空，表示無專案可投，提前結束。
     - 彈出堆頂最大利潤，累積至 `currentCapital`。
- **複雜度**：
  - 排序時間：`O(N log N)`。
  - 堆操作：每個專案至多入堆出堆各一次，共 `O(N log N + K log N)`。
  - 總時間複雜度：`O(N log N + K log N)`，空間複雜度：`O(N)`。

## Sub-problems

1. 專案排序與解鎖池管理 -> `project_pool.go` (`ProjectPool.UnlockAffordable`, `ProjectPool.PopMaxProfit`), 總計 `O(N log N + K log N)`.
2. 進入點封裝 -> `ipo.go` (`FindMaximizedCapital`).
3. 示例展示 -> `example.go` (`Example_integration`).

## Composition

```mermaid
flowchart LR
    FindMaximizedCapital --> Pool["ProjectPool"]
    Pool --> SortedProjects["[]investmentProject (Sorted by Capital)"]
    Pool --> MaxHeap["ds.MaxHeap[int] (Available Profits)"]
    SortedProjects -.->|Unlock by Capital| MaxHeap
    MaxHeap -.->|Greedy Max Profit| Pool
```

## Edge Cases

- `initialCapital` 小於所有專案的門檻：MaxHeap 始終為空，直接回傳 `initialCapital`。
- 專案總數少於 `maxProjectCount`：完成所有能完成的專案後自然終止。
- 專案利潤為 0：合法數值，累積不增加資本。
- 所有專案資本門檻均為 0：所有專案一開始即解鎖，直接依利潤由大到小選取前 K 個。
