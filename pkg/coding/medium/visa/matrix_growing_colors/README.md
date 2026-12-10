---
platform: general
level: medium
company: visa
time_complexity: easy O(S * R * C) -> hard O(R * C)
space_complexity: O(R * C)
---

# Matrix with Growing Colors

- Company: visa (CodeSignal OA / Technical Assessment), platform: general, level: medium
- Business analogy: In a distributed regional payment routing grid or mesh network, distinct clearing networks (color IDs) expand outward to occupy unassigned processing relays (`0`). When multiple competing networks attempt to claim the same unassigned relay simultaneously at the exact same tick, a collision occurs, neutralizing that node to prevent split-brain routing.

## Problem

You are given a 2D integer matrix `initialGrid` of size $R \times C$:

- `0` represents a neutral/vacant processing cell.
- Any integer $k > 0$ represents a distinct network color seed.

At each discrete time step $t$:

1. Every currently colored cell attempts to expand simultaneously into its 4-directional adjacent orthogonal neighbors (North, South, East, West).
2. If an unoccupied cell (`0`) is claimed by **exactly one** unique color, it transitions to that color.
3. If an unoccupied cell (`0`) is claimed by **two or more different** colors in the same step, a collision occurs: the cell remains neutral (`0`) and cannot be claimed by any party in that step.
4. Already occupied cells never change color.

The simulation halts when no further unoccupied cells can transition. Return the stabilized state of the matrix.

```go
func SimulateGrowingColors(initialGrid [][]int) [][]int
func SimulateGrowingColorsWithStepLimit(initialGrid [][]int, maximumStepLimit int) ([][]int, int)
func CountColorPopulations(grid [][]int) map[int]int
```

### Constraints

- $0 \le R, C \le 200$
- $0 \le \text{initialGrid}[r][c] \le 10^4$

### Simulation Flow

```mermaid
flowchart TD
    subgraph Step["Discrete Simulation Step"]
        Scan["Scan active colored cells at perimeter"] --> Collect["Identify candidate claims on vacant (0) cells"]
        Collect --> CheckCollision{"Number of claiming colors == 1?"}
        CheckCollision -- Yes --> ClaimCell["Cell assumes winning color"]
        CheckCollision -- No (Collision) --> Neutralize["Collision occurs: cell stays 0"]
    end
    ClaimCell --> Stability{"Any cells modified?"}
    Neutralize --> Stability
    Stability -- Yes --> Scan
    Stability -- No --> Terminate["Stabilized State Reached"]
```

### Worked Example: `initialGrid = [[1, 0, 0, 2], [0, 0, 0, 0], [0, 0, 0, 0]]`

```mermaid
flowchart LR
    subgraph T0["Step 0: Initial"]
        direction TB
        R0["1 . . 2"]
        R1[". . . ."]
        R2[". . . ."]
    end
    subgraph T1["Step 1: First Ring"]
        direction TB
        R0_1["1 1 2 2"]
        R1_1["1 . . 2"]
        R2_1[". . . ."]
    end
    subgraph T2["Step 2: Second Ring"]
        direction TB
        R0_2["1 1 2 2"]
        R1_2["1 1 2 2"]
        R2_2["1 . . 2"]
    end
    subgraph T3["Step 3: Stabilized"]
        direction TB
        R0_3["1 1 2 2"]
        R1_3["1 1 2 2"]
        R2_3["1 1 2 2"]
    end
    T0 --> T1 --> T2 --> T3
```

## 解題口訣

> **口訣:** 模擬同步多源 BFS 擴散: 每回合讓所有已著色格子對四鄰空格投出顏色主張, 僅當空格只被唯一顏色主張時才著色, 兩色以上碰撞則維持 `0` 直到全域穩定.
