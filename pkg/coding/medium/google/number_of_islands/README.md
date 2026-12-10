---
platform: leetcode
level: medium
company: google
number: LC-200
time_complexity: O(R * C)
space_complexity: O(R * C)
---

# Number of Islands

- Business analogy: In a geospatial clustering service, count how many distinct contiguous land regions exist on a binary terrain grid.

## Problem

Given an `R x C` 2D grid of `'1'` (land) and `'0'` (water), count the total number of distinct islands.

- **Conditions**:
  - An island is formed by connecting adjacent `'1'` cells horizontally or vertically (4-directional; diagonals do not connect).
  - All four edges of the grid are surrounded by water.
  - Modifying `grid` in-place to mark visited cells is allowed.
- **Flow**:
  1. Scan every cell `(row, col)` in row-major order.
  2. When `grid[row][col] == '1'`, increment `islandCount` and launch flood-fill DFS.
  3. Flood-fill marks `grid[row][col] = '0'` and recurses on the 4 orthogonal neighbors within bounds.
- **What It Looks For**: An integer representing the total number of connected land components.

### Signature

```go
func NumIslands(grid [][]byte) int
```

### Constraints

- $1 \le R, C \le 300$
- `grid[row][col]` is `'0'` or `'1'`.

### Worked Example

Input: 4x5 grid with top-left `2x2` block, center `(2,2)`, and bottom-right `1x2` block.

```mermaid
flowchart LR
    S1["(0,0)='1' -> count=1, flood-fill sinks 2x2 block"] --> S2["(2,2)='1' -> count=2, flood-fill sinks (2,2)"]
    S2 --> S3["(3,3)='1' -> count=3, flood-fill sinks (3,3)-(3,4)"]
```

- Output: `3`.

## 解題口訣

> **口訣:** 掃描網格遇到陸地 `'1'` 就島數加一, 並啟動四方向 Flood-Fill 把相連陸地原地沉成 `'0'` 避免重複計算.

## Sub-problems

1. Grid Flood-Fill DFS -> `number_of_islands.go` (`NumIslands`), $O(R \cdot C)$ time, $O(R \cdot C)$ recursion stack worst-case.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `grid` (in-place) | marks visited land `'0'` | avoids allocating a separate `visited` matrix | $O(R \cdot C)$ stack worst-case |

## Solving Direction

- Sinking visited `'1'` cells in-place ensures each land cell is visited at most once across the entire scan.

## Composition

```mermaid
flowchart LR
    Client["main.go"] --> Entry["NumIslands"]
    Entry --> DFS["floodFill DFS"]
```

## Edge Cases

- Empty grid (`len(grid) == 0`): return `0`.
- All water or all land: returns `0` or `1` respectively.
