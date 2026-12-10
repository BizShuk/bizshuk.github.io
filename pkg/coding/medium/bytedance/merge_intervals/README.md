---
platform: leetcode
level: medium
company: bytedance
number: LC-56
time_complexity: O(N log N)
space_complexity: O(N)
---

# Merge Intervals

- Business analogy: Consolidate overlapping time-window reservations or log spans into a minimal list of disjoint intervals.

## Problem

Given an array of `intervals` where `intervals[i] = [start_i, end_i]`, merge all overlapping intervals and return the resulting non-overlapping intervals.

- **Conditions**:
  - Two intervals `[a, b]` and `[c, d]` (with `a <= c`) overlap if `c <= b` (touching endpoints such as `[1, 4]` and `[4, 5]` also merge).
  - Input intervals are not guaranteed to be sorted.
- **Flow**:
  1. Sort `intervals` by `start` ascending (tie-break by `end` ascending).
  2. Initialize `merged` with the first interval.
  3. For each subsequent `current` interval, compare `current[0]` with `last[1]`: if `current[0] <= last[1]`, extend `last[1] = max(last[1], current[1])`; otherwise append `current` to `merged`.
- **What It Looks For**: A `[][]int` slice of mutually disjoint intervals covering the exact same union as `intervals`, sorted by start.

### Signature

```go
func Merge(intervals [][]int) [][]int
```

### Constraints

- $1 \le \text{len}(\text{intervals}) \le 10^4$
- $0 \le \text{start}_i \le \text{end}_i \le 10^4$

### Worked Example

Input: `intervals = [[1,3],[2,6],[8,10],[15,18]]`

```mermaid
flowchart LR
    S1["Sort -> [[1,3],[2,6],[8,10],[15,18]]"] --> M1["[1,3] + [2,6] overlap (2<=3) -> [1,6]"]
    M1 --> M2["[8,10] disjoint (8>6) -> append [8,10]"]
    M2 --> M3["[15,18] disjoint (15>10) -> append [15,18]"]
```

- Output: `[[1,6],[8,10],[15,18]]`.

## 解題口訣

> **口訣:** 先按起點升序排, 再逐一掃描; 新區間起點小於等於前區間終點就取 max 合併, 否則直接開新區間.

## Sub-problems

1. Start-Sorted Interval Sweep -> `merge_intervals.go` (`Merge`), $O(N \log N)$ time, $O(N)$ space.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `merged` | `[][]int` | accumulates disjoint intervals in sorted order | $O(N)$ output space |

## Solving Direction

- Sorting by start guarantees that any interval overlapping the current merged range must appear immediately next in the scan.

## Composition

```mermaid
flowchart LR
    Client["main.go"] --> Entry["Merge"]
    Entry --> Sort["sort.Slice by start"]
    Sort --> Sweep["Linear Overlap Merge"]
```

## Edge Cases

- Empty input or single interval: return input directly.
- Contained interval `[1, 10]` followed by `[2, 5]`: `max` preserves `10`.
