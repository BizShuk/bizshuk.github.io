---
platform: leetcode
level: easy
number: LC-1046
time_complexity: easy O(N x N) -> hard O(N log N)
space_complexity: easy O(1) -> hard O(N)
---

# Last Stone Weight

LeetCode 1046, easy, Heap / Priority Queue. <https://leetcode.com/problems/last-stone-weight/>. Business analogy: 物料回收與粉碎模擬器（Pairwise Collision Smashing Simulator）——每次由重型破碎機揀選場中最重的兩塊原料對撞，質量相同則完全碎裂銷毀，質量相異則保留差額殘渣重新回收至堆存區，直到場中最多剩餘一塊原料。

## Problem

You are given an array of integers `stoneWeights` where `stoneWeights[i]` is the weight of the `i`-th stone.

We play a game with the stones. On each turn, we choose the heaviest two stones and smash them together. Suppose the heaviest two stones have weights `firstWeight` and `secondWeight` with `firstWeight >= secondWeight`. The result of this smash is:

- If `firstWeight == secondWeight`, both stones are destroyed.
- If `firstWeight != secondWeight`, the stone of weight `secondWeight` is destroyed, and the stone of weight `firstWeight` has new weight `firstWeight - secondWeight`.

At the end of the game, there is at most one stone left. Return the weight of the last remaining stone. If there are no stones left, return `0`.

```go
func LastStoneWeight(stoneWeights []int) int
```

Constraints:

- `1 <= len(stoneWeights) <= 30`
- `1 <= stoneWeights[i] <= 1000`

Example: `stoneWeights = [2,7,4,1,8,1]`

- Combine `7` and `8` to get `1`, array becomes `[2,4,1,1,1]`
- Combine `2` and `4` to get `2`, array becomes `[2,1,1,1]`
- Combine `2` and `1` to get `1`, array becomes `[1,1,1]`
- Combine `1` and `1` to get `0`, array becomes `[1]`
- Result is `1`.

```mermaid
flowchart TD
    Start["初始石頭堆積: [2, 7, 4, 1, 8, 1]"] --> HeapInit["構建 MaxHeap: [8, 7, 4, 1, 2, 1]"]
    HeapInit --> Pop2["彈出最大兩顆: first=8, second=7"]
    Pop2 --> Smash1{"8 == 7 ?"}
    Smash1 -->|No| PushDiff1["推入差額 (8 - 7 = 1)"]
    PushDiff1 --> PopNext["繼續輪巡彈出前兩大..."]
    PopNext --> EndState["堆中剩餘 <= 1 顆石頭"]
    EndState --> Result["回傳最後重量 (1) 或 0"]
```

## 解題口訣

> **口訣:** 用 MaxHeap 維護當前所有石頭, 每輪彈出最重兩顆對撞; 若重量不等就把差額推回堆中, 直到剩 1 顆或空堆為止.

## Data Structures

| Structure         | Stores                   | Why it fits                                            | Cost                                   |
| ----------------- | ------------------------ | ------------------------------------------------------ | -------------------------------------- |
| `ds.MaxHeap[int]` | 當前未粉碎的所有石頭質量 | 每次操作皆需動態取得全域前兩大數值，並支援動態插入差額 | 構建 `O(N)`，每次彈出與插入 `O(log N)` |
| `StoneSmasher`    | 封裝堆實例與對撞步驟邏輯 | 分離模擬生命週期與進入點，提供單步除錯與檢視能力       | `O(1)` space                           |
| ---               | ---                      | ---                                                    | ---                                    |
| `ds.MaxHeap[int]` | 當前未粉碎的所有石頭質量 | 每次操作皆需動態取得全域前兩大數值，並支援動態插入差額 | 構建 `O(N)`，每次彈出與插入 `O(log N)` |
| `StoneSmasher`    | 封裝堆實例與對撞步驟邏輯 | 分離模擬生命週期與進入點，提供單步除錯與檢視能力       | `O(1)` space                           |

## Solving Direction

- **不變量 (Invariant)**：在每一輪碰撞前，MaxHeap 堆頂始終為當前存活質量最大的石頭。
- **貪婪策略**：每次無條件取出前兩大數值 `firstWeight` 與 `secondWeight`。若 `firstWeight > secondWeight`，將差額 `firstWeight - secondWeight` 重新 Push 進堆中。
- **終止條件**：當堆大小小於 2 時停止。若大小為 1 回傳堆頂，若為 0 回傳 0。
- **效能比較**：若每次使用排序再取前兩大，單輪時間為 `O(N log N)`，總時間為 `O(N^2 log N)`；改用 MaxHeap 則總時間為 `O(N log N)`，空間 `O(N)`。

## Sub-problems

1. 堆積構建與單步對撞模擬 -> `stone_smash.go` (`StoneSmasher.SmashStep`, `StoneSmasher.Simulate`), 單步 `O(log N)`。
2. 進入點封裝 -> `last_stone_weight.go` (`LastStoneWeight`), 總體 `O(N log N)` 時間與 `O(N)` 輔助空間。
3. 示例整合與流程追蹤 -> `example.go` (`Example_integration`)。

## Composition

```mermaid
flowchart LR
    Caller["Client / LastStoneWeight"] --> Smasher["StoneSmasher"]
    Smasher --> MaxHeap["ds.MaxHeap[int]"]
    MaxHeap -.->|Pop 2 max elements| Smasher
    Smasher -.->|Push difference| MaxHeap
```

## Edge Cases

- 單一石頭：`[5]` -> 直接回傳 `5`。
- 兩顆質量相同石頭：`[3, 3]` -> 對撞抵消回傳 `0`。
- 所有石頭質量相同且數量為奇數：`[2, 2, 2]` -> 回傳 `2`。
- 已排序遞增或遞減序列。
