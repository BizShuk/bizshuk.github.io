---
platform: leetcode
level: medium
number: LC-33
time_complexity: easy O(N) -> hard O(log N)
space_complexity: easy O(1) -> hard O(1)
---

# Search in Rotated Sorted Array

LeetCode 33, medium. <https://leetcode.com/problems/search-in-rotated-sorted-array/>. Business analogy: a shift roster was written in time order, then the late shifts were cut off and pasted on top; to find one shift fast, first find where the roster was cut, then look up the shift only in the half whose time range can contain it.

## Problem

An ascending array of distinct integers may have been rotated at an unknown pivot `k` into `[nums[k], ..., nums[n-1], nums[0], ..., nums[k-1]]`. Return the index of `target`, or `-1` if it is absent.

```go
func Search(nums []int, target int) int
```

Constraints: `1 <= len(nums) <= 5000`; `-10⁴ <= nums[i], target <= 10⁴`; all values distinct; must run in `O(log n)`.

Example: `nums = [4,5,6,7,0,1,2]`, `target = 0` gives `4`.

## 解題口訣

> **口訣:** 先用 `mid` 比 `hi` 找出極小值斷點 `p`, 把陣列切成兩段遞增區間; 比對端點鎖定唯一可能包含 `target` 的那半段做二分搜尋.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| input `[]int` (read-only) | the rotated array | random access lets binary search probe any index | `O(1)` per probe |
| `RotationPivot` | nothing beyond the slice | finds the index of the minimum, which is where the two sorted runs meet | `O(log n)` |
| `SortedRun` | a slice window `[lo, hi]` of absolute indices | each run is plainly ascending, so it answers "can the target be here" by its two ends and finds it by classic binary search | `O(1)` range check, `O(log n)` find |

## Solving Direction

- A rotated array is two ascending runs: `[0, p-1]` and `[p, n-1]`, where `p` is the index of the minimum.
- Every value in the left run is greater than every value in the right run, so the target can live in at most one run, decided by comparing it with the run's end values.
- Find `p` with the pivot binary search (compare `mid` with `hi`), then binary search only the chosen run: two `O(log n)` passes, `O(1)` space.
- Linear scan is `O(n)` and breaks the stated requirement; plain binary search on the whole array fails because the array is not globally sorted.

## Sub-problems

1. Locate the rotation pivot (index of the minimum) -> `rotation_pivot.go` (`RotationPivot.Index`), `O(log n)` time, `O(1)` space.
2. Decide whether a target can lie in an ascending window and, if so, binary search it returning an absolute index -> `sorted_run.go` (`SortedRun.Covers`, `SortedRun.Find`), `O(1)` / `O(log n)`.
3. Split the array at the pivot into two runs and ask the one that covers the target -> `search_in_rotated_sorted_array.go` (`Search`), `O(1)` on top of 1 and 2.

## Composition

`Search` gets `p` from `RotationPivot`, builds `SortedRun`s for `[p, n-1]` and `[0, p-1]`, and returns `Find` from the first run that `Covers` the target, else `-1`. The pivot finder knows nothing about targets; `SortedRun` knows nothing about rotation.

Variants swap one piece:

- Duplicates allowed (LeetCode 81, return bool) -> swap the pivot finder for one that shrinks `hi--` on `nums[mid] == nums[hi]`; worst case `O(n)`.
- Find minimum only (LeetCode 153) -> `RotationPivot` alone, which is `general/medium/rotation_count/`.
- Single-pass version -> fold both steps into one loop that checks which half of `[lo, mid, hi]` is sorted; same complexity, fewer reusable parts.

## Edge Cases

- Platform examples verbatim: `([4,5,6,7,0,1,2], 0)` -> `4`, `([4,5,6,7,0,1,2], 3)` -> `-1`, `([1], 0)` -> `-1`.
- Single element that matches.
- Not rotated (`p = 0`, left run empty).
- Target at the pivot, at index `0`, at the last index, and at the end of the left run.
- Target smaller than every value, larger than every value, and between the two runs' ranges but missing.
- Two elements, rotated and not.
- Empty input returns `-1` (outside constraints, must not panic).
- Every rotation of arrays of length `1..64`, every present value and gaps between them.
- Large input (`n = 10⁶`), guarded by `testing.Short()`.

## Related Problems

- [Rotation Count of a Circularly Sorted Array (LC-153)](../rotation_count/README.md): 透過二分搜尋定位旋轉陣列極小值位置，計算原始排序陣列的旋轉偏移量。

