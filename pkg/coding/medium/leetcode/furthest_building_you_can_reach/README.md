---
platform: leetcode
level: medium
number: LC-1642
time_complexity: easy O(N x L) -> hard O(N log L)
space_complexity: easy O(1) -> hard O(L)
---

# Furthest Building You Can Reach

LeetCode 1642, medium, Heap / Priority Queue. <https://leetcode.com/problems/furthest-building-you-can-reach/>. Business analogy: 雙重資源決策的最佳化前進（Obstacle Traversal with Hybrid Resources）——在面對一系列不同落差的障礙跨越時，團隊擁有「定額消耗品（磚塊，依落差等量扣除）」與「無敵萬用券（梯子，無論多高落差均消耗一張）」。最優策略是預設所有落差皆使用梯子，當梯子數量耗盡時，動態將歷史上「最小落差」的梯子贖回並改以磚塊支付，以保留梯子對抗未來更大的高峰。

## Problem

You are given an integer array `buildingHeights` representing the heights of buildings, an integer `brickCount`, and an integer `ladderCount`.

You start your journey from building `0` and move to the next building by possibly using bricks or ladders.

While moving from building `currentBuildingIndex` to building `currentBuildingIndex + 1`:

- If `buildingHeights[currentBuildingIndex] >= buildingHeights[currentBuildingIndex + 1]`, you do not need a ladder or bricks.
- If `buildingHeights[currentBuildingIndex] < buildingHeights[currentBuildingIndex + 1]`, you have to use either one ladder or `(buildingHeights[currentBuildingIndex + 1] - buildingHeights[currentBuildingIndex])` bricks.

Return the furthest building index (0-indexed) you can reach if you use the given ladders and bricks optimally.

```go
func FurthestBuilding(buildingHeights []int, brickCount int, ladderCount int) int
```

Constraints:

- `1 <= len(buildingHeights) <= 10^5`
- `1 <= buildingHeights[i] <= 10^6`
- `0 <= brickCount <= 10^9`
- `0 <= ladderCount <= len(buildingHeights)`

Example: `buildingHeights = [4, 2, 7, 6, 9, 14, 12], brickCount = 5, ladderCount = 1`

- 4 -> 2: Downhill, 0 cost (reach index 1)
- 2 -> 7: Climb 5, use ladder (min-heap: [5])
- 7 -> 6: Downhill, 0 cost (reach index 3)
- 6 -> 9: Climb 3, ladder heap size > 1 -> pop min climb (3), pay with 3 bricks (bricks left: 2). Ladder covers 5.
- 9 -> 14: Climb 5, ladder heap size > 1 -> pop min climb (5), pay with 5 bricks (bricks left: -3 < 0) -> Stop at index 4!
- Output: `4`

```mermaid
flowchart TD
    Step["遭遇建築攀爬落差: climbHeight > 0"] --> PushLadder["推入 MinHeap (假設使用梯子)"]
    PushLadder --> CheckHeap{"MinHeap.Len() > ladderCount ?"}
    CheckHeap -->|No| Advance["梯子名額充裕，順利前進至下一棟"]
    CheckHeap -->|Yes| EjectMin["彈出堆頂 (歷史最小爬升差) 改扣磚塊"]
    EjectMin --> CheckBricks{"remainingBricks >= 0 ?"}
    CheckBricks -->|Yes| Advance
    CheckBricks -->|No| Halt["磚塊透支！無法抵達下一棟，終止並回傳目前建築索引"]
```

## 解題口訣

> **口訣:** 遇到爬升先當用梯子丟進 MinHeap; 梯子不夠時彈出最小落差改扣磚塊, 磚塊透支即止步.

## Data Structures

| Structure           | Stores                           | Why it fits                                                                    | Cost                                                 |
| ------------------- | -------------------------------- | ------------------------------------------------------------------------------ | ---------------------------------------------------- |
| `ds.MinHeap[int]`   | 當前由「梯子」承擔的所有爬升落差 | 堆頂始終為當前梯子承擔中最小的落差，超額時能以 `O(log L)` 精確贖回並轉嫁給磚塊 | 空間 `O(ladderCount)`，每次置換 `O(log ladderCount)` |
| `ResourceAllocator` | 封裝資源計算與建築探勘狀態       | 分離貪婪資源決策邏輯與題目進入點                                               | `O(1)` space                                         |

## Solving Direction

- **不變量 (Invariant)**：在遍歷至任何一棟建築時，MinHeap 內保存著「當前所有攀爬落差中最大的 `ladderCount` 個」；其餘較小的落差均已從磚塊總量中抵扣。
- **動態置換貪婪法則**：
    1. 每當 `climbHeight > 0`，先推入 `minHeap`。
    2. 若 `minHeap.Len() > ladderCount`，說明梯子不足以覆蓋所有落差，彈出當前最小落差 `smallestClimb := minHeap.Pop()`，並從磚塊扣除 `remainingBricks -= smallestClimb`。
    - **動態置換貪婪法則**：
        1. 每當 `climbHeight > 0`，先推入 `minHeap`。
        2. 若 `minHeap.Len() > ladderCount`，說明梯子不足以覆蓋所有落差，彈出當前最小落差 `smallestClimb := minHeap.Pop()`，並從磚塊扣除 `remainingBricks -= smallestClimb`。
        3. 若 `remainingBricks < 0`，表示即便梯子已全數用於最大高差，剩餘磚塊仍不足以支付最小差額，無法跨越至下一棟，立即回傳當前索引。
- 若完整走訪所有建築未透支，回傳最後一棟索引 `len(buildingHeights) - 1`。
- 總時間複雜度為 `O(N log L)`，空間為 `O(L)`。

## Sub-problems

1. 資源動態置換分配器 -> `resource_allocator.go` (`ResourceAllocator.CanAdvance`), 單步 `O(log L)`。
2. 進入點封裝 -> `furthest_building_you_can_reach.go` (`FurthestBuilding`), 總體 `O(N log L)`。
3. 示例展示 -> `example.go` (`Example_integration`).

## Composition

```mermaid
flowchart LR
    FurthestBuilding --> Allocator["ResourceAllocator"]
    Allocator --> MinHeap["ds.MinHeap[int]<br/>(Ladder Covered Climbs)"]
    MinHeap -.->|Evict smallest climb| Allocator
    Allocator -.->|Deduct bricks| BrickPool["remainingBricks"]
```

## Edge Cases

- 梯子數量大於等於總建築數：梯子無限，直接抵達最後一棟。
- 磚塊為 0 且梯子為 0：只要遇到任何上坡立即終止。
- 全程平坦或下坡：完全不消耗任何資源抵達最後一棟。
- 只有 1 棟建築：直接回傳索引 `0`。
