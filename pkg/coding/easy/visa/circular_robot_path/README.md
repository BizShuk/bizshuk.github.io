---
platform: leetcode
level: easy
company: visa
number: LC-1041
time_complexity: easy O(N) -> hard O(N)
space_complexity: easy O(1) -> hard O(1)
---

# Circular Robot Path

- Company: visa (CodeChef Visa Interview Questions / Technical Assessment, Rating 1080), platform: leetcode, number: LC-1041, level: medium
- Business analogy: In physical security and automated cash vault surveillance, autonomous automated guided vehicles (AGVs) execute patrol routines designated by command strings (`G` for advance, `L` for 90-degree left rotation, `R` for 90-degree right rotation). Repeating this navigation string continuously in an infinite cycle must maintain the AGV within a strictly bounded security perimeter to avoid perimeter breach or runaway collision with vault infrastructure. The system must verify whether the patrol path forms a closed, bounded trajectory.

## Problem

On an infinite plane, a robot initially stands at coordinates `(0, 0)` facing **North**. The robot receives a sequence of instructions:

- `'G'`: Go straight 1 unit.
- `'L'`: Turn 90 degrees to the left (counter-clockwise).
- `'R'`: Turn 90 degrees to the right (clockwise).

The robot performs the `instructions` string repeatedly in an infinite loop. Return `true` if and only if there exists a circle in the plane such that the robot never leaves the circle.

```go
func IsRobotBounded(instructions string) bool
```

### Constraints

- $1 \le \text{len(instructions)} \le 100$
- `instructions[i]` is `'G'`, `'L'`, or `'R'`.

### Architecture & Directional Simulation

```mermaid
stateDiagram-v2
    direction LR
    North: North (0, +1)
    East: East (+1, 0)
    South: South (0, -1)
    West: West (-1, 0)

    North --> East: 'R'
    East --> South: 'R'
    South --> West: 'R'
    West --> North: 'R'

    North --> West: 'L'
    West --> South: 'L'
    South --> East: 'L'
    East --> North: 'L'
```

### Worked Examples

- `instructions = "GGLLGG"`:
  - Move 2 units North -> `(0, 2)`.
  - Turn Left twice -> Facing South.
  - Move 2 units South -> `(0, 0)`.
  - Robot returns to origin after 1 cycle -> `true`.

- `instructions = "GG"`:
  - Move 2 units North -> `(0, 2)`.
  - Facing North.
  - Every cycle drifts 2 units North towards $+\infty$ -> `false`.

- `instructions = "GL"`:
  - `(0, 0)` North -> `(0, 1)` West.
  - Ending facing West.
  - Repeating 4 cycles returns to `(0, 0)` facing North -> `true`.

## 解題口訣

> **口訣:** 只需完整模擬一輪指令後的位移與朝向: 只要回到原點 (0, 0), 或結束時不再朝北 (方向有偏轉), 經過最多 4 輪必成閉環.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `Direction` | Heading state (0=N, 1=E, 2=S, 3=W) | Vector delta table and rotational transitions | $O(1)$ operations |
| `RobotSimulator` | `(posX, posY, currentDirection)` | Simulates single instruction cycle | $O(N)$ time, $O(1)$ space |

## Solving Direction

- Let the robot start at `(0, 0)` facing North and execute the instructions exactly once.
- Let final coordinate be $(x, y)$ and final orientation be $D$.
- **Condition for bounded trajectory**:
  1. The robot ends at $(0, 0)$: repeating the loop keeps it cycling through the exact same polygon.
  2. The robot does NOT face North ($D \ne \text{North}$):
     - If $D = \text{South}$ (180° turn): executing a 2nd cycle yields displacement $- (x, y)$, bringing the robot exactly back to $(0, 0)$ and North.
     - If $D = \text{East}$ or $\text{West}$ (90° turn): executing 4 cycles forms a symmetric 4-fold closed loop with net displacement $(0, 0)$ and North orientation.
- The **only** way the robot drifts to infinity is if it finishes not at $(0, 0)$ AND still facing North ($x \ne 0 \lor y \ne 0$ with $D = \text{North}$).
- Hence, `IsBounded = (x == 0 && y == 0) || (D != North)`.
- Runs in $O(N)$ time and $O(1)$ auxiliary space.

## Sub-problems

1. Direction and coordinate transformation -> `direction.go` (`Direction`), $O(1)$.
2. Position and rotation simulator -> `robot_simulator.go` (`RobotSimulator`), $O(N)$ time, $O(1)$ space.
3. Entry point wiring judge signature -> `circular_robot_path.go` (`IsRobotBounded`), $O(N)$.

## Composition

```mermaid
flowchart TD
    Client["Client / Judge API"] --> Entry["IsRobotBounded (Entry Point)"]
    Entry --> Sim["RobotSimulator.SimulateCycle"]
    Sim --> DirDelta["Direction.Delta / Turn"]
    Sim --> Check{"(x==0 && y==0) || dir!=North"}
    Check -->|Yes| TrueOutput["Return true (Bounded)"]
    Check -->|No| FalseOutput["Return false (Unbounded)"]
```

## Edge Cases

- Pure rotation (`"LLLL"`, `"RR"`): returns `true` (displacement = `(0, 0)`).
- Straight trajectory (`"G"`, `"GG"`): returns `false` (drifts to infinity facing North).
- Single 90-degree turn with step (`"GL"`): returns `true` (closed loop in 4 cycles).
- 180-degree turn with step (`"GLGRG"`): net direction evaluated cleanly.
