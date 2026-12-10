---
platform: leetcode
level: medium
number: LC-735
time_complexity: easy O(N x N) -> hard O(N)
space_complexity: easy O(N) -> hard O(N)
---

# Asteroid Collision with Stationary Obstacles

- Platform: leetcode (LC-735 extension), level: medium
- Business analogy: In a 1D particle accelerator vacuum beamline or orbital lane, particles with momentum $>0$ travel right, particles with momentum $<0$ travel left, and stationary diagnostic probes ($=0$) remain fixed; upon impact, the larger particle annihilates the smaller one, while stationary probes are obliterated by any moving particle.

## Problem

Given an integer array `asteroids` representing particles/asteroids aligned on a single 1D axis:
- For each asteroid value:
  - `value > 0`: moves to the right at speed 1 with mass `|value|`.
  - `value < 0`: moves to the left at speed 1 with mass `|value|`.
  - `value == 0`: stationary obstacle at its position with mass 0.
- When two particles collide (occupy the same coordinate):
  - The particle with strictly larger mass `|value|` survives and continues moving along its initial heading.
  - If both particles have equal mass (`|value1| == |value2|`), both explode and disappear.
  - Since any moving particle has mass `|value| >= 1 > 0`, any moving particle encountering a stationary probe (`value == 0`) destroys the stationary probe and continues moving without losing momentum.
  - Particles moving in the same direction or diverging away from each other never collide.
  - Stationary probes never move and therefore never collide with each other.

Return an array representing the state of the asteroids after all collisions have resolved.

```go
func AsteroidCollision(asteroids []int) []int
```

### Constraints
- `0 <= len(asteroids) <= 10^5`
- `-1000 <= asteroids[i] <= 1000`

### Worked Example: `[10, 2, 0, -5]`

```mermaid
flowchart TD
    subgraph Initial["Initial Configuration: [10, 2, 0, -5]"]
        direction LR
        P0["Pos 0: +10 (-->)"]
        P1["Pos 1: +2 (-->)"]
        P2["Pos 2: 0 (Stationary)"]
        P3["Pos 3: -5 (<--)"]
    end
    subgraph Step1["Step 1: +2 Collides with 0"]
        direction LR
        C1["|+2| = 2 > |0| = 0: +2 annihilates 0 and continues right"]
    end
    subgraph Step2["Step 2: +2 Meets -5"]
        direction LR
        C2["|-5| = 5 > |+2| = 2: -5 destroys +2 and continues left"]
    end
    subgraph Step3["Step 3: +10 Meets -5"]
        direction LR
        C3["|+10| = 10 > |-5| = 5: +10 destroys -5 and continues right"]
    end
    Initial --> Step1
    Step1 --> Step2
    Step2 --> Step3
```

- Position 0 (+10) moves right, Position 1 (+2) moves right, Position 2 (0) stays, Position 3 (-5) moves left.
- `+2` hits `0`: since `|+2| > 0`, `0` is destroyed, `+2` keeps moving right.
- `+2` meets `-5`: `|-5| = 5 > |+2| = 2`, so `+2` explodes, `-5` keeps moving left.
- `+10` meets `-5`: `|+10| = 10 > |-5| = 5`, so `-5` explodes, `+10` survives.
- Result: `[10]`.

## 解題口訣

> **口訣:** 往右必入棧, 靜止遇右炸; 往左持續撞毀棧頂往右或靜止, 直到打贏入棧, 同歸於盡或遇左停手.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `[]int` survivorStack | LIFO stack of surviving asteroids | Allows newly arrived left-moving particles to sequentially collide with preceding right-moving or stationary elements | O(1) push/pop |
| `CollisionResolver` | Pairwise collision physics & rules | Encapsulates collision direction detection and mass comparison logic | O(1) per check |
| `AsteroidSimulator` | Stack state and simulation coordinator | Streams input asteroids, maintains invariant, and extracts survivors | O(N) total scan time, O(N) space |

## Solving Direction

- **Invariant**: At step `k`, the stack holds all asteroids in `asteroids[0..k]` that have survived all internal interactions so far, in left-to-right order.
- **Directional Classification**:
  - `asteroid > 0`: Moves right away from all previous survivors (which are left-moving, stationary, or right-moving at equal speed). Directly push to stack.
  - `asteroid == 0`: Stationary. If stack top is `> 0`, it is moving right towards this probe and destroys it immediately. Otherwise, the probe is safe from the left and pushed.
  - `asteroid < 0`: Moves left towards preceding elements. Repeatedly collides with right-moving (`> 0`) and stationary (`== 0`) elements on stack until destroyed, mutually annihilated, or stack top is left-moving (`< 0`)/empty.
- **Complexity**: Every asteroid is pushed at most once and popped at most once, giving optimal $O(N)$ time and $O(N)$ space. Naive step-by-step physical coordinate simulation would take $O(N \cdot \text{max\_coord})$ or $O(N^2)$, which TLEs.

## Sub-problems

1. Pairwise collision detection and mass resolution $\to$ `collision_resolver.go`, type `CollisionResolver`, `Resolve` $O(1)$.
2. Stack-based survivor tracking and collision replay $\to$ `asteroid_simulator.go`, type `AsteroidSimulator`, `Process` amortized $O(1)$.
3. Composition entry point and LeetCode API adapter $\to$ `asteroid_collision.go`, `AsteroidCollision`, $O(N)$ time, $O(N)$ space.

## Composition

```mermaid
flowchart TD
    Client["Client / Judge Call"] --> Entry["AsteroidCollision (asteroid_collision.go)"]
    Entry --> Simulator["AsteroidSimulator (asteroid_simulator.go)<br/>Stack-based Survivor Tracking"]
    Simulator --> Resolver["CollisionResolver (collision_resolver.go)<br/>Pairwise Collision Physics"]
```

`AsteroidCollision` builds an `AsteroidSimulator` and passes the slice through `Simulate`. The simulator delegates collision physics to `CollisionResolver`.

Variants:
- Standard LC-735 without zeros: `CollisionResolver` ignores stationary logic.
- Unequal speeds: replace stack with priority queue of collision timestamps.
- Mass loss / inelastic collision: modify `CollisionResolver` to return surviving particle with reduced mass.

## Edge Cases

- Platform examples verbatim: `[5, 10, -5] -> [5, 10]`, `[8, -8] -> []`, `[10, 2, -5] -> [10]`.
- Empty slice `[] -> []`.
- Pure stationary inputs: `[0] -> [0]`, `[0, 0, 0] -> [0, 0, 0]`.
- Stationary destroyed by right-moving: `[5, 0] -> [5]`, `[5, 0, 0] -> [5]`.
- Stationary destroyed by left-moving: `[0, -5] -> [-5]`, `[0, 0, -5] -> [-5]`.
- Moving away from stationary: `[-5, 0] -> [-5, 0]`, `[0, 5] -> [0, 5]`, `[-5, 0, 5] -> [-5, 0, 5]`.
- Head-on collision across stationary: `[5, 0, -5] -> []`, `[10, 0, -5] -> [10]`, `[5, 0, -10] -> [-10]`.
- Multiple stationary sandwiched: `[2, 0, 0, -5] -> [-5]`, `[5, 0, 0, -2] -> [5]`.
- Alternating survival: `[0, 5, 0, -2, 0] -> [0, 5]`, `[0, -2, 0, 2] -> [-2, 0, 2]`.
- Large scale input: $10^5$ elements to confirm $O(N)$ performance.
