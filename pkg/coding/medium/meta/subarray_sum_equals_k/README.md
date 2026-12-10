---
platform: leetcode
level: medium
company: meta
number: LC-560
time_complexity: easy O(N^2) -> hard O(N)
space_complexity: O(N)
---

# Subarray Sum Equals K

- Business analogy: In a ledger stream with both credits and debits, count how many contiguous time windows net out to an exact `targetSum`.

## Problem

Given an integer array `nums` (which may contain negative numbers and zeros) and an integer `targetSum`, find the total number of non-empty contiguous subarrays whose elements sum to `targetSum`.

- **Conditions**:
  - Elements can be negative, zero, or positive, so sliding window monotonicity does not hold.
  - Subarrays must be contiguous (`nums[i..j]` with `i <= j`).
- **Flow**:
  1. Initialize `prefixCount = map[int]int{0: 1}` and `runningSum = 0`.
  2. For each `val` in `nums`, update `runningSum += val`.
  3. Add `prefixCount[runningSum - targetSum]` to `totalMatches`.
  4. Increment `prefixCount[runningSum]`.
- **What It Looks For**: An integer representing the total count of contiguous subarrays summing to `targetSum`.

### Signature

```go
func SubarraySum(nums []int, targetSum int) int
```

### Constraints

- $1 \le \text{len}(\text{nums}) \le 2 \times 10^4$
- $-1000 \le \text{nums}[i] \le 1000$
- $-10^7 \le \text{targetSum} \le 10^7$

### Worked Example

Input: `nums = [1, 2, 3, -2, 2]`, `targetSum = 3`

```mermaid
flowchart LR
    S0["init {0:1}"] --> S1["+1 -> sum=1, need -2 (0), map {0:1,1:1}"]
    S1 --> S2["+2 -> sum=3, need 0 (+1 -> total=1), map {0:1,1:1,3:1}"]
    S2 --> S3["+3 -> sum=6, need 3 (+1 -> total=2)"]
    S3 --> S4["-2 -> sum=4; +2 -> sum=6, need 3 (+1 -> total=3)"]
```

- Matches: `[1,2]`, `[3]`, `[3,-2,2]` -> Output: `3`.

### Go 參考實作

```go
func SubarraySum(nums []int, targetSum int) int {
	prefixCount := map[int]int{0: 1} // 前綴和 0 預設出現 1 次
	runningSum, totalMatches := 0, 0

	for _, val := range nums {
		runningSum += val
		totalMatches += prefixCount[runningSum-targetSum] // 先查左邊有幾個可砍掉的前綴
		prefixCount[runningSum]++                         // 再把當前前綴和存入表
	}
	return totalMatches
}
```

## 解題口訣

> **口訣:** 先查表看差值, 再把當前前綴入表; 左邊砍掉前綴, 剩下剛好等於 K.

## Sub-problems

1. Prefix Sum Frequency Counter -> `subarray_sum.go` (`SubarraySum`), $O(N)$ time, $O(N)$ space.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `prefixCount` | `map[int]int` | counts occurrences of each running prefix sum | $O(N)$ space |

## Solving Direction

- Subarray `(i, j]` sums to `targetSum` iff `prefix[j] - prefix[i] == targetSum`, i.e. `prefix[i] == prefix[j] - targetSum`.

## Composition

```mermaid
flowchart LR
    Client["main.go"] --> Entry["SubarraySum"]
    Entry --> Map["prefixCount map[int]int"]
```

## Edge Cases

- Negative numbers and zeros: handled naturally by prefix sum map.
- `targetSum == 0` with `[0, 0, 0]`: returns `6`.
