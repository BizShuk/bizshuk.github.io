---
platform: general
level: medium
company: visa
time_complexity: easy O(M x N) -> medium O(M + N x log M) -> hard O(M + N x log M)
space_complexity: easy O(N) -> hard O(N)
---

# Minimum Server Processing Time

- Company: visa (Technical Assessment / OA Task 3/4, cf. Codeforces 1701C Schedule Management), platform: general, level: medium
- Business analogy: In a multi-tenant payment gateway and transaction settlement network (such as VisaNet transaction authorization and clearing engines), incoming transaction requests (`requests`) are labeled with their target primary processing partition server (`preferredServer`). When a request is dispatched to its designated home server, it executes via local in-memory processing in **1 unit of time**. However, if that partition server is overloaded, the request can be offloaded to any remote backup server, incurring cross-partition synchronization and replication overhead (**2 units of time**). All $N$ servers process requests concurrently, and each server can handle at most one request at any moment. The scheduler must determine the **minimum total time** required to process and clear all requests.

## Problem

You are given an integer `serverCount` representing the total number of servers (indexed $1$ to $\text{serverCount}$) and an array of integers `requests` where each `requests[i]` indicates the preferred server ID for the $i$-th request:

- If request $i$ is processed by its designated server $\text{requests}[i]$, it takes **1 unit of time**.
- If request $i$ is processed by any other server $j \neq \text{requests}[i]$, it takes **2 units of time**.
- Servers can process requests simultaneously if they are not occupied.
- Each server can process at most one request at a time.

Return the **minimum time** needed to process all requests.

```go
func MinimumServerProcessingTime(serverCount int, requests []int) int
```

### Constraints

- $1 \le \text{serverCount} \le 2 \times 10^5$
- $0 \le \text{len(requests)} \le 2 \times 10^5$
- $1 \le \text{requests}[i] \le \text{serverCount}$

### Architecture & Feasibility Verification Flow

```mermaid
flowchart TD
    subgraph Input["Input Data"]
        Servers["serverCount: N"]
        Reqs["requests: [A_1, A_2, ..., A_M]"]
    end

    subgraph BinarySearch["Binary Search on Horizon T"]
        Bounds["Range: [low=1, high=2M]"]
        Mid["candidateHorizon = (low + high) / 2"]
    end

    subgraph Evaluator["ScheduleCapacityEvaluator"]
        Partition["Evaluate each server ID in 1..N:"]
        CheckLoad{"assignedCount > T?"}
        Excess["Excess = assignedCount - T"]
        Spare["Spare = floor((T - assignedCount) / 2)"]
        Condition{"sum(Excess) <= sum(Spare)?"}
    end

    Input --> Bounds
    Bounds --> Mid
    Mid --> Partition
    Partition --> CheckLoad
    CheckLoad -- Yes --> Excess
    CheckLoad -- No --> Spare
    Excess --> Condition
    Spare --> Condition
    Condition -- "Feasible (True)" --> ShrinkHigh["high = candidateHorizon - 1<br/>record optimalHorizon"]
    Condition -- "Infeasible (False)" --> ExpandLow["low = candidateHorizon + 1"]
```

### Worked Examples

- `serverCount = 2, requests = [1, 1]`:
  - Server 1 has 2 native tasks; Server 2 has 0.
  - At $T = 1$: Server 1 can only finish 1 task (1 excess); Server 2 has 1 idle unit, which cannot fit a 2-unit foreign task ($1 > 0$, infeasible).
  - At $T = 2$: Server 1 finishes both tasks in 2 time units (0 excess). Output: `2`.

- `serverCount = 2, requests = [1, 2, 2, 2]`:
  - Server 1 has 1 native task; Server 2 has 3 native tasks.
  - At $T = 2$: Server 2 has $3 - 2 = 1$ excess task; Server 1 has $2 - 1 = 1$ idle unit ($0$ spare capacity, infeasible).
  - At $T = 3$: Server 2 completes all 3 tasks; Server 1 completes 1 native task (at $t=1$) and can assist with 1 foreign task ($3 - 1 = 2$ units available). Output: `3`.

- `serverCount = 3, requests = [1, 2, 3]`:
  - Each server handles its own native request in 1 unit of time in parallel. Output: `1`.

## 解題口訣

> **口訣:** 對時間上限 `T` 二分搜 `[1, 2M]`: 統計各伺服器原生請求數, 過載機的超出量 `cnt[i] - T` 總和若小於等於閒置機可吸收的跨機配額 `floor((T - cnt[i]) / 2)` 總和即為可行.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `ScheduleCapacityEvaluator` | `requestFrequencies []int`, `serverCount int` | Counts frequency of each preferred server and validates workload feasibility under given time bound $T$ | $O(N)$ time per check, $O(N)$ space |

## Solving Direction

- **Monotonic Property & Binary Search**:
  - If all requests can be cleared in time $T$, they can certainly be cleared in any time $T' > T$.
  - If all requests cannot be cleared in time $T$, they cannot be cleared in any time $T'' < T$.
  - Therefore, feasibility is monotonic with respect to time $T$, allowing **binary search on the answer** over $[1, 2M]$.

- **Greedy Capacity Check & Proof of Sufficiency**:
  - Given a candidate time horizon $T$:
    - For overloaded servers ($cnt[i] > T$): The server utilizes all $T$ time units on its own native requests (1 unit each), generating $cnt[i] - T$ excess requests requiring assistance.
    - For underloaded servers ($cnt[i] \le T$): The server completes all native requests in $cnt[i]$ time units, leaving $T - cnt[i]$ idle units. Since non-native tasks require 2 units each, the server can absorb $\lfloor (T - cnt[i]) / 2 \rfloor$ foreign tasks.
  - **No Conflict Guarantee**:
    - Overloaded servers ($cnt[i] > T$) never possess spare capacity.
    - Underloaded servers ($cnt[j] \le T$) only possess spare capacity and have 0 excess requests.
    - Thus, any server with spare capacity can execute *any* excess request without violating the non-native identity rule ($i \neq j$).
    - Hence, $\sum \text{excess} \le \sum \text{spare}$ is both necessary and sufficient.

- **Complexity**:
  - Frequency counting: $O(M)$.
  - Binary search iterations: $\log_2(2M) \approx 19$ steps for $M = 2 \times 10^5$.
  - Each check scans $N$ servers in $O(N)$ time.
  - Total time complexity: $O(M + N \log(2M))$. Auxiliary space: $O(N)$.

## Sub-problems

1. Workload frequency aggregation and horizon validation -> `schedule_capacity_evaluator.go` (`ScheduleCapacityEvaluator`), $O(N)$ per horizon check.
2. Binary search entry point exposing judge API -> `minimum_server_processing_time.go` (`MinimumServerProcessingTime`), $O(M + N \log M)$.

## Composition

```mermaid
flowchart TD
    Client["Client / Judge API"] --> Entry["MinimumServerProcessingTime (Entry Point)"]
    Entry --> Precalc["NewScheduleCapacityEvaluator (Count Frequencies)"]
    Entry --> BSLoop["Binary Search Horizon in [1, 2M]"]
    BSLoop --> Eval["ScheduleCapacityEvaluator.CanCompleteWithinHorizon"]
    Eval --> SumDiff["Compute sum(Excess) and sum(Spare)"]
    SumDiff --> Decision{"Excess <= Spare?"}
    Decision -->|True| RecMid["high = candidate - 1"]
    Decision -->|False| IncMid["low = candidate + 1"]
    RecMid --> BSLoop
    IncMid --> BSLoop
    BSLoop --> ReturnAns["Return optimalHorizon"]
```

## Edge Cases

- `requests = []`: 0 requests requires `0` time.
- `serverCount = 1`: Single server must handle all $M$ native requests sequentially, returning $M$.
- `len(requests) < serverCount`: Spare servers outnumber requests; returns `1` if all requests hit distinct servers.
- Single server hotspot: All $M$ requests designated to server 1. Server 1 processes $T$ requests, remaining $N-1$ servers absorb $\lfloor T/2 \rfloor$ requests each.
- Large request volume: $\sum \text{excess}$ and $\sum \text{spare}$ use `int64` to prevent 32-bit integer overflow.
