---
platform: leetcode
level: medium
company: visa
number: LC-55
time_complexity: easy O(2^N) -> medium O(N^2) -> hard O(N)
space_complexity: easy O(N) -> hard O(1)
---

# Jump Game

- Company: visa (CodeChef Visa Interview Questions / Technical Assessment, Rating 1400), platform: leetcode, number: LC-55, level: medium
- Business analogy: In a multi-hop transactional payment network (e.g. VisaNet multi-gateway routing), a payment instruction packet traverses a chain of financial relay hubs. At each gateway `gatewayIndex`, its forwarding authorization quota `hopCapacities[gatewayIndex]` specifies the maximum downstream nodes it can leapfrog. If the packet encounters a network dead-zone where preceding hop quotas are insufficient to reach the next gateway, the transaction fails with a routing timeout. The routing engine must verify if the destination settlement gateway (the last index) is reachable from the origin hub.

## Problem

You are given an integer array `hopCapacities`. You are initially positioned at the array's first index (`0`), and each element in the array represents your maximum jump length at that position.

Return `true` if you can reach the last index, or `false` otherwise.

```go
func CanJump(hopCapacities []int) bool
```

### Constraints

- $1 \le \text{len(hopCapacities)} \le 10^4$
- $0 \le \text{hopCapacities}[i] \le 10^5$

### Architecture & Greedy Hop Boundary

```mermaid
flowchart LR
    subgraph Nodes["Gateway Indices"]
        N0["Index 0: cap=2"] --> N1["Index 1: cap=3"]
        N0 --> N2["Index 2: cap=1"]
        N1 --> N3["Index 3: cap=1"]
        N1 --> N4["Index 4: Destination"]
    end
    subgraph Tracker["Farthest Reach Horizon"]
        H0["maxReach at step 0 = 0 + 2 = 2"]
        H1["maxReach at step 1 = max(2, 1+3) = 4 (Target reached!)"]
    end
    N0 -.-> H0
    N1 -.-> H1
```

### Worked Examples

- `hopCapacities = [2, 3, 1, 1, 4]`:
  - Index 0: can jump up to index $0 + 2 = 2$.
  - Index 1: within reach ($1 \le 2$), can jump up to index $1 + 3 = 4$.
  - Index 4 is the last index, return `true`.

- `hopCapacities = [3, 2, 1, 0, 4]`:
  - Index 0: reach 3.
  - Index 1: reach $\max(3, 1+2) = 3$.
  - Index 2: reach $\max(3, 2+1) = 3$.
  - Index 3: reach $\max(3, 3+0) = 3$.
  - At index 4, `currentIndex (4) > maxReach (3)` -> unreachable, return `false`.

## 解題口訣

> **口訣:** 貪心維護目前可達最遠邊界 `maxReach`: 只要當前索引超過 `maxReach` 就斷路回傳 `false`, 否則不斷推遠邊界直到涵蓋終點.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `ReachabilityTracker` | `farthestReachableIndex` | Greedily maintains the upper boundary of reachable gateways | $O(N)$ time, $O(1)$ space |

## Solving Direction

- A naive backtracking search branches across all possible jump lengths, incurring exponential $O(2^N)$ time.
- Dynamic programming memoization tabulates reachability in $O(N^2)$ time.
- Optimal Greedy Observation: as we iterate forward through `currentIndex`, if `currentIndex > farthestReachableIndex`, the current node can never be reached, so iteration terminates immediately.
- Otherwise, update `farthestReachableIndex = max(farthestReachableIndex, currentIndex + hopCapacities[currentIndex])`.
- If `farthestReachableIndex >= targetDestinationIndex`, return `true` immediately.
- This achieves optimal $O(N)$ single-pass time and $O(1)$ auxiliary space.

## Sub-problems

1. Greedy frontier reachability tracker -> `reachability_tracker.go` (`ReachabilityTracker`), $O(N)$ time, $O(1)$ space.
2. Entry point exposing judge API -> `jump_game.go` (`CanJump`), $O(N)$.

## Composition

```mermaid
flowchart TD
    Client["Client / Judge API"] --> Entry["CanJump (Entry Point)"]
    Entry --> Tracker["ReachabilityTracker.Evaluate"]
    Tracker --> Loop["Iterate Gateway Indices"]
    Loop --> CheckBreak{"currentIndex > maxReach?"}
    CheckBreak -->|Yes| Fail["Return false"]
    CheckBreak -->|No| Update["Update maxReach"]
    Update --> TargetCheck{"maxReach >= lastIndex?"}
    TargetCheck -->|Yes| Success["Return true"]
    TargetCheck -->|No| Next["Advance Index"]
```

## Edge Cases

- Single element array (`[0]`): already at last index -> `true`.
- Zero capacity at start (`[0, 2, 3]`): cannot advance past index 0 -> `false`.
- Intermediate zero traps (`[3, 2, 1, 0, 4]`): trapped at zero index -> `false`.
- Over-jumping last index (`[5, 0, 0, 0]`): single jump leaps beyond end -> `true`.
