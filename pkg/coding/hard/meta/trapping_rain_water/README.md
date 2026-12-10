---
platform: leetcode
level: hard
company: meta
number: LC-42
time_complexity: easy O(N) space -> hard O(N) time, O(1) space
space_complexity: O(1)
---

# Trapping Rain Water

- Business analogy: Given a 1D terrain elevation profile, compute the total volume of water trapped in valleys between taller walls.

## Problem

Given `heights` representing an elevation map where each bar has width `1` and height `heights[i]`, compute how much total rainwater can be trapped after raining.

- **Conditions**:
  - Water at index `i` is bounded by `min(maxLeft[i], maxRight[i]) - heights[i]` (clamped at `0`).
  - Bars at the outer edges cannot trap water on the outside.
- **Flow**:
  1. Initialize two pointers `leftPtr = 0`, `rightPtr = len(heights) - 1`, and running maxima `leftMax = 0`, `rightMax = 0`.
  2. While `leftPtr < rightPtr`, compare `heights[leftPtr]` and `heights[rightPtr]`.
  3. Advance the smaller side: update its running max or add `sideMax - heights[ptr]` to `trappedWater`, then move the pointer inward.
- **What It Looks For**: An integer representing the total units of trapped rainwater.

### Signature

```go
func Trap(heights []int) int
```

### Constraints

- $1 \le \text{len}(\text{heights}) \le 2 \times 10^4$
- $0 \le \text{heights}[i] \le 10^5$

### Worked Example

Input: `heights = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]`

```mermaid
flowchart LR
    P1["left=0(0) < right=11(1) -> leftMax=0, left=1"] --> P2["left=2(0) < right=11(1) -> trap += 1-0 = 1"]
    P2 --> P3["Pointers meet at peak 3 -> total trapped = 6"]
```

- Output: `6`.

### Go 參考實作

```go
func Trap(heights []int) int {
	leftPtr, rightPtr := 0, len(heights)-1
	leftMax, rightMax, trappedWater := 0, 0, 0

	for leftPtr < rightPtr {
		if heights[leftPtr] < heights[rightPtr] {
			if heights[leftPtr] >= leftMax {
				leftMax = heights[leftPtr]
			} else {
				trappedWater += leftMax - heights[leftPtr]
			}
			leftPtr++
		} else {
			if heights[rightPtr] >= rightMax {
				rightMax = heights[rightPtr]
			} else {
				trappedWater += rightMax - heights[rightPtr]
			}
			rightPtr--
		}
	}
	return trappedWater
}
```

## 解題口訣

> **口訣:** 誰比較矮, 誰就先移動; 比最高牆矮就加水量, 比牆高就更新牆.

## Sub-problems

1. Inward Two-Pointer Boundary Tracker -> `trapping_rain_water.go` (`Trap`), $O(N)$ time, $O(1)$ space.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `leftPtr`, `rightPtr` | two inward pointers | water level bounded by shorter side | $O(1)$ space |

## Solving Direction

- When `heights[leftPtr] < heights[rightPtr]`, we know `rightMax >= heights[rightPtr] > heights[leftPtr] >= leftMax` (if `leftMax` was smaller), so `leftMax` is guaranteed to be the limiting wall at `leftPtr`.

## Composition

```mermaid
flowchart LR
    Client["main.go"] --> Entry["Trap"]
    Entry --> TwoPtr["Two-Pointer Boundary Scan"]
```

## Edge Cases

- Fewer than 3 bars: cannot trap water, returns `0`.
- Strictly monotonic elevations: returns `0`.
