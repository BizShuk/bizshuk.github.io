---
platform: leetcode
level: medium
company: hrt
number: LC-41
time_complexity: easy O(N log N) -> hard O(N)
space_complexity: O(1)
---

# First Missing Positive

- Business analogy: Given a batch of unsorted sequence IDs, identify the lowest positive sequence ID missing from the expected `[1..N]` range without allocating extra memory.

## Problem

Given an unsorted integer array `nums`, find the smallest strictly positive integer (`>= 1`) that does not appear in `nums`.

- **Conditions**:
  - The algorithm must run in $O(N)$ time and use $O(1)$ auxiliary space (in-place mutation of `nums` is allowed).
  - Non-positive numbers (`<= 0`), duplicates, and numbers larger than `len(nums)` may appear.
- **Flow**:
  1. For each index `idx`, while `1 <= nums[idx] <= len(nums)` and `nums[nums[idx]-1] != nums[idx]`, swap `nums[idx]` into its canonical slot `nums[idx] - 1`.
  2. Scan `nums` from `0` to `len(nums) - 1`; the first index where `nums[idx] != idx + 1` gives `idx + 1`.
  3. If every slot `0..len(nums)-1` matches, return `len(nums) + 1`.
- **What It Looks For**: A single positive integer `>= 1` representing the smallest missing positive integer.

### Signature

```go
func FirstMissingPositive(nums []int) int
```

### Constraints

- $1 \le \text{len}(\text{nums}) \le 10^5$
- $-2^{31} \le \text{nums}[i] \le 2^{31} - 1$

### Worked Example

Input: `nums = [3, 4, -1, 1]` (`length = 4`)

```mermaid
flowchart LR
    S0["idx 0: swap 3 to slot 2 -> [-1, 4, 3, 1]"] --> S1["idx 1: swap 4 to slot 3 -> [-1, 1, 3, 4]"]
    S1 --> S2["idx 1: swap 1 to slot 0 -> [1, -1, 3, 4]"]
    S2 --> Scan["Scan: idx 1 has -1 != 2 -> Answer 2"]
```

- Output: `2`.

## 解題口訣

> **口訣:** 範圍 `[1, N]` 的數就該坐在 `v - 1` 號位; 原地迴圈交換歸位不重複換, 再從頭掃第一個不合座位的就是答案.

## Sub-problems

1. In-Place Cyclic Index Placement -> `first_missing_positive.go` (`FirstMissingPositive`), $O(N)$ time, $O(1)$ space.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `nums` (in-place) | cyclic index placement | value `v` in `[1, N]` belongs at index `v-1` | $O(1)$ extra space |

## Solving Direction

- By pigeonhole principle, the first missing positive for an array of length $N$ must lie in `[1, N+1]`, so values outside `[1, N]` can be ignored.

## Composition

```mermaid
flowchart LR
    Client["main.go"] --> Entry["FirstMissingPositive"]
    Entry --> Cyclic["In-Place Cyclic Swap"]
```

## Edge Cases

- Array contains `[1..N]` consecutively: return `N + 1`.
- Negative numbers, zeros, or duplicates: ignored during swap condition (`nums[nums[idx]-1] != nums[idx]` prevents infinite loops on duplicates).
