---
platform: general
level: medium
company: visa
time_complexity: easy O(L x N) -> hard O(L + N)
space_complexity: O(N)
---

# Package Processing Centers with Cyclic Assignment and Closures

- Company: visa (CodeSignal OA / Technical Assessment), platform: general, level: hard
- Business analogy: In a high-throughput card authorization network (e.g. VisaNet authorizer switch nodes), incoming payment payloads (`"PACKAGE"`) are distributed across $N$ regional processing engines in a round-robin cyclic ring. Each engine has a burst threshold (`centerCapacities[i]`). If all healthy engines simultaneously exhaust their remaining burst allowance, a synchronized cluster flush/reset re-arms all operational nodes. Unhealthy or decommissioned nodes (`"CLOSURE j"`) are permanently removed from the routing ring.

## Problem

You manage a fleet of $N$ distribution centers indexed $0$ through $N-1$:

- `centerCapacities[i]` specifies the burst capacity of center $i$.
- `dailyLog` is a sequential slice of events:
    1. `"PACKAGE"`: A new package arrives for processing.
    2. `"CLOSURE j"`: Distribution center $j$ is permanently deactivated.

### Routing & Reset Mechanics

1. **Round-Robin Allocation:** Packages are directed to operational (open) centers in cyclic order starting from center `0`.
2. **Capacity Depletion:** An open center with `remainingCapacity > 0` accepts the package: its remaining capacity decreases by 1, and its total processed count increases by 1. The router pointer advances to `(centerIndex + 1) % N`.
3. **Cluster Reset on Saturation:** If an incoming `"PACKAGE"` cannot be accepted because a full cycle scan across all $N$ nodes discovers **no open center with capacity $> 0$**:
    - All currently open centers instantly restore their remaining capacities to their maximum (`centerCapacities[i]`). Closed centers remain permanently closed.
    - The package allocation retries immediately starting from the current pointer. If all centers are permanently closed, the package cannot be accepted.
4. **Closures:** When `"CLOSURE j"` occurs, center $j$ is marked closed and never processes another package.
5. **Tie-Breaking Result:** Return the index of the center that processed the **maximum total packages**. If multiple centers are tied for the highest volume, return the **largest index** among them.

```go
func FindBusiestProcessingCenter(centerCapacities []int, dailyLog []string) int
func AnalyzeCenterThroughput(centerCapacities []int, dailyLog []string) ([]int, int)
```

### Constraints

- $1 \le N \le 10^5$
- $1 \le \text{len(dailyLog)} \le 2 \times 10^5$
- $1 \le \text{centerCapacities}[i] \le 10^9$
- $0 \le j < N$ for all `"CLOSURE j"` events.

### Lifecycle Architecture

```mermaid
flowchart TD
    Start["Receive Event: PACKAGE / CLOSURE j"] --> EventType{"Event Type?"}
    EventType -- "CLOSURE j" --> MarkClosed["Set center j IsClosed = true, capacity = 0"]
    EventType -- "PACKAGE" --> ScanRound["Scan ring from currentPointer up to N steps"]
    ScanRound --> FoundOpen{"Found open center with remaining > 0?"}
    FoundOpen -- Yes --> Consume["Decrement remaining, increment processed, advance pointer"]
    FoundOpen -- No --> CheckAnyOpen{"Are any centers still open?"}
    CheckAnyOpen -- No --> Drop["All nodes down: package dropped"]
    CheckAnyOpen -- Yes --> ResetAll["Synchronized reset: all open nodes restore full capacity"]
    ResetAll --> Rescan["Scan ring from currentPointer and dispatch"]
```

### Worked Example: `capacities = [1, 2, 1]`, `dailyLog = [PACKAGE, PACKAGE, PACKAGE, PACKAGE, CLOSURE 0, PACKAGE]`

```mermaid
sequenceDiagram
    participant R as CycleRouter
    participant C0 as Center 0 (Cap: 1)
    participant C1 as Center 1 (Cap: 2)
    participant C2 as Center 2 (Cap: 1)

    Note over R: Pointer = 0
    R->>C0: PACKAGE 1 -> accepted (rem: 0, count: 1)
    Note over R: Pointer = 1
    R->>C1: PACKAGE 2 -> accepted (rem: 1, count: 1)
    Note over R: Pointer = 2
    R->>C2: PACKAGE 3 -> accepted (rem: 0, count: 1)
    Note over R: Pointer = 0
    R->>C0: PACKAGE 4 -> C0 empty, skips to C1
    R->>C1: accepted (rem: 0, count: 2)
    Note over R: Pointer = 2
    R->>C0: CLOSURE 0 -> permanently closed
    Note over R: PACKAGE 5 arrives at Pointer 2
    Note over R,C2: C2 empty, C0 closed, C1 empty -> Saturation!
    Note over R: Reset open centers: C1->2, C2->1
    R->>C2: accepted (rem: 0, count: 2)
    Note over R: Final counts: C0: 1, C1: 2, C2: 2. Tie-break -> Index 2
```

## 解題口訣

> **口訣:** 以循環指標 `currentPointer` 依序掃描未關閉節點並扣減剩餘容量; 若繞行一圈仍無人可收且尚有開啟節點, 則全體開啟節點重置容量後立刻重掃, 同分取最大索引.
