---
platform: general
level: medium
company: govtech
time_complexity: easy O(R x C) -> hard O(R x C)
space_complexity: easy O(R) -> hard O(R)
---

# Mars Rover

- Business analogy: In autonomous warehouse or planetary fleet orchestration, multiple rovers share a bounded rectangular grid and execute sequential command scripts (`L`, `R`, `M`). Each rover must rotate cleanly via modular heading arithmetic and never leave the grid or collide with another rover.

## Problem

Simulate one or more rovers navigating a rectangular plateau with bottom-left `(0, 0)` and top-right `(maxX, maxY)`.

- **Conditions**:
  - Headings are `N`, `E`, `S`, `W` (clockwise order).
  - Commands: `'L'` (turn 90° left), `'R'` (turn 90° right), `'M'` (move 1 cell forward in current heading).
  - **Part 1 (Single Rover)**: Execute commands within `(0..maxX, 0..maxY)` and report final `(x, y, heading)`.
  - **Part 2 (Multi-Rover Sequential)**: Rovers execute sequentially; `Plateau` tracks `occupiedPositions`. Moving out of bounds or into an occupied cell is blocked according to the chosen `CollisionPolicy` (`IgnoreBlockedMove` vs `AbortRoverOnBlock`).
- **Flow**:
  1. Initialize `Plateau` with `(maxX, maxY)` and register all initial rover positions in `occupiedPositions` (rejecting out-of-bounds or overlapping initial placements).
  2. For each rover sequentially, iterate through its command string:
     - `'L'` -> `(dirIdx + 3) % 4`
     - `'R'` -> `(dirIdx + 1) % 4`
     - `'M'` -> compute `nextPos`; if in bounds and unoccupied, update `Plateau` occupancy and rover position; otherwise apply `CollisionPolicy`.
  3. Return final rover states.
- **What It Looks For**: Final coordinates and headings of all rovers after sequential execution.

### Signature

```go
func SimulateRovers(maxX int, maxY int, specs []RoverSpec, policy CollisionPolicy) ([]RoverState, error)
```

### Constraints

- $0 \le \text{maxX}, \text{maxY} \le 10^4$
- Total commands across all rovers $\le 10^5$

### Worked Example

`maxX = 5, maxY = 5`:
- Rover 1 starts `(1, 2, N)`, commands `"LMLMLMLMM"` -> ends `(1, 3, N)`
- Rover 2 starts `(3, 3, E)`, commands `"MMRMMRMRRM"` -> ends `(5, 1, E)`

```mermaid
flowchart LR
    P["Plateau (0..5, 0..5)"] --> R1["Rover 1: (1,2,N) -> LMLMLMLMM -> (1,3,N)"]
    R1 --> Occ["occupiedPositions: {(1,3), (3,3)}"]
    Occ --> R2["Rover 2: (3,3,E) -> MMRMMRMRRM -> (5,1,E)"]
```

## 解題口訣

> **口訣:** 方向按順時針編號並用模運算 `(dir+1)%4` 與 `(dir+3)%4` 轉向, 移動前先於 Plateau 檢查邊界與佔用表再依碰撞策略處置.

## Sub-problems

1. Grid boundary and occupancy tracking -> `plateau.go` (`Plateau`), $O(1)$ per check/move, $O(R)$ space.
2. Rover heading rotation and step calculation -> `rover.go` (`Rover`), $O(1)$ per command.
3. Sequential fleet orchestration and collision policy -> `mars_rover.go` (`SimulateRovers`), $O(\sum |cmd|)$ time.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `map[Position]bool` (`occupied`) | Coordinates currently occupied by any rover | $O(1)$ collision check before committing `'M'` | $O(R)$ space, $O(1)$ lookup |
| `[4]Heading` + `[4]Position` deltas | `['N', 'E', 'S', 'W']` and unit step vectors | Eliminates `if-else` branching via `(dirIdx + 1) % 4` and `(dirIdx + 3) % 4` | $O(1)$ time & space |

## Solving Direction

- Hardcoding `if heading == 'N' ...` for turns and steps duplicates logic and is error-prone.
- Ordering headings clockwise in an array pairs modular arithmetic (`+1 % 4`, `+3 % 4`) with a parallel direction-delta table.
- Pre-registering all rovers on `Plateau` before movement ensures sequential rovers never step onto an idle rover waiting for its turn.

## Composition

```mermaid
flowchart LR
    Client["Client / Interviewer"] --> Entry["SimulateRovers"]
    Entry --> Plateau["Plateau (Bounds & Occupancy)"]
    Entry --> Rover["Rover (Heading & Step)"]
    Rover -->|NextPosition| Plateau
```

## Edge Cases

- Out-of-bounds initial rover position -> returns error.
- Two rovers initialized at the same coordinate -> returns error.
- Rover attempts to move beyond `0` or `maxX`/`maxY` -> blocked by boundary check.
- Second rover attempts to move into first rover's final position -> blocked by `occupiedPositions`.
- Invalid command character -> returns error.
