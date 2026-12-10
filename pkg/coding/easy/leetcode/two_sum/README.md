---
platform: general
level: easy
number: LC-1
time_complexity: easy O(N x N) -> hard O(N)
space_complexity: easy O(1) -> hard O(N)
---

# Two Sum

general (from an interview question bank), easy, Data Structures & Algorithms. Same question as LeetCode 1. Business analogy: a cashier looking for the one coupon in the drawer that, added to the item on the counter, makes the exact bill; they remember every coupon already seen instead of re-scanning the drawer for each item.

## Problem

Given an array of integers `nums` and an integer `target`, return the indices of the two numbers that add up to `target`. The same element may not be used twice. If no pair exists, return an empty slice. If several pairs exist, return the pair that appears first.

```go
func TwoSum(nums []int, target int) []int
```

Constraints (assumed, typical for this question): `len(nums)` up to `10⁴`-`10⁵`, values and `target` fit in `int`, values may be negative, zero, or repeated.

Example: `nums = [2, 7, 11, 15], target = 9` gives `[0, 1]` because `2 + 7 = 9`.

"Appears first" is read as `the pair that completes earliest while scanning left to right`: smallest second index `j`, and for that `j` the smallest first index `i`. For `[1, 2, 3, 4], target = 5` the answer is `[1, 2]` (completes at index 2), not `[0, 3]`.

## 解題口訣

> **口訣:** 由左向右單次掃描, 先查 Hash Map 是否已存在 target - nums[j], 命中即回傳 [i, j]; 未命中再把當前值首次出現索引存入表中.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `map[int]int` complement index | value -> index of its **first** occurrence among elements already scanned | turns "is there an earlier `x` with `x = target - v`?" into one hash lookup; keeping the first index gives the earliest `i` for ties | `O(1)` average lookup and insert, `O(n)` space |
| `[]int` result | `[i, j]` or empty | the answer shape | `O(1)` |

## Solving Direction

- For each `j`, the partner is fully determined: `target - nums[j]`. The question becomes "have I already seen that value, and where?".
- Invariant: before visiting `j`, the index holds every value in `nums[0..j-1]` mapped to its first index. Look up before inserting, so an element never pairs with itself.
- The first `j` whose complement is found is the earliest completing pair; stop there.
- Naive checks every `(i, j)`: `O(n²)` = `5·10⁹` pair checks at `n = 10⁵`. One pass with the hash index is `O(n)`.

## Sub-problems

1. Remember seen values and answer "where did value `x` first appear?" -> `complement_index.go` (`ComplementIndex.Find`, `ComplementIndex.Record`), `O(1)` average each.
2. Scan left to right, ask the index for `target - v`, record `v` afterwards, stop on the first hit -> `two_sum.go` (`TwoSum`), `O(n)` time, `O(n)` space.

## Composition

`TwoSum` builds one `ComplementIndex`, and for each `(j, v)` calls `Find(target - v)`; on a hit it returns `[i, j]`, otherwise `Record(v, j)`. The index never knows about `target`; the scan never touches the map.

Variants swap one piece:

- Sorted input (Two Sum II) -> replace the index with two pointers, `O(1)` space.
- Count all pairs / return every pair -> keep the scan, change the index to value -> list of indices.
- Three Sum -> sort, fix one element, run the two-pointer variant on the rest.

## Edge Cases

- Platform examples verbatim (`[2,7,11,15]/9`, `[3,2,4]/6`).
- Duplicate values forming the pair: `[3, 3], target = 6` -> `[0, 1]`.
- Element must not pair with itself: `[3, 2, 4], target = 6` must not return `[0, 0]`.
- No pair: `[1, 2, 3], target = 100` -> `[]`.
- Empty and single-element input -> `[]`.
- Negative numbers and zero: `[-3, 4, 3, 90], target = 0` -> `[0, 2]`; `[0, 4, 3, 0], target = 0` -> `[0, 3]`.
- Several pairs: earliest completing pair wins (`[1, 2, 3, 4], target = 5` -> `[1, 2]`); repeated earlier value keeps its first index (`[2, 2, 7], target = 9` -> `[0, 2]`).
- Large input (`n = 10⁵`, answer at the very end) that would TLE the `O(n²)` scan; guarded by `testing.Short()`.

## Related Problems

- [Continuous Subarray Sum (LC-523)](../../../medium/leetcode/continuous_subarray_sum/README.md): 同樣運用 Hash 記錄最早出現的狀態索引以實現單次遍歷 $O(N)$ 判定，將「補數配對」推廣至「前綴和餘數同餘配對」。

