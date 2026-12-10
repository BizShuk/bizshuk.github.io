---
platform: leetcode
level: hard
company: google
number: LC-315
time_complexity: easy O(N^2) -> hard O(N log N)
space_complexity: O(N)
---

# Count of Smaller Numbers After Self

- Business analogy: In a rank-inversion analyzer, count for each element how many strictly smaller elements appear after it in the sequence.

## Problem

Given an integer array `nums`, compute an integer array `counts` of the same length where `counts[i]` equals the number of indices `j > i` such that `nums[j] < nums[i]`.

- **Conditions**:
  - Comparison is strict (`nums[j] < nums[i]`); equal values do not increment `counts[i]`.
  - Original indices must be preserved in the returned `counts` slice.
- **Flow**:
  1. Pair each value with its original index `{val, origIdx}`.
  2. Run top-down Merge Sort over `[0, len(nums)-1]`.
  3. During the merge of `[left..mid]` and `[mid+1..right]`, maintain `rightPlaced` (how many right-half elements have been placed so far).
  4. Whenever a left-half element `items[leftPtr]` is placed into `scratch`, add `rightPlaced` to `counts[items[leftPtr].origIdx]`.
- **What It Looks For**: An `[]int` slice `counts` where `counts[i]` is the count of strictly smaller elements to the right of `nums[i]`.

### Signature

```go
func CountSmaller(nums []int) []int
```

### Constraints

- $1 \le \text{len}(\text{nums}) \le 10^5$
- $-10^4 \le \text{nums}[i] \le 10^4$

### Worked Example

Input: `nums = [5, 2, 6, 1]`

```mermaid
flowchart LR
    Split["[5,2] and [6,1]"] --> Left["Merge [5,2] -> [2,5]; 5 gets +1 (from 2)"]
    Split --> Right["Merge [6,1] -> [1,6]; 6 gets +1 (from 1)"]
    Left --> Final["Merge [2,5] & [1,6] -> 2 gets +1 (from 1), 5 gets +1 (from 1)"]
```

- Output: `[2, 1, 1, 0]`.

## 解題口訣

> **口訣:** 帶原索引做 Merge Sort, 每次取左半元素時, 已放入的右半數量就是它右邊比它小的個數.

## Sub-problems

1. Merge Sort Inversion Counter -> `count_smaller.go` (`CountSmaller`), $O(N \log N)$ time, $O(N)$ space.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `indexedValue` | `{val, origIdx}` | preserves original positions across merge sort | $O(N)$ space |
| `counts` | `[]int` | accumulates right-half inversions per original index | $O(N)$ space |

## Solving Direction

- During merge, when `items[leftPtr].val <= items[rightPtr].val`, all `rightPlaced` elements already taken from the right half are strictly smaller than `items[leftPtr]` and originally stood to its right.

## Composition

```mermaid
flowchart LR
    Client["main.go"] --> Entry["CountSmaller"]
    Entry --> MS["mergeSort Inversion Counter"]
```

## Edge Cases

- Empty or single-element array: returns `[]int{}` or `[]int{0}`.
- Duplicate values: use strict `<` (`right[j].val < left[i].val`) so equal elements are not counted.
