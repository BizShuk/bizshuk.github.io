---
platform: leetcode
level: medium
company: google
number: LC-174
time_complexity: O(R * C)
space_complexity: O(C)
---

# Dungeon Game

- Business analogy: Compute the minimum starting capital needed to traverse a risk/reward grid from top-left to bottom-right without ever dropping to zero or below.

## Problem

Given an `R x C` grid `dungeon` of integer health modifiers (negative = damage, positive = healing, zero = neutral), find the minimum initial health required to travel from `(0, 0)` to `(R-1, C-1)`.

- **Conditions**:
  - Movement is restricted to right `(row, col+1)` or down `(row+1, col)`.
  - Health must remain strictly `>= 1` at all times, including at `(0, 0)` and after applying `(R-1, C-1)`.
- **Flow**:
  1. Initialize a 1D rolling DP array `minHealth` of size `C + 1` with `+INF`, setting `minHealth[C-1] = 1`.
  2. Iterate `row` from `R-1` down to `0` and `col` from `C-1` down to `0`.
  3. At each cell, pick `nextMin = min(minHealth[col], minHealth[col+1])`, compute `required = nextMin - dungeon[row][col]`, and clamp `minHealth[col] = max(1, required)`.
- **What It Looks For**: The minimum integer initial health (`>= 1`) needed at `(0, 0)`.

### Signature

```go
func CalculateMinimumHP(dungeon [][]int) int
```

### Constraints

- $1 \le R, C \le 200$
- $-1000 \le \text{dungeon}[row][col] \le 1000$

### Worked Example

Input: `dungeon = [[-2,-3,3],[-5,-10,1],[10,30,-5]]`

```mermaid
flowchart LR
    End["(2,2) val=-5 -> need max(1, 1-(-5))=6"] --> Up["(1,2) val=1 -> need max(1, 6-1)=5"]
    Up --> Top["Propagates backwards to (0,0) -> minHealth[0]=7"]
```

- Output: `7`.

## 解題口訣

> **口訣:** 從終點倒推回起點, 每格所需最低血量等於 min(右, 下) 扣掉本格補損後與 1 取 max, 確保全程活著.

## Sub-problems

1. Reverse 1D Rolling DP -> `dungeon_game.go` (`CalculateMinimumHP`), $O(R \cdot C)$ time, $O(C)$ space.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `minHealth` | `[]int` rolling 1D DP | minimum HP needed upon entering cell `(row, col)` | $O(C)$ space |

## Solving Direction

- Forward DP fails because a path with higher current HP might have a worse historical minimum; reverse DP has optimal substructure because future requirements depend only on the next cell.

## Composition

```mermaid
flowchart LR
    Client["main.go"] --> Entry["CalculateMinimumHP"]
    Entry --> DP["1D Rolling minHealth []int"]
```

## Edge Cases

- Positive orb at start or end: initial HP is still clamped to at least `1`.
- Single cell grid: `max(1, 1 - dungeon[0][0])`.
