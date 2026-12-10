---
platform: general
level: medium
number: LC-200
time_complexity: easy O((R x C)^2) -> hard O(R x C)
space_complexity: easy O(R x C) -> hard O(R x C)
---

# Number of Islands

general (from Pramp / interview practice), medium, Data Structures & Algorithms. Business analogy: counting how many separate land parcels a zoning map contains, where parcels touching only at a corner belong to different owners.

## Problem

Given a 2D array `binaryMatrix` of `0`s and `1`s, return the number of islands of `1`s. Two `1` cells belong to the same island when they are neighbours on the same row or the same column; diagonal neighbours do not connect.

```go
func GetNumberOfIslands(binaryMatrix [][]int) int
```

Constraints (assumed): the grid is rectangular, `0 <= rows, cols`, `rows * cols <= 10^6`, every value is `0` or `1`.

Example:

```text
[0 1 0 1 0]
[0 0 1 1 1]
[1 0 0 1 0]
[0 1 1 0 0]
[1 0 1 0 1]
```

→ `6`: `{(0,1)}`, `{(0,3),(1,2),(1,3),(1,4),(2,3)}`, `{(2,0)}`, `{(3,1),(3,2),(4,2)}`, `{(4,0)}`, `{(4,4)}`.

## 解題口訣

> **口訣:** 逐列掃描網格見陸地先加一組, 只跟上方與左方陸地做 Union-Find 合併; 不遞迴也不改原陣列, 最後殘留集合數即島嶼數.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `Grid` over `[][]int` | read-only view of the matrix, flattens `(r,c)` to `r*cols+c` | one place owns bounds and indexing, so no other component can go out of range | `O(1)` per lookup |
| `UnionFind` (disjoint set, path halving + union by size) | a parent pointer per cell and the live set count | connectivity of an undirected graph is exactly what disjoint sets answer, with no recursion and no visited matrix | `O(α(n))` amortised per union / find, i.e. effectively `O(1)` |

## Solving Direction

- The grid is an undirected graph (cell = vertex, 4-neighbour land pair = edge); an island is a connected component.
- Iterative sweep instead of DFS/BFS: scan row-major and union each land cell only with its `up` and `left` land neighbours. Every edge is seen exactly once, and those two directions are never out of bounds for the first row / column once guarded.
- Invariant: after processing cell `(r,c)`, the set count equals the number of islands in the prefix of cells scanned so far.
- Answer = land cells − successful unions. A union between cells already in the same set does not decrement, which is what prevents duplicate counts.
- Time `O(R·C·α)` ≈ `O(R·C)`, space `O(R·C)` for parents; the input is never mutated. Recursive DFS is also `O(R·C)` but nests one frame per cell on a snake-shaped island (stack overflow in most languages at `10^6` cells), and "sink the island" variants destroy the input.

## Sub-problems

1. Bounds-safe cell access and flattening `(r,c)` to one index → `grid.go` (`Grid`: `Rows`, `Cols`, `IsLand`, `Index`), `O(1)` each.
2. Merge two cells' components and report whether they were separate → `union_find.go` (`UnionFind`: `Add`, `Find`, `Union`, `Sets`), `O(α(n))` amortised.
3. Row-major sweep that registers land and unions with up / left → `number_of_islands.go` (`GetNumberOfIslands`), `O(R·C)` composition only.

## Composition

`GetNumberOfIslands` wraps the matrix in a `Grid`, sizes a `UnionFind` to `Rows()*Cols()`, and for every land cell calls `Add`, then `Union` with `(r-1,c)` and `(r,c-1)` when `IsLand` says they are land; the result is `Sets()`. `UnionFind` knows nothing about grids; `Grid` knows nothing about components. Variants: 8-directional islands add the two upper diagonals to the neighbour list; "Number of Islands II" (land added online) reuses `UnionFind` unchanged and reports `Sets()` after each `Add`; "max island area" reads the size array in `UnionFind`.

## Edge Cases

- The platform example verbatim (`6`).
- Empty matrix and matrix with empty rows → `0`.
- All water → `0`; all land → `1`.
- Single cell `[[1]]` and `[[0]]`.
- Diagonal-only neighbours (checkerboard) count separately.
- U-shape where two arms only join at the bottom row (tests that a later union merges earlier separate sets).
- Single row and single column (first-row / first-column bounds).
- Input matrix is not mutated.
- `1000 x 1000` snake island finishes fast without stack overflow (guarded by `testing.Short()`).

## Related Problems

- [Roads and Libraries](../../hackerrank/roads_and_libraries/README.md): 探討無向圖連通塊劃分與基礎設施成本決策，對比本題以 Union-Find 掃描網格連通分量，該題展示了以 DFS/BFS 走訪圖邊統計連通塊大小的解法。

