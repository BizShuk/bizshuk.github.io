---
platform: leetcode
level: easy
number: LC-506
time_complexity: easy O(N x N) -> hard O(N log N)
space_complexity: easy O(N) -> hard O(N)
---

# Relative Ranks

LeetCode 506, easy, Heap / Priority Queue. <https://leetcode.com/problems/relative-ranks/>. Business analogy: 運動賽會即時獎牌榜與名次分配器（Athletic Leaderboard & Medal Assignment）——將所有運動員的得分載入優先隊列中，分數最高者依序頒發金、銀、銅牌，其餘選手則根據完賽名次序號填發成績單。

## Problem

You are given an integer array `athleteScores` of size `athleteCount`, where `athleteScores[i]` is the score of the `i`-th athlete in a competition. All the scores are guaranteed to be unique.

The athletes are placed based on their scores, where the 1st place athlete has the highest score, the 2nd place athlete has the 2nd highest score, and so on. The placement of each athlete determines their rank:

- The 1st place athlete's rank is `"Gold Medal"`.
- The 2nd place athlete's rank is `"Silver Medal"`.
- The 3rd place athlete's rank is `"Bronze Medal"`.
- For the 4th place to the `athleteCount`-th place athlete, their rank is their placement number (i.e., the `x`-th place athlete's rank is `"x"`).

Return an array `ranks` of size `athleteCount` where `ranks[i]` is the rank of the `i`-th athlete.

```go
func FindRelativeRanks(athleteScores []int) []string
```

Constraints:

- `1 <= len(athleteScores) <= 10^4`
- `0 <= athleteScores[i] <= 10^6`
- All scores are unique.

Example 1: `athleteScores = [5, 4, 3, 2, 1]` -> `["Gold Medal", "Silver Medal", "Bronze Medal", "4", "5"]`
Example 2: `athleteScores = [10, 3, 8, 9, 4]` -> `["Gold Medal", "5", "Bronze Medal", "Silver Medal", "4"]`

```mermaid
flowchart TD
    Scores["輸入分數: [10, 3, 8, 9, 4]"] --> Enqueue["裝配 athleteScore{score, originalIndex} 入優先隊列"]
    Enqueue --> PQ["PriorityQueue (Max Heap by score)"]
    PQ --> Pop1["出隊 Rank 1: score=10, idx=0 -> 'Gold Medal'"]
    PQ --> Pop2["出隊 Rank 2: score=9,  idx=3 -> 'Silver Medal'"]
    PQ --> Pop3["出隊 Rank 3: score=8,  idx=2 -> 'Bronze Medal'"]
    PQ --> Pop4["出隊 Rank 4: score=4,  idx=4 -> '4'"]
    PQ --> Pop5["出隊 Rank 5: score=3,  idx=1 -> '5'"]
    Pop1 --> Output["回填陣列: ['Gold Medal', '5', 'Bronze Medal', 'Silver Medal', '4']"]
    Pop2 --> Output
    Pop3 --> Output
    Pop4 --> Output
    Pop5 --> Output
```

## 解題口訣

> **口訣:** 把 (score, originalIndex) 放進 MaxHeap (或依分數降序排序), 依序彈出並按名次填入金銀銅牌或數字字串回填到原索引位置.

## Data Structures

| Structure                        | Stores                                      | Why it fits                                     | Cost                                 |
| -------------------------------- | ------------------------------------------- | ----------------------------------------------- | ------------------------------------ |
| `athleteScore`                   | 選手分數 `score` 與原始索引 `originalIndex` | 排序後需將名次字串精確回填至原始陣列位置        | `O(1)` space                         |
| `ds.PriorityQueue[athleteScore]` | 按分數由高至低排列之優先隊列                | 支援依序取出最高分選手，時間複雜度 `O(N log N)` | 構建 `O(N log N)`，出隊 `O(N log N)` |
| `RankAssigner`                   | 負責封裝獎牌稱號常數與排名指派邏輯          | 單一職責分離演算法規則與資料結構操作            | `O(1)` space                         |

## Solving Direction

- **不變量 (Invariant)**：優先隊列的頂端始終是剩餘未結算選手中分數最高者。
- **名次映射**：依序從隊列中 `Pop()`，當前彈出次數即為名次 `placement = 1, 2, ...`。
    - `placement == 1`: `"Gold Medal"`
    - `placement == 2`: `"Silver Medal"`
    - `placement == 3`: `"Bronze Medal"`
    - `placement == 2`: `"Silver Medal"`
    - `placement == 3`: `"Bronze Medal"`
    - `placement > 3`: `strconv.Itoa(placement)`
- 將字串指派至 `ranks[current.originalIndex]`。
- 總時間複雜度為 `O(N log N)`，空間複雜度為 `O(N)`。

## Sub-problems

1. 獎牌對照與名次回填 -> `rank_assigner.go` (`RankAssigner.AssignRanks`), `O(N log N)`.
2. 進入點封裝 -> `relative_ranks.go` (`FindRelativeRanks`).
3. 示例展示 -> `example.go` (`Example_integration`).

## Composition

```mermaid
flowchart LR
    Caller["FindRelativeRanks"] --> Assigner["RankAssigner"]
    Assigner --> PQ["ds.PriorityQueue[athleteScore]"]
    PQ -.->|Pop in descending order| Assigner
    Assigner --> Result["[]string (Indexed)"]
```

## Edge Cases

- 選手僅有 1 人：`[100]` -> `["Gold Medal"]`。
- 選手僅有 2 人：`[10, 20]` -> `["Silver Medal", "Gold Medal"]`。
- 選手僅有 3 人：前三名恰好包辦三面獎牌。
- 分數已由大到小排序或由小到大排序。
- 大規模數量（例如 10,000 位選手）。
