---
platform: leetcode
level: medium
company: meta
number: LC-347
time_complexity: easy O(N log N) -> hard O(N)
space_complexity: O(N)
---

# Top K Frequent Elements

- Business analogy: Given a stream of event IDs or ticker symbols, identify the top `targetCount` most active items in linear time without running a full comparison sort.

## Problem

Given an integer array `nums` and an integer `targetCount`, return the `targetCount` most frequent elements. You may return the answer in any order.

- **Conditions**:
  - `targetCount` is guaranteed to be in `[1, uniqueCount(nums)]`.
  - The answer is guaranteed to be unique (no frequency tie at the `targetCount` cutoff).
  - Target time complexity must be better than $O(N \log N)$.
- **Flow**:
  1. Count the frequency of each distinct value in `nums` using `freqMap`.
  2. Allocate `buckets := make([][]int, len(nums)+1)` where `buckets[freq]` stores all values appearing `freq` times.
  3. Scan `freq` downward from `len(nums)` to `1`, appending elements from `buckets[freq]` into `result` until `len(result) == targetCount`.
- **What It Looks For**: A slice of `targetCount` integers representing the highest-frequency elements in `nums`.

### Signature

```go
func TopKFrequent(nums []int, targetCount int) []int
```

### Constraints

- $1 \le \text{len}(\text{nums}) \le 10^5$
- $-10^4 \le \text{nums}[i] \le 10^4$
- $1 \le \text{targetCount} \le \text{uniqueCount}(\text{nums})$

### Worked Example

Input: `nums = [1, 1, 1, 2, 2, 3]`, `targetCount = 2`

```mermaid
flowchart LR
    S1["freqMap: {1:3, 2:2, 3:1}"] --> S2["buckets[3]=[1], buckets[2]=[2], buckets[1]=[3]"]
    S2 --> S3["Scan freq 6..1 -> collect [1, 2]"]
```

- Output: `[1, 2]`.

![Problem Diagram](problem.svg)

## 解題口訣

> **口訣:** 先用雜湊記次數，再拿次數當桶號；由高往低倒著收，湊滿 K 個就收工。

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `freqMap` | `map[int]int` (`val -> freq`) | counts occurrences in $O(1)$ average per element | $O(N)$ space |
| `buckets` | `[][]int` indexed by frequency | groups values by frequency without comparison sorting | $O(N)$ space |

## Solving Direction

- Sorting unique elements by frequency takes $O(N \log N)$, and maintaining a size-$K$ min-heap takes $O(N \log K)$.
- Because no element can appear more than `len(nums)` times, frequency is bounded by `[1 .. len(nums)]`, enabling Bucket Sort in strict $O(N)$ time.

## Sub-problems

1. Frequency Counting & Bucket Selection -> `frequency_bucket_selector.go` (`FrequencyBucketSelector.TopKFrequent`), $O(N)$ time, $O(N)$ space.

## Composition

```mermaid
flowchart LR
    Client["main.go"] --> Entry["TopKFrequent"]
    Entry --> Selector["FrequencyBucketSelector"]
    Selector --> Map["freqMap (Count)"]
    Selector --> Buckets["buckets[freq] (Reverse Scan)"]
```

## Edge Cases

- Single element `nums = [1], targetCount = 1`: `buckets[1] = [1]`, returns `[1]`.
- All elements identical `nums = [5, 5, 5], targetCount = 1`: `buckets[3] = [5]`, returns `[5]`.
- `targetCount` equals the number of unique elements: returns all unique elements in $O(N)$.
