---
platform: general
level: medium
company: amazon
time_complexity: easy O(N x N) -> hard O(N)
space_complexity: easy O(N) -> hard O(1)
---

# Maximum Redundancy of Operational Servers

- Company: amazon (Amazon OA), platform: general, level: medium
- Business analogy: In a fleet of cloud servers represented by operational binary status flags, an operator can toggle at most one contiguous partition of the rack; calculate the system's "redundancy"—the number of unique total operational server counts the cluster can assume across all possible failover / toggle configurations.

## Problem

You are given a string `serverStates` of length $N$ representing the operational status of servers in a rack:
- `'1'` indicates an operational server.
- `'0'` indicates a non-operational server.

You may perform **at most one** flip operation: select any contiguous substring (consecutive sequence) of servers and invert their states (changing all `'0'`s to `'1'`s and all `'1'`s to `'0'`s). You may also choose to perform no flip.

The **redundancy** of the server fleet is defined as the total number of **distinct values** representing the count of operational servers across all possible configurations achievable by at most one interval flip (including no flip).

Return the maximum redundancy of the server fleet.

```go
func MaxServerRedundancy(serverStates string) int
func MaxServerRedundancyByBounds(serverStates string) (distinctCount int, lowerBound int, upperBound int)
func AchievableOperationalCounts(serverStates string) []int
```

### Constraints
- `0 <= len(serverStates) <= 2 * 10^5`
- `serverStates[i] ∈ {'0', '1'}`

### Worked Example: `serverStates = "1001"`

```mermaid
flowchart TD
    subgraph Rack["Initial Server States: '1001' (Initial ON = 2)"]
        direction LR
        S0["Server 0: '1'"] --- S1["Server 1: '0'"] --- S2["Server 2: '0'"] --- S3["Server 3: '1'"]
    end
    subgraph Configurations["Achievable Operational Configurations"]
        direction TB
        C1["Flip [0]: '0001' -> ON = 1 (Delta = -1)"]
        C2["No Flip: '1001' -> ON = 2 (Delta = 0)"]
        C3["Flip [1]: '1101' -> ON = 3 (Delta = +1)"]
        C4["Flip [1..2]: '1111' -> ON = 4 (Delta = +2)"]
    end
    subgraph Result["Redundancy Spectrum: {1, 2, 3, 4}"]
        R["Redundancy = UpperBound - LowerBound + 1 = 4 - 1 + 1 = 4"]
    end
    Rack --> Configurations
    Configurations --> Result
```

- Initial count $C_0 = 2$.
- Flipping `[0]`: `'0001'` $\to$ 1 operational server ($\Delta = -1$).
- No flip: `'1001'` $\to$ 2 operational servers ($\Delta = 0$).
- Flipping `[1]`: `'1101'` $\to$ 3 operational servers ($\Delta = +1$).
- Flipping `[1..2]`: `'1111'` $\to$ 4 operational servers ($\Delta = +2$).
- The distinct counts are $\{1, 2, 3, 4\}$, so Redundancy = 4.

## 解題口訣

> **口訣:** 統計初始 '1' 的數量 C0, 用雙重 Kadane 求出單次區間翻轉的最大淨增 MaxDelta 與最大淨損 MinDelta, 相異總數就是 Upper - Lower + 1.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `DeltaScanner` | Running and global max/min subarray delta sums | Single pass maintains extreme bounds of operational gain/loss | O(1) per character |
| `RedundancyTracker` | Baseline $C_0$, `LowerBound`, `UpperBound` | Bridges delta extremes with initial operational count to compute distinct count | O(N) scan time, O(1) space |

## Solving Direction

- **基準數與連續淨差極值 (Baseline + Net Bounds Framework)**:
  1. **基準數 (Baseline $C_0$)**：全機架原始處於運作狀態（`'1'`）的伺服器總數。
  2. **上限 (UpperBound via Max Net Zero Gain)**：尋找連續區間使得 $(\text{zeros} - \text{ones})$ 最大化（`0` 記為 $+1$、`1` 記為 $-1$），由 `DeltaScanner.MaxDelta()` 求出。
     $$\text{UpperBound} = C_0 + \text{MaxDelta}$$
  3. **下限 (LowerBound via Max Net One Loss)**：尋找連續區間使得 $(\text{ones} - \text{zeros})$ 最大化，由 `DeltaScanner.MinDelta()` 求出。
     $$\text{LowerBound} = C_0 + \text{MinDelta}$$
  4. **相異值數量 (Distinct Count)**：
     $$\text{Distinct Count} = \text{UpperBound} - \text{LowerBound} + 1$$
- **連續淨差 vs 純連續 (Net vs Pure Consecutive)**:
  - 翻轉連續區間時允許夾帶少數反向伺服器（例如 `"0001000"` 翻轉全區間犧牲 1 個 '1' 換取 6 個 '0' 開機，得到 6 台，優於純 0 的 4 台）。Kadane 演算法在 $O(N)$ 內精準求出此最佳淨值。
- **離散介值定理保證無空缺 (Discrete Intermediate Value Property)**:
  - 由於子字串擴展或收縮單步變化量恆為 $\pm 1$，從 LowerBound 到 UpperBound 之間的所有整數必全數可達，無任何空隙，因此相異值個數嚴格等於區間長度。

## Sub-problems

1. Stream characters and maintain net delta extremes $\to$ `delta_scanner.go`, type `DeltaScanner`, $O(1)$ per step.
2. Calculate baseline, operational bounds, and distinct counts $\to$ `redundancy_tracker.go`, type `RedundancyTracker`, $O(N)$ time, $O(1)$ space.
3. Expose entry point and API adapters $\to$ `max_server_redundancy.go`, `MaxServerRedundancy` / `MaxServerRedundancyByBounds` / `AchievableOperationalCounts`, $O(N)$ time, $O(1)$ space.

## Composition

```mermaid
flowchart TD
    Client["Client / Evaluation Call"] --> Entry["MaxServerRedundancy (max_server_redundancy.go)"]
    Entry --> Tracker["RedundancyTracker (redundancy_tracker.go)<br/>Baseline & Operational Bounds Calculation"]
    Tracker --> Scanner["DeltaScanner (delta_scanner.go)<br/>Dual Kadane Max/Min Net Delta"]
```

`MaxServerRedundancy` delegates to `RedundancyTracker` which drives `DeltaScanner`, running in $O(N)$ time and $O(1)$ auxiliary memory.

Variants:
- At most $k$ non-overlapping flips: DP with $k$ states.
- Fixed window size $W$: sliding window min/max sum.
- Weighted server capacities: weighted Kadane scanner.

## Edge Cases

- Sandwich case `"0001000"`: initial 1, upper 6, lower 0 $\to$ outcomes $\{0..6\}$, redundancy 7.
- Inverted sandwich `"1110111"`: initial 6, upper 7, lower 1 $\to$ outcomes $\{1..7\}$, redundancy 7.
- Empty string `""`: 0 servers, 1 outcome (0 operational) $\to$ 1.
- Single server `"0"`: outcomes $\{0, 1\} \to 2$.
- Single server `"1"`: outcomes $\{0, 1\} \to 2$.
- All operational `"111"`: outcomes $\{0, 1, 2, 3\} \to 4$.
- All non-operational `"000"`: outcomes $\{0, 1, 2, 3\} \to 4$.
- Alternating `"0101"`: outcomes $\{1, 2, 3\} \to 3$.
- Large scale input: $N = 2 \times 10^5$ processed linearly in $< 10$ ms.

## Related Problems

- [Maximum Subarray Sum (LC-53)](../../leetcode/max_subarray_sum/README.md): 經典 Kadane 演算法求連續子陣列最大和，本題透過雙重 Kadane (Dual Kadane) 掃描技術分別求出翻轉區間的最大增益與最大損失邊界。

