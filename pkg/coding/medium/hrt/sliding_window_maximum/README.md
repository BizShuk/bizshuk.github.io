---
platform: leetcode
level: medium
company: hrt
number: LC-239
time_complexity: easy O(N * K) -> hard O(N)
space_complexity: O(K)
---

# Sliding Window Maximum

- Business analogy: In a market-data aggregator, compute the rolling peak price over the last `windowSize` ticks in $O(1)$ amortized time per tick.

## Problem

Given an integer array `nums` and a sliding window size `windowSize`, slide the window one position at a time from left to right and record the maximum element in each window.

- **Conditions**:
  - Only full windows of length `windowSize` are recorded (`len(nums) - windowSize + 1` outputs).
  - You can only see the `windowSize` elements currently inside the window.
- **Flow**:
  1. Pop the front of `deque` if its index is out of the current window (`<= right - windowSize`).
  2. Pop indices from the back of `deque` while `nums[back] <= nums[right]` to maintain a strictly decreasing value order.
  3. Push `right` onto the back of `deque`.
  4. Once `right >= windowSize - 1`, append `nums[deque[0]]` to `result`.
- **What It Looks For**: An `[]int` slice containing the maximum of each consecutive window of size `windowSize`.

### Signature

```go
func MaxSlidingWindow(nums []int, windowSize int) []int
```

### Constraints

- $1 \le \text{len}(\text{nums}) \le 10^5$
- $-10^4 \le \text{nums}[i] \le 10^4$
- $1 \le \text{windowSize} \le \text{len}(\text{nums})$

### Worked Example

Input: `nums = [1, 3, -1, -3, 5, 3, 6, 7]`, `windowSize = 3`

```mermaid
flowchart LR
    W1["[1,3,-1] -> deque=[3,-1] -> max 3"] --> W2["[3,-1,-3] -> max 3"]
    W2 --> W3["[-1,-3,5] -> 5 evicts all -> max 5"]
    W3 --> W4["[5,3,6] -> max 6 -> [3,6,7] -> max 7"]
```

- Output: `[3, 3, 5, 5, 6, 7]`.

### Go 參考實作

```go
func MaxSlidingWindow(nums []int, windowSize int) []int {
	if len(nums) == 0 || windowSize <= 0 {
		return nil
	}
	deque := make([]int, 0, len(nums))
	result := make([]int, 0, len(nums)-windowSize+1)

	for right, val := range nums {
		for len(deque) > 0 && nums[deque[len(deque)-1]] <= val {
			deque = deque[:len(deque)-1] // 淘汰隊尾較小或同值較舊的索引
		}
		deque = append(deque, right)
		if deque[0] <= right-windowSize {
			deque = deque[1:] // 隊頭滑出視窗左邊界即移除
		}
		if right >= windowSize-1 {
			result = append(result, nums[deque[0]])
		}
	}
	return result
}
```

## 解題口訣

> **口訣:** 隊尾踢掉又舊又小, 新索引入隊; 隊頭過期就移出, 視窗滿了取隊頭.

## Sub-problems

1. Monotonic Decreasing Deque -> `sliding_window_maximum.go` (`MaxSlidingWindow`), $O(N)$ time, $O(K)$ space.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `deque` | `[]int` of indices | maintains strictly decreasing values for $O(1)$ max query | $O(K)$ space |

## Solving Direction

- Any older element smaller than or equal to the incoming element can never be the maximum of the current or any future window, so it is safely evicted immediately.

## Composition

```mermaid
flowchart LR
    Client["main.go"] --> Entry["MaxSlidingWindow"]
    Entry --> Deque["Monotonic Deque []int"]
```

## Edge Cases

- `windowSize == 1`: returns copy of `nums`.
- `len(nums) == 0` or `windowSize <= 0`: returns `nil`.
