---
platform: leetcode
level: medium
company: google
number: LC-410
time_complexity: easy O(N^2 * K) -> hard O(N log(Sum))
space_complexity: O(1)
---

# Split Array Largest Sum

- Business analogy: Partition a sequence of job durations across `partitions` sequential workers so that the busiest worker's total workload is minimized.

## Problem

Given a non-negative integer array `nums` and an integer `partitions`, split `nums` into `partitions` non-empty contiguous subarrays such that the largest sum among these subarrays is minimized.

- **Conditions**:
  - Every element of `nums` must belong to exactly one contiguous subarray.
  - Subarrays cannot be empty or reordered.
  - `1 <= partitions <= len(nums)`.
- **Flow**:
  1. Set binary search bounds `low = max(nums)` and `high = sum(nums)`.
  2. For `mid = low + (high - low)/2`, greedily pack elements left-to-right into subarrays without exceeding `mid`.
  3. If the required number of subarrays `usedParts <= partitions`, `mid` is feasible (`high = mid`); otherwise `low = mid + 1`.
- **What It Looks For**: The minimized largest subarray sum across all valid `partitions`-way splits.

### Signature

```go
func SplitArray(nums []int, partitions int) int
```

### Constraints

- $1 \le \text{len}(\text{nums}) \le 1000$
- $0 \le \text{nums}[i] \le 10^6$
- $1 \le \text{partitions} \le \min(50, \text{len}(\text{nums}))$

### Worked Example

Input: `nums = [7, 2, 5, 10, 8]`, `partitions = 2` (`low = 10`, `high = 32`)

```mermaid
flowchart LR
    B1["mid=21: [7,2,5] + [10,8] -> 2 parts <= 2 -> high=21"] --> B2["mid=15: [7,2,5], [10], [8] -> 3 parts > 2 -> low=16"]
    B2 --> B3["Converges at 18: [7,2,5] (14) and [10,8] (18)"]
```

- Output: `18`.

## 解題口訣

> **口訣:** 二分搜尋答案區間 `[max(nums), sum(nums)]`, 每次用貪心順序切段檢查是否不超過目標總和且段數 `<= partitions`.

## Sub-problems

1. Binary Search on Answer + Greedy Feasibility Check -> `split_array.go` (`SplitArray`), $O(N \log \text{Sum})$ time, $O(1)$ space.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `[low, high]` | `[max(nums), sum(nums)]` | monotonic feasibility predicate | $O(1)$ space |

## Solving Direction

- Feasibility is monotonic: if `nums` can be split into $\le \text{partitions}$ subarrays with max sum $M$, it can also be split for any $M' > M$.

## Composition

```mermaid
flowchart LR
    Client["main.go"] --> Entry["SplitArray"]
    Entry --> BS["Binary Search [low..high]"]
    BS --> Check["canSplit Greedy"]
```

## Edge Cases

- `partitions == 1`: returns total sum.
- `partitions == len(nums)`: returns maximum element.
