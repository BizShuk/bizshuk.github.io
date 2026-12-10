---
platform: general
level: medium
number: LC-523
time_complexity: easy O(N x N) -> hard O(N)
space_complexity: easy O(1) -> hard O(min(N, K))
---

# Continuous Subarray Sum

general (from Interview Query), hard, Data Structures & Algorithms. Same question as LeetCode 523. Business analogy: in a stream of ledger entries, find any run of two or more consecutive entries whose total settles into whole batches of `k` units.

## Problem

Given an integer array `nums` and an integer `k`, return `true` if `nums` has a contiguous subarray of **at least two elements** whose sum is a multiple of `k` (`0` counts as a multiple of every `k`).

```go
func CheckSubarraySum(nums []int, divisor int) bool
```

Constraints (assumed, typical for this question): `len(nums)` up to `10⁵`, `nums[i]` may be `0` or negative, `k` may be `0` or negative. `nil` input returns `false`.

Example: `nums = [23, 2, 4, 7], k = 6` gives `true` because `[2, 4]` sums to `6`.

## 解題口訣

> **口訣:** 前綴和同餘 `mod k` 代表中間段差為 `k` 的倍數; 雜湊表只記最早索引 (預埋 `0 -> -1`), 同餘重逢且距離 `>= 2` 即成立.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| running prefix remainder (`int`) | `(nums[0] + ... + nums[i]) mod k`, normalised into `[0, |k|)` | two prefixes with equal remainder differ by a multiple of `k` | `O(1)` per element |
| `map[int]int` earliest index | remainder -> first index where it appeared, seeded `0 -> -1` | keeping the **earliest** index maximises the subarray length, so the "length >= 2" check never misses | `O(1)` lookup/insert, `O(min(n, |k|))` space |

## Solving Direction

- `sum(i+1..j) = P[j] - P[i]`, so the sum is a multiple of `k` exactly when `P[i] mod k == P[j] mod k`.
- Scan once, keep the first index of each remainder; a repeat at distance `>= 2` is the answer.
- Seed remainder `0` at index `-1` so a qualifying prefix starting at index `0` is detected.
- Naive checks all `O(n²)` subarrays = `5·10⁹` additions for `n = 10⁵`; the remainder index makes it `O(n)` time, `O(n)` space (Challenge 1 and 2).
- `k == 0` means "sum equals 0": store the raw prefix sum instead of a remainder. Negative `k` behaves like `|k|`.

## Sub-problems

1. Map a running prefix sum to a canonical key under modulus `k` (non-negative remainder, `k == 0` and negative `k` handled) -> `modulus.go` (`Modulus.Key`), `O(1)`.
2. Remember the first index of each key and answer "was this key seen at least `gap` positions ago?" -> `earliest_index.go` (`EarliestIndex.SeenAtLeast`), `O(1)` amortised.
3. Scan `nums`, feed each prefix key into 2, stop on the first hit -> `continuous_subarray_sum.go` (`CheckSubarraySum`), `O(n)` total.

## Composition

`CheckSubarraySum` rejects arrays shorter than two, builds a `Modulus` for `k` and an `EarliestIndex` seeded with key `0` at `-1`, then streams the running sum through `Modulus.Key` into `EarliestIndex.SeenAtLeast(key, i, 2)`. A variant asking for a minimum length `L` changes only the `gap` argument; a variant asking "sum equals target" swaps `Modulus` for a key of `P[j] - target` lookups (LeetCode 560 shape), keeping `EarliestIndex`.

## Edge Cases

- `nil` / empty / single element -> `false`.
- `[5, 0, 0, 0], k = 3`: two zeros sum to `0` -> `true`.
- Single element that is a multiple (`[6], k = 6`, or `[1, 6], k = 6`) -> `false`: length 1 does not count.
- Whole array from index 0 qualifies (`[2, 4], k = 6`) -> `true`, needs the `-1` seed.
- Equal remainders adjacent only (`[1, 6], k = 6`) -> `false`; `[2, 6, 6], k = 6` -> `true` only if the earliest index is not overwritten.
- `k = 0`: `[0, 0]` -> `true`, `[1, 0]` -> `false`.
- Negative numbers and negative `k` (`[-1, 7], k = -6`) -> `true`.
- `k = 1`: any array of length `>= 2` -> `true`.
- Large `n = 10⁵` with no answer finishes in linear time (guarded by `testing.Short()`).

## Related Problems

- [Two Sum (LC-1)](../../../easy/leetcode/two_sum/README.md): 透過雜湊表記錄已走訪元素的初次索引以在單次遍歷完成配對檢索，為前綴和餘數索引 (Earliest Index Map) 的前置基礎模式。

