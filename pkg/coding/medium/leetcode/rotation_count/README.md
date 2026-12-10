---
platform: general
level: medium
number: LC-153
time_complexity: easy O(N) -> hard O(log N)
space_complexity: easy O(1) -> hard O(1)
---

# Rotation Count of a Circularly Sorted Array

general (from an interview question bank), medium, Data Structures & Algorithms. Same core as LeetCode 153 (Find Minimum in Rotated Sorted Array). Business analogy: a shift roster was written in time order, then someone cut the page and moved the late shifts to the top; to know how far it was shifted, find where the earliest shift now sits.

## Problem

A circularly sorted array is an ascending array whose tail has been moved to the front. Return how many times the original sorted array was rotated.

```go
func CountRotations(arr []int) int
```

Constraints: distinct integers; any length, including empty.

Example: `arr = [4, 5, 1, 2, 3]` gives `2`, because `[1, 2, 3, 4, 5]` rotated right twice becomes `[4, 5, 1, 2, 3]`.

Challenges: `O(log n)` time and `O(1)` space.

## 解題口訣

> **口訣:** 旋轉次數就是極小值的索引; 二分搜尋拿 `mid` 跟右端 `hi` 比, 比右端大代表斷點在右半 (`lo = mid + 1`), 否則往左收斂 (`hi = mid`).

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| input `[]int` (read-only) | the rotated array | random access lets binary search probe any middle element | `O(1)` per probe |
| two indices `lo`, `hi` | the window that still contains the minimum | the whole search state; no extra memory | `O(1)` space |

## Solving Direction

- The rotation count equals the `index of the minimum`: rotating right `k` times moves `sorted[0]` to index `k`.
- The array is two ascending runs; every element of the left run is greater than every element of the right run.
- Invariant: the minimum lies in `[lo, hi]`. Compare `arr[mid]` with `arr[hi]`: if `arr[mid] > arr[hi]`, `mid` is in the left run and the minimum is right of it (`lo = mid + 1`); otherwise `mid` is in the right run and may be the minimum (`hi = mid`).
- Comparing with `arr[hi]` (not `arr[lo]`) handles the unrotated case with no special branch.
- Linear scan for the drop is `O(n)`; halving the window is `O(log n)` with two integers of state.

## Sub-problems

1. Locate the index of the minimum in a rotated ascending array -> `rotation_pivot.go` (`RotationPivot.Index`), `O(log n)` time, `O(1)` space.
2. Translate that index into a rotation count, with the empty array answering `0` -> `rotation_pivot.go` (`CountRotations`), `O(1)` on top of sub-problem 1.

## Composition

`CountRotations` builds a `RotationPivot` over the array and returns its `Index()`. The pivot finder knows nothing about "rotations"; the entry point never touches `lo`/`hi`.

Variants swap one piece:

- Duplicates allowed (LeetCode 154) -> in `RotationPivot`, when `arr[mid] == arr[hi]` shrink `hi--`; worst case degrades to `O(n)`.
- Search a target in the rotated array (LeetCode 33) -> reuse `RotationPivot.Index` to split into two sorted runs, then binary search the run that can hold the target.
- Left-rotation count -> `(n - Index()) % n`.

## Edge Cases

- Platform examples verbatim (`[4,5,1,2,3]` -> `2`, `[1,2,3,4,5]` -> `0`).
- Empty array -> `0`; single element -> `0`.
- Two elements, rotated and not (`[2,1]` -> `1`, `[1,2]` -> `0`).
- Minimum at the last index (`[2,3,4,5,1]` -> `4`).
- Negative numbers (`[3, 8, -5, -1, 0]` -> `2`).
- Every rotation `k` of arrays of length `1..64` returns exactly `k`.
- Large input (`n = 10⁶`, several rotations incl. `n-1`); guarded by `testing.Short()`.

## Related Problems

- [Search in Rotated Sorted Array (LC-33)](../search_in_rotated_sorted_array/README.md): 復用本題的核心 `RotationPivot` 二分搜尋定位極小值樞軸，將旋轉陣列切分為兩段遞增區間後進行目標值二分搜尋。

