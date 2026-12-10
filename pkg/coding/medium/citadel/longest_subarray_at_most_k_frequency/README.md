---
platform: leetcode
level: medium
company: citadel
number: LC-2958
time_complexity: easy O(N^2) -> hard O(N)
space_complexity: O(N)
---

# Length of Longest Subarray With at Most K Frequency

- Business analogy: In a rate-limiting monitor, find the longest continuous request burst window where no single client ID exceeds `maxFreq` occurrences.

## Problem

Given an integer array `nums` and an integer `maxFreq`, find the length of the longest contiguous subarray in which every distinct value appears at most `maxFreq` times.

- **Conditions**:
  - A subarray is a contiguous non-empty slice of `nums`.
  - Every element `v` inside the chosen subarray must satisfy `count(v) <= maxFreq`.
- **Flow**:
  1. Maintain a sliding window `[left, right]` and a frequency map `freqMap` of elements inside the window.
  2. Expand `right`, incrementing `freqMap[nums[right]]`.
  3. While `freqMap[nums[right]] > maxFreq`, decrement `freqMap[nums[left]]` and advance `left`.
  4. Update `bestLen = max(bestLen, right - left + 1)`.
- **What It Looks For**: An integer representing the maximum length of a valid contiguous subarray.

### Signature

```go
func MaxSubarrayLength(nums []int, maxFreq int) int
```

### Constraints

- $1 \le \text{len}(\text{nums}) \le 10^5$
- $1 \le \text{nums}[i] \le 10^9$
- $1 \le \text{maxFreq} \le \text{len}(\text{nums})$

### Worked Example

Input: `nums = [1, 2, 3, 1, 2, 3, 1, 2]`, `maxFreq = 2`

```mermaid
flowchart LR
    W1["[0..5] [1,2,3,1,2,3]: all counts <= 2 (len 6)"] --> W2["right=6 (val=1): count[1]=3 > 2 -> shrink left to 1"]
    W2 --> W3["[1..7] [2,3,1,2,3,1,2]: count[2]=3 > 2 -> shrink left to 2 -> [2..7] (len 6)"]
```

- Output: `6`.

## 解題口訣

> **口訣:** 右指標擴張並累計頻率, 一旦當前元素超過上限就持續右移左指標收縮窗口直到合規, 全程維持合法窗口長度最大值.

## Sub-problems

1. Sliding Window Frequency Cap -> `max_subarray_length.go` (`MaxSubarrayLength`), $O(N)$ time, $O(N)$ space.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `freqMap` | `map[int]int` | tracks element counts in current window | $O(N)$ space |

## Solving Direction

- Since `[left, right-1]` is already valid, only `nums[right]` can breach `maxFreq`, so shrinking `left` until `freqMap[nums[right]] <= maxFreq` restores validity in $O(N)$ amortized time.

## Composition

```mermaid
flowchart LR
    Client["main.go"] --> Entry["MaxSubarrayLength"]
    Entry --> Map["freqMap map[int]int"]
```

## Edge Cases

- `maxFreq <= 0` or empty slice: return `0`.
- All elements unique: entire array is valid (`len(nums)`).
