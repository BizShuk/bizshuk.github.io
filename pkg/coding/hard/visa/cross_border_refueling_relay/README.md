---
platform: leetcode
level: hard
company: visa
number: LC-871
time_complexity: easy O(N x N) -> hard O(N log N)
space_complexity: O(N)
---

# Cross-Border Payment Settlement Relays with Reserve Replenishment

- Company: visa (CodeSignal OA Task 4 / Technical Assessment), platform: leetcode, number: LC-871, level: hard
- Business analogy: In a multi-hop cross-border payment settlement network (e.g. Visa B2B Connect or multi-currency clearing corridor), a high-value payment transaction batch originates with an initial liquidity buffer `startFuel` and must reach a final target clearing amount `target`. Along the settlement route lie regional settlement relays `stations[i] = [distance_i, reserve_i]`. Each unit of distance traversed consumes 1 unit of liquidity. If the transaction runs out of liquidity before reaching the next station or destination, it must draw liquidity reserves from previously passed intermediate stations. To minimize multi-party settlement clearing overhead and fees, determine the **minimum number of relay stations** where liquidity replenishment must be executed to successfully settle the transaction.

## Problem

A car travels toward a target destination located `target` miles east of the starting position.

Along the route, there are gas stations. Each `station[i] = [position_i, fuel_i]` represents a station `position_i` miles east of the starting point with `fuel_i` liters of gas.

The car starts with `startFuel` liters of gas. It consumes 1 liter of gas per 1 mile traveled. When the car arrives at a gas station, it may stop and refuel, transferring all the station's gas into the car.

Return the **minimum number of refueling stops** the car must make to reach its destination. If it cannot reach the destination, return `-1`.

Note: If the car reaches a gas station with 0 fuel remaining, it can still refuel there. If the car reaches the target with 0 fuel, it has successfully reached the destination.

```go
func MinRefuelingRelays(target int, startFuel int, stations [][]int) int
```

### Constraints
- $1 \le \text{target}, \text{startFuel} \le 10^9$
- $0 \le \text{len(stations)} \le 500$
- $1 \le \text{position}_i < \text{position}_{i+1} < \text{target}$
- $1 \le \text{fuel}_i \le 10^9$

### Priority Routing Architecture

```mermaid
flowchart TD
    Start["Car at pos 0 with startFuel"] --> CheckReach{"Current fuel >= target?"}
    CheckReach -- Yes --> Finish["Return stops count = 0"]
    CheckReach -- No --> PushStations["Scan stations reachable within current distance"]
    PushStations --> AddToHeap["Add station fuel reserves to MaxHeap"]
    AddToHeap --> NextTarget{"Can reach next station or target?"}
    NextTarget -- Yes --> Move["Advance position to next station"]
    NextTarget -- No --> HasHeap{"MaxHeap is empty?"}
    HasHeap -- Yes --> Fail["Cannot proceed: Return -1"]
    HasHeap -- No --> Refuel["Pop largest fuel from MaxHeap, add to fuel, stops++"]
    Refuel --> NextTarget
```

### Worked Example: `target = 100`, `startFuel = 10`, `stations = [[10, 60], [20, 30], [30, 30], [60, 40]]`

```mermaid
sequenceDiagram
    participant C as Settlement Router
    participant H as Reserve MaxHeap
    Note over C: pos: 0, fuel: 10, reach: 10
    C->>C: Reach station [10, 60] with 0 fuel remaining
    C->>H: Push 60 into MaxHeap
    Note over C: Cannot reach station [20, 30] (fuel: 0)
    H-->>C: Pop max fuel (60) -> stops = 1, current fuel = 60
    Note over C: reach: 70
    C->>H: Push 30 (from station 20)
    C->>H: Push 30 (from station 30)
    C->>H: Push 40 (from station 60)
    Note over C: Max reach: 10 + 60 = 70. Target is 100!
    H-->>C: Pop max fuel (40) -> stops = 2, current fuel = 70 + 40 = 110 >= 100
    Note over C: Successfully reached target 100 with 2 stops!
```

## 解題口訣

> **口訣:** 一路開到底, 把經過的加油站油量全推進 Max-Heap; 沒油走不動時就從堆頂補最大桶油, 直到抵達終點或無油可補.
