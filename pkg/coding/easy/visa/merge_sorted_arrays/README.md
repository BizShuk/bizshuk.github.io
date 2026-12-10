---
platform: leetcode
level: easy
company: visa
number: LC-88
time_complexity: easy O((M+N) log(M+N)) -> hard O(M + N)
space_complexity: easy O(M + N) -> hard O(1)
---

# Merge Sorted Arrays

- Company: visa (CodeChef Visa Interview Questions / Technical Assessment), platform: leetcode, number: LC-88, level: easy
- Business analogy: In global dual-rail payment processing, a settlement engine maintains a primary daily domestic transaction ledger (`primaryArray`) with pre-allocated buffer capacity and receives an end-of-day batch from an international clearing rail (`secondaryArray`). Both transaction batches are independently pre-sorted chronologically. To meet strict clearing deadlines and minimize heap allocations under regulatory constraints, the clearing engine must merge the secondary stream into the primary ledger in-place in linear time.

## Problem

You are given two integer arrays `primaryArray` and `secondaryArray`, sorted in non-decreasing order, and two integers `primaryCount` and `secondaryCount`, representing the number of valid elements in `primaryArray` and `secondaryArray` respectively.

`primaryArray` has a total capacity length of `primaryCount + secondaryCount`, where the first `primaryCount` elements denote the valid elements, and the trailing `secondaryCount` elements are initialized to 0 and should be overwritten.

Merge `secondaryArray` into `primaryArray` in-place such that the combined array is sorted in non-decreasing order.

```go
func MergeSortedArrays(primaryArray []int, primaryCount int, secondaryArray []int, secondaryCount int)
```

### Constraints

- `primaryArray.length == primaryCount + secondaryCount`
- `secondaryArray.length == secondaryCount`
- $0 \le \text{primaryCount}, \text{secondaryCount} \le 200$
- $1 \le \text{primaryCount} + \text{secondaryCount} \le 200$
- $-10^9 \le \text{primaryArray}[i], \text{secondaryArray}[j] \le 10^9$

### Architecture & Pointer Traversal Diagram

```mermaid
flowchart LR
    subgraph Pointers["Three-Pointer Backward Scan"]
        P1["primaryReadIndex = primaryCount - 1"]
        P2["secondaryReadIndex = secondaryCount - 1"]
        W["writeIndex = primaryCount + secondaryCount - 1"]
    end
    subgraph Array["primaryArray Buffer (Length M+N)"]
        direction TB
        Active["[1, 2, 3] (Active Valid Elements)"]
        Buffer["[0, 0, 0] (Reserved Overwrite Capacity)"]
    end
    Pointers --> Array
    W -.->|Writes largest from back| Buffer
```

### Worked Example

- `primaryArray = [1, 2, 3, 0, 0, 0]`, `primaryCount = 3`
- `secondaryArray = [2, 5, 6]`, `secondaryCount = 3`
- Step-by-step backward filling:
  1. Compare `3` and `6` -> write `6` at index 5.
  2. Compare `3` and `5` -> write `5` at index 4.
  3. Compare `3` and `2` -> write `3` at index 3.
  4. Compare `2` and `2` -> write `2` at index 2.
  5. Compare `2` and `1` -> write `2` at index 1.
  6. Final element `1` already in place at index 0.
- Result: `[1, 2, 2, 3, 5, 6]`.

## 解題口訣

> **口訣:** 兩陣列尾端元素由後往前比大小, 較大者寫入 primaryArray 末尾緩衝區並遞減指標; 若 secondaryArray 還有剩餘直接覆寫到最前方.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `BackwardMerger` | Read and write cursor pointers | Compares tails of both arrays to write in-place without data clobbering | $O(M + N)$ time, $O(1)$ space |

## Solving Direction

- Merging from the front requires shifting elements in `primaryArray`, yielding quadratic $O((M + N) \times M)$ time or requiring $O(M)$ auxiliary memory.
- Observing that the back of `primaryArray` contains unused buffer slots (`0`s), writing from back-to-front (`writeIndex = primaryCount + secondaryCount - 1`) guarantees that we never overwrite unprocessed elements of `primaryArray`.
- At each step, place the greater of `primaryArray[primaryReadIndex]` and `secondaryArray[secondaryReadIndex]` at `writeIndex`.
- Once `secondaryReadIndex < 0`, remaining elements in `primaryArray` are already in their correct sorted positions.
- If `primaryReadIndex < 0` while `secondaryReadIndex >= 0`, copy the remaining `secondaryArray` items directly.

## Sub-problems

1. Two-pointer backward array merger -> `backward_merger.go` (`BackwardMerger.Merge`), $O(M + N)$ time, $O(1)$ space.
2. Entry point wiring judge signature -> `merge_sorted_arrays.go` (`MergeSortedArrays`), $O(M + N)$.

## Composition

```mermaid
flowchart TD
    Client["Client / Judge API"] --> Entry["MergeSortedArrays (Entry Point)"]
    Entry --> Merger["BackwardMerger.Merge"]
    Merger --> InPlaceBuffer["primaryArray In-place Update"]
```

## Edge Cases

- `primaryCount = 0` (`primaryArray = [0]`, `secondaryArray = [1]`): secondary completely overwrites buffer -> `[1]`.
- `secondaryCount = 0` (`primaryArray = [1]`, `secondaryArray = []`): no operations needed -> `[1]`.
- Duplicate values across both arrays (`[1, 3]`, `[1, 3]`): handles equal values deterministically without reordering invariant violations.
- Disjoint intervals (e.g. all secondary elements smaller than primary elements): copies all secondary elements to the front after primary moves back.
