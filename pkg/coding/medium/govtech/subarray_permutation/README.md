---
platform: hackerrank
level: medium
company: govtech
time_complexity: easy O(N x N) -> hard O(N)
space_complexity: easy O(N) -> hard O(N)
---

# Subarray Permutation

- Business analogy: In a batch log stream where sequence IDs `1..N` arrive out of order, a monitoring service checks for every prefix window size `K` (`1 <= K <= N`) whether IDs `1..K` all arrived as a contiguous block without any higher IDs interleaved.

## Problem

Given a permutation `permutation` of integers `1..N`, determine for every length `targetLen` from `1` to `N` whether there exists a contiguous subarray of length `targetLen` that contains all integers from `1` to `targetLen`.

- **Conditions**:
  - `permutation` contains each integer in `[1, N]` exactly once.
  - A subarray of length `targetLen` is a valid permutation of `1..targetLen` if and only if all elements `1..targetLen` appear within a span of length `targetLen`.
- **Flow**:
  1. Build a position lookup `posByVal[val] = index` in a single pass.
  2. Initialize `minIdx = N` and `maxIdx = -1`.
  3. For `targetLen = 1..N`, expand `[minIdx, maxIdx]` with `posByVal[targetLen]`.
  4. Append `'1'` if `maxIdx - minIdx + 1 == targetLen`, otherwise `'0'`.
- **What It Looks For**: A binary string of length `N` where index `targetLen - 1` is `'1'` if a valid contiguous subarray of length `targetLen` exists, and `'0'` otherwise.

### Signature

```go
func SubarrayPermutation(permutation []int) string
```

### Constraints

- $1 \le N \le 10^5$
- `permutation` is a valid permutation of $1 \dots N$.

### Worked Example

Input: `permutation = [4, 1, 3, 2]`

```mermaid
flowchart LR
    Pos["posByVal: 1->1, 2->3, 3->2, 4->0"] --> K1["len=1: span [1,1] width=1 == 1 -> '1'"]
    K1 --> K2["len=2: span [1,3] width=3 != 2 -> '0'"]
    K2 --> K3["len=3: span [1,3] width=3 == 3 -> '1'"]
    K3 --> K4["len=4: span [0,3] width=4 == 4 -> '1'"]
```

- Output: `"1011"`.

## 解題口訣

> **口訣:** 建立數值反查索引表後從 `1` 到 `N` 依序擴張 `[minIdx, maxIdx]`, 只要區間寬度 `maxIdx - minIdx + 1 == targetLen` 即代表 `1..targetLen` 剛好連續.

## Sub-problems

1. Value-to-index mapping and running span check -> `span_tracker.go` (`SpanTracker`), $O(N)$ time, $O(N)$ space.
2. Entry point exposing judge API -> `subarray_permutation.go` (`SubarrayPermutation`), $O(N)$ time.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `[]int` (`posByVal`) | Index of each value `1..N` | Gives $O(1)$ direct lookup of where each value sits | $O(N)$ space, $O(1)$ lookup |
| `strings.Builder` | Resulting `'0'`/`'1'` characters | Single allocation for the $N$-character output string | $O(N)$ time & space |

## Solving Direction

- Checking every subarray for each `targetLen` takes $O(N^3)$ or $O(N^2)$ time.
- Because `permutation` has no duplicates, the numbers `1..targetLen` form a contiguous subarray if and only if the distance between their leftmost index `minIdx` and rightmost index `maxIdx` is `targetLen - 1` (`maxIdx - minIdx + 1 == targetLen`).
- Updating `minIdx` and `maxIdx` incrementally as `targetLen` grows from `1` to `N` solves all `N` queries in $O(N)$ total time.

## Composition

```mermaid
flowchart LR
    Client["Client / Judge API"] --> Entry["SubarrayPermutation"]
    Entry --> Tracker["SpanTracker.EvaluateAllLengths"]
    Tracker --> Result["Binary Status String"]
```

## Edge Cases

- Single element `[1]` -> `"1"`.
- Already sorted `[1, 2, 3, 4]` -> `"1111"`.
- Reverse sorted `[4, 3, 2, 1]` -> `"1111"`.
- `1` and `2` separated by `N` (`[1, 4, 3, 2]`) -> `"1001"`.
