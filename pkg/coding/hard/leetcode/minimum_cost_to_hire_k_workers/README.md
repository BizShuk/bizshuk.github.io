---
platform: leetcode
level: hard
number: LC-857
time_complexity: easy O(N^2) -> hard O(N log N + N log K)
space_complexity: easy O(N) -> hard O(K)
---

# Minimum Cost to Hire K Workers

LeetCode 857, hard, Heap / Priority Queue + Greedy Math Modeling. <https://leetcode.com/problems/minimum-cost-to-hire-k-workers/>. Business analogy: 薪資品質比率約束下的最低總成本團隊僱用（Optimal Wage-to-Quality Ratio Hiring Team）——企業要在候選池中組成 `requiredWorkerCount` 人的專案團隊。為維持內部公平性，所有人必須按工作能力（`quality`）等比例支薪，且每人實領薪資不得低於其最低預期（`wage`）。最優策略為將工人依「單位品質期待比（`wage / quality`）」排序，以當前工人為基準比率上限，並在滑動隊列中利用最大堆淘汰品質耗費最大（最昂貴）的成員，以最小化團隊總支薪。

## Problem

There are `workerCount` workers. You are given two integer arrays `workerQualities` and `workerWages` where `workerQualities[i]` is the quality of the `i`-th worker and `workerWages[i]` is the minimum wage expectation for the `i`-th worker.

We want to hire exactly `requiredWorkerCount` workers to form a paid group. To hire a group of `requiredWorkerCount` workers, we must pay them according to the following rules:
1. Every worker in the paid group should be paid in the ratio of their quality compared to other workers in the paid group.
2. Every worker in the paid group must be paid at least their minimum wage expectation.

Return the least amount of money needed to form a paid group satisfying the above conditions. Answers within `10^-5` of the actual answer will be accepted.

```go
func MincostToHireWorkers(workerQualities []int, workerWages []int, requiredWorkerCount int) float64
```

Constraints:
- `workerCount == len(workerQualities) == len(workerWages)`
- `1 <= requiredWorkerCount <= workerCount <= 10^4`
- `1 <= workerQualities[i] <= 10^4`
- `1 <= workerWages[i] <= 10^4`

Example 1: `workerQualities = [10, 20, 5], workerWages = [70, 50, 30], requiredWorkerCount = 2`
- Ratios: `70/10 = 7.0`, `50/20 = 2.5`, `30/5 = 6.0`
- Sorted by ratio: worker 1 (2.5), worker 2 (6.0), worker 0 (7.0)
- Pay worker 1 and worker 2 with ratio 6.0: cost = `6.0 * (20 + 5) = 150.0`.
- Output: `105.0` (Pay worker 0 and worker 2: ratio 7.0, quality 10+5=15 -> 105.0)

```mermaid
flowchart TD
    Init["計算每位工人單位比率: ratio = wage / quality"] --> SortRatio["按 ratio 由小到大排序所有工人"]
    SortRatio --> LoopWorkers["依序走訪工人: 以當前 worker 為群體基準比率上限 (leader)"]
    LoopWorkers --> PushHeap["將當前 worker.quality 推入 MaxHeap<br/>currentTotalQuality += quality"]
    PushHeap --> CheckSize{"MaxHeap.Len() > requiredWorkerCount ?"}
    CheckSize -->|Yes| EvictLargest["彈出堆頂 (最大 quality) 淘汰<br/>currentTotalQuality -= largestQuality"]
    CheckSize -->|No| CheckFull{"MaxHeap.Len() == requiredWorkerCount ?"}
    EvictLargest --> CheckFull
    CheckFull -->|Yes| UpdateMin["計算花費: cost = currentTotalQuality * worker.ratio<br/>更新 minTotalCost"]
    CheckFull -->|No| NextWorker["繼續納入下一位工人"]
    UpdateMin --> NextWorker
    NextWorker --> LoopWorkers
    LoopWorkers --> Done["走訪結束，回傳 minTotalCost"]
```

## 解題口訣

> **口訣:** 工人依 wage/quality 比率升序走訪, 以當前工人為團隊最高費率基準, 同時用大小為 K 的 Max-Heap 淘汰最高 quality 以壓低總和.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `workerProfile` | `{quality: int, wage: int, ratio: float64}` | 儲存單一工人的能力、薪資與單位比率，便於排序 | `O(N)` space |
| `ds.MaxHeap[int]` | 當前選取的 `requiredWorkerCount` 位工人之 `quality` | 當前基準比率固定時，總薪資為 `ratio * sum(quality)`。為使總薪資最小，必須動態淘汰 quality 最大（最拉高總薪資）的成員 | 插入與淘汰 `O(log K)`，空間 `O(K)` |
| `WorkerGroup` | 封裝排序後的工人陣列與滑動視窗累積器 | 分離數學比率掃描邏輯與對外 API | `O(1)` space |

## Solving Direction

- **數學建模推導**：
  - 設選定團隊的薪資比率為 $R$。對團隊內任意工人 $i$，$R \ge \frac{w_i}{q_i}$。
  - 因此團隊的基準比率必須滿足 $R = \max_{i \in \text{team}} \frac{w_i}{q_i}$。
  - 團隊總支出為：
    $$\text{TotalCost} = \sum_{i \in \text{team}} R \cdot q_i = R \cdot \sum_{i \in \text{team}} q_i$$
- **貪婪滑動窗口**：
  1. 將所有工人依照 $\frac{w_i}{q_i}$ 升序排列。
  2. 依序將工人加入群體。當以工人 $j$ 為基準時，所有前置工人的比率皆小於等於 $R_j$。
  3. 利用大小為 $K$ 的 `MaxHeap` 保存工人的 `quality`。當工人數超過 $K$ 時，從 `MaxHeap` 彈出數值最大的 `quality`（即淘汰最拉高總成本的人員）。
  4. 當人數恰好為 $K$ 時，以當前 $R_j \times \sum q$ 計算候選成本並更新最小值。
- **複雜度**：
  - 排序時間：`O(N log N)`。
  - 滑動窗口堆積維護：`O(N log K)`。
  - 總時間複雜度：`O(N log N + N log K)`，空間複雜度：`O(N + K)`。

## Sub-problems

1. 工人資料裝配與比率排序 -> `worker_group.go` (`NewWorkerGroup`), `O(N log N)`.
2. 滑動視窗堆積維護與總支出最小化 -> `worker_group.go` (`WorkerGroup.ComputeMinimumCost`), `O(N log K)`.
3. 進入點封裝 -> `minimum_cost_to_hire_k_workers.go` (`MincostToHireWorkers`).
4. 示例展示 -> `example.go` (`Example_integration`).

## Composition

```mermaid
flowchart LR
    MincostToHireWorkers --> WorkerGroup
    WorkerGroup --> SortedWorkers["[]workerProfile (Sorted by Ratio)"]
    WorkerGroup --> QualityHeap["ds.MaxHeap[int] (Top-K Smallest Qualities)"]
    SortedWorkers -.->|Iterate Ratio Leader| QualityHeap
    QualityHeap -.->|Evict Max Quality| WorkerGroup
```

## Edge Cases

- `requiredWorkerCount == 1`：只需在所有工人中找出 `wage[i]` 最小者。
- `requiredWorkerCount == workerCount`：必須僱用所有人，基準比率等於全體最大比率。
- 所有工人品質相同：總成本直接取決於薪資比率最小的前 K 個人。
- 浮點數精度極限（允許 1e-5 誤差）。
