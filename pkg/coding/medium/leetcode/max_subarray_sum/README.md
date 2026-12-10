---
platform: general
level: medium
number: LC-53
time_complexity: easy O(N x N) -> hard O(N)
space_complexity: easy O(1) -> hard O(1)
---

# Maximum Subarray Sum

- Platform: general (interview question, no judge link), level: medium
- Same problem as LeetCode 53 "Maximum Subarray"
- Business analogy: find the best consecutive stretch of days in a daily P&L, the window a trader wishes they had held through.

## Problem

Given an integer array `nums`, return the maximum sum of a non-empty contiguous subarray.

```go
func MaxSubarraySum(nums []int) int
func MaxSubarray(nums []int) Span // the subarray [Start, End] that achieves the sum
```

Constraints (assumed, typical for the question): `0 <= n <= 10^5`, `-10^4 <= nums[i] <= 10^4`. Empty input is not defined by the statement; this solution returns `0` and an empty `Span`.

Challenges: O(n) time, O(1) extra space.

Worked example: `[2, 3, -2, 4]`

| i | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| nums[i] | 2 | 3 | -2 | 4 |
| best ending at i | 2 | 5 | 3 | 7 |
| decision | start | extend | extend | extend |
| best so far | 2 | 5 | 5 | 7 |

Answer = `7`, span `[0, 3]`. For `[1, -1, -5, -4]` the answer is the single element `1`.

## 解題口訣

> **口訣:** 負的前綴只會拖累後面, 當累加小於自己就果斷重開; 邊掃邊記歷史最大, 全負陣列初值取首元素.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `[]int` nums (read-only) | the input series | one left-to-right pass is enough | O(1) per step |
| `Span` value | start, end, sum of one subarray | the answer is one contiguous range; carrying bounds costs nothing extra | O(1) |
| `KadaneScanner` | the best span ending at the current index + the best span seen | the only state the recurrence needs, so O(1) space | O(1) per `Push` |

## Solving Direction

- Invariant: `cur` = best subarray that must end at index `i`; `best` = best subarray anywhere in `[0, i]`.
- Recurrence: `cur(i) = max(nums[i], cur(i-1) + nums[i])`; a negative running prefix only drags the next element down, so drop it and restart at `i`.
- `best` starts from the first element, not `0`, so all-negative arrays return their largest element.
- Naive enumeration of every `(i, j)` pair is O(n^2) (O(n^3) without prefix sums), which TLEs at `n = 10^5`; Kadane is one O(n) pass with O(1) state.

## Sub-problems

1. Represent a candidate subarray and extend it by one element -> `span.go`, type `Span`, `Extend` O(1).
2. Maintain best-ending-here and best-so-far while streaming elements -> `kadane_scanner.go`, type `KadaneScanner`, `Push` O(1), `Best` O(1).
3. Feed the array into the scanner and expose the judge API -> `max_subarray_sum.go`, `MaxSubarraySum` / `MaxSubarray`, O(n) time, O(1) space.

## Composition

`MaxSubarray` builds a `KadaneScanner`, pushes every element, and returns `Best()`; `MaxSubarraySum` returns its `Sum`. The scanner owns the restart-or-extend decision; `Span` only knows its bounds and sum. Because the scanner is streaming, it also works on an unbounded feed.

Variants swap one component:

- Maximum product subarray (LeetCode 152): replace `KadaneScanner` with one that tracks both max and min ending here.
- Circular array (LeetCode 918): run the scanner for max and for min; answer is `max(best, total - minBest)`.
- Length at least k, or at most one deletion (LeetCode 1186): the scanner gains a second state; `Span` is reused.

## Edge Cases

- both platform examples verbatim
- empty input -> `0`, empty span
- single element, positive and negative
- all negative -> the largest single element, not `0`
- all positive -> the whole array
- negative prefix dropped (`[-3, 4, -1, 2]` -> `5`)
- zero-sum restart and zeros (`[0, -1, 0]` -> `0`)
- ties keep the earliest span
- large random input cross-checked against an O(n^2) prefix-sum brute force

## Related Problems

- [Maximum Redundancy of Operational Servers](../../amazon/max_server_redundancy/README.md): 透過雙重 Kadane (Dual Kadane) 掃描技術分別維護連續子字串反轉的最大增益與最大損失，並結合離散介值定理求得系統伺服器運作數量之冗餘度。

