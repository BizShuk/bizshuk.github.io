---
platform: general
level: hard
number: LC-42
time_complexity: easy O(N x N) -> hard O(N)
space_complexity: easy O(N) -> hard O(1)
---

# Trapping Rain Water

- Platform: general (interview question, 13 reported interviews)
- Level: hard
- Business analogy: a row of dams of different heights; each gap holds as much water as the lower of the tallest dam on its left and the tallest dam on its right allows.

## Problem

Given non-negative bar heights of width 1, return how many units of water stay trapped after rain.

```go
func Trap(heights []int) int
```

- `0 <= len(heights)`, `heights[i] >= 0`
- Water above bar `i` = `min(maxLeft(i), maxRight(i)) - heights[i]`, never negative.

Worked example `[5, 0, 4]`: at index 1, `maxLeft = 5`, `maxRight = 4`, so the level is `min(5, 4) = 4` and the water is `4 - 0 = 4`. Ends hold nothing. Total `4`.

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

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `Boundary` (running max) | tallest bar seen so far from one side | the water level on that side only ever rises | `O(1)` per bar |
| `TwoPointerScanner` (two indices + two `Boundary`) | the unsettled window `[left, right]` | the side with the lower boundary is already fully determined | `O(n)` time, `O(1)` space |

## Solving Direction

- Invariant: every bar outside `[left, right]` is settled; the water on a bar depends only on the shorter of its two boundaries.
- If `leftMax <= rightMax`, the bar at `left` is capped by `leftMax`: some bar on the right is at least that tall, so the unknown middle cannot lower the level. Settle `left` and move inward; symmetric for the right.
- Naive: scan both directions for every bar, `O(n^2)` and TLE at `n = 10^5`. Prefix/suffix max arrays are `O(n)` but `O(n)` memory; two pointers drop the arrays.

## Sub-problems

1. Track the water level of one side and report the water above a bar -> [boundary.go](boundary.go) `Boundary`, `O(1)` per bar.
2. Decide which side is settled and walk inward until the window closes -> [two_pointer_scanner.go](two_pointer_scanner.go) `TwoPointerScanner`, `O(n)` total.
3. Expose the judge API -> [two_pointer_scanner.go](two_pointer_scanner.go) `Trap`.

## Composition

`Trap` builds a `TwoPointerScanner` over the heights and returns `Total()`. The scanner owns two `Boundary` values and asks the lower one to absorb the next bar.

Variants:

- Return per-bar water (to draw it): change `TwoPointerScanner` to record each `Absorb` result instead of summing.
- 2D elevation map (LeetCode 407): replace `TwoPointerScanner` with a min-heap frontier over the grid border; `Boundary` stays the same idea (level only rises).

## Edge Cases

- Platform examples: `[5, 0, 4] -> 4`, `[1, 1, 1] -> 0`
- Empty, one bar, two bars: `0`
- Strictly increasing / strictly decreasing: `0`
- Valley `[3, 0, 0, 3] -> 6`; peak in the middle `[0, 3, 0] -> 0`
- Multiple basins with an inner peak `[0,1,0,2,1,0,1,3,2,1,2,1] -> 6`
- Tall wall only on one side `[4, 2, 0, 3, 2, 5] -> 9`
- Large input `[H, 0 ... 0, H]` with `n = 10^6`, which TLEs the `O(n^2)` scan
