---
platform: leetcode
level: hard
company: google
number: LC-1293
time_complexity: easy O(4^(M x N)) -> hard O(M x N x K)
space_complexity: easy O(M x N) -> hard O(M x N x K)
---

# Shortest Path in a Grid with Obstacles Elimination (消除障礙物的網格最短路徑)

> **商業類比**：物流機器人與智慧倉儲路徑規劃——在佈滿臨時貨架（障礙物）的 $M \times N$ 網格倉庫中，機器人最多可請求調度移除 $K$ 個障礙物，求從左上角進貨口 $(0, 0)$ 抵達右下角出貨口 $(M-1, N-1)$ 的最少移動步數。

## Problem

給定一個大小為 $M \times N$ 的整數網格 `grid`，其中 `0` 代表空地、`1` 代表障礙物。每次移動可以向上、下、左、右四個方向走一格，且在整個路徑中**至多可消除 `maxEliminations` ($K$) 個障礙物**。

請回傳從左上角 `(0, 0)` 到右下角 `(M-1, N-1)` 的最短路徑步數；若無法抵達，回傳 `-1`。

### Signature

```go
func ShortestPath(grid [][]int, maxEliminations int) int
```

### Constraints

- $M = \text{len}(\text{grid})$，$N = \text{len}(\text{grid}[0])$
- $1 \le M, N \le 40$
- $0 \le K \le M \cdot N$
- `grid[row][col]` 為 `0` 或 `1`
- `grid[0][0] == grid[M-1][N-1] == 0`

### Worked Example

- `grid = [[0,0,0], [1,1,0], [0,0,0], [0,1,1], [0,0,0]]`, `maxEliminations = 1`
- 不消除任何障礙物的最短路徑長度為 `10`（需繞行）。
- 消除 `(1, 1)` 處的障礙物後，路徑 `(0,0) -> (0,1) -> (1,1)[消除] -> (2,1) -> (2,2) -> (3,2)...` 不優於消除 `(3, 2)` 或 `(1, 0)`；實際最優為消除 `(1, 0)`：`(0,0) -> (1,0)[消除] -> (2,0) -> (3,0) -> (4,0) -> (4,1) -> (4,2)`，共 `6` 步。
- 輸出：`6`

```mermaid
flowchart LR
    S["(0,0) k=1, step=0"] --> A["(1,0) Obstacle -> k=0, step=1"]
    A --> B["(2,0) k=0, step=2"]
    B --> C["(3,0) k=0, step=3"]
    C --> D["(4,0) k=0, step=4"]
    D --> E["(4,1) k=0, step=5"]
    E --> T["(4,2) Target, step=6"]
```

## 解題口訣

> **口訣:** 三維狀態 (列, 欄, 剩餘消除次數) 跑 BFS, 紀錄每格最大剩餘次數剪枝; 若配額夠走曼哈頓距離就直接回傳 M+N-2.

## Data Structures

| 資料結構 | 儲存內容 | 適用原因 | 操作時間複雜度 |
| --- | --- | --- | --- |
| `[]GridState` (FIFO Queue) | `(Row, Col, RemainingEliminations, Steps)` 三維搜尋狀態 | BFS 依步數層序擴展，首次抵達 `(M-1, N-1)` 即保證為全局最短步數 | 進出佇列均攤 $O(1)$ |
| `[][]int` (`bestRemaining`) | 到達 `(row, col)` 時歷史保留的「最大剩餘消除次數」 | 支配性剪枝（Dominance Pruning）：若新路徑到達同一格但剩餘消除次數 $\le$ 已知最大值，必定不優於舊路徑（舊路徑步數更短或相同，且資源更多） | 查詢與更新 $O(1)$ |

## Solving Direction

1. **曼哈頓距離快速剪枝（Fast Path）**：從 `(0, 0)` 到 `(M-1, N-1)` 的最短理論步數為 $M + N - 2$，沿途最多只會經過 $M + N - 3$ 個中間格子。若 `maxEliminations >= M + N - 2`，可直接無視所有障礙物直達終點，立即回傳 $M + N - 2$。
2. **三維狀態空間與支配性剪枝**：在 BFS 中，同一座標 `(row, col)` 可能因剩餘消除次數不同而需要重新造訪；但因為 BFS 步數單調遞增，只要先前已經用 `>= nextRem` 的剩餘次數到達過該格，後續任何以更少或相等剩餘次數到達的狀態都必然被支配（Dominated），可直接剪枝。
3. **為何普通 2D BFS / 回溯會失敗**：普通 2D `visited[row][col]` 會阻擋「繞近路但消耗較多消除次數」與「繞遠路但保留較多消除次數」兩種互斥權衡；而純 DFS 回溯在 $40 \times 40$ 網格上有 $O(4^{M \cdot N})$ 的指數爆炸。

## Sub-problems

1. **網格狀態與四向移動**：由 `GridState` 與 `GridNavigator`（`grid_state.go`）封裝座標邊界檢查與下一步狀態計算。
2. **支配性狀態剪枝器**：由 `StatePruner`（`state_pruner.go`）維護 `bestRemaining[row][col]`，以 $O(1)$ 判斷狀態是否值得入隊。
3. **三維狀態 BFS 求解器**：由 `ObstacleBFSSolver`（`obstacle_bfs_solver.go`）整合快速剪枝與層序 BFS 擴展，時間 $O(M \cdot N \cdot K)$。

## Composition

`ShortestPathSolver`（`shortest_path_with_obstacles_elimination.go`）組合 `GridNavigator`、`StatePruner` 與 `ObstacleBFSSolver`：

```mermaid
flowchart LR
    Entry["ShortestPathSolver (shortest_path_with_obstacles_elimination.go)"] --> BFS["ObstacleBFSSolver (obstacle_bfs_solver.go)"]
    BFS --> Nav["GridNavigator (grid_state.go)"]
    BFS --> Pruner["StatePruner (state_pruner.go)"]
```

## Edge Cases

- `1 x 1` 網格（起點即終點）：直接回傳 `0`。
- `maxEliminations >= rows + cols - 2`：觸發曼哈頓距離快速路徑，直接回傳 `rows + cols - 2`。
- `maxEliminations == 0`：退化為純 2D 網格最短路徑，無法通過任何 `1`。
- 障礙物完全封死且 `maxEliminations` 不足：回傳 `-1`。
- 空網格或維度為 0：防禦性回傳 `-1`。
