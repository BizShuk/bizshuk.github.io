---
platform: leetcode
level: hard
company: citadel
number: LC-84
time_complexity: easy O(N x N) -> hard O(N)
space_complexity: easy O(1) -> hard O(N)
---

# Largest Rectangle in Histogram

- Business analogy: Given a 1D bar chart of consecutive time-slot capacities or order-book depths, find the largest contiguous rectangular capacity block that can be sustained across adjacent bars.

## Problem

Given an array of integers `heights` representing the histogram's bar heights where the width of each bar is `1`, return the area of the largest rectangle in the histogram.

- **Conditions**:
  - Every bar has unit width `1` and non-negative height `heights[barIdx]`.
  - Any rectangle spanning indices `[leftWallIdx + 1 .. rightWallIdx - 1]` has height limited by the **shortest** bar inside that span.
- **Flow**:
  1. Maintain a monotonic increasing stack of bar indices (`stack`), representing bars whose right boundary has not yet been found.
  2. Scan `barIdx` from `0` to `len(heights)` (treating `barIdx == len(heights)` as a trailing sentinel bar of height `0` to flush all remaining bars).
  3. While `stack` is non-empty and `currentHeight < heights[stack[len(stack)-1]]`:
     - Pop `poppedIdx` as the limiting height `barHeight = heights[poppedIdx]`.
     - The new stack top `leftWallIdx` (or `-1` if empty) is the first strictly shorter bar to the left.
     - Compute `rectWidth = barIdx - leftWallIdx - 1` and update `maxArea = max(maxArea, barHeight * rectWidth)`.
  4. Push `barIdx` onto `stack`.
- **What It Looks For**: An integer representing the maximum rectangular area achievable inside the histogram.

### Signature

```go
func LargestRectangleArea(heights []int) int
```

### Constraints

- $1 \le \text{len}(\text{heights}) \le 10^5$
- $0 \le \text{heights}[i] \le 10^4$

### Worked Example

Input: `heights = [2, 1, 5, 6, 2, 3]`

```mermaid
flowchart LR
    S1["idx=0(h=2) push [0]"] --> S2["idx=1(h=1) pop 0: 2*1=2, push [1]"]
    S2 --> S3["idx=2,3 push [1,2,3] (h=1,5,6)"]
    S3 --> S4["idx=4(h=2) pop 3(6*1=6), pop 2(5*2=10)"]
    S4 --> S5["sentinel(h=0) flush [1,4,5] -> maxArea = 10"]
```

- Output: `10` (bars at indices `2` and `3` form a rectangle of height `5` and width `2`).

![Problem Diagram](problem.svg)

### Go 參考實作

```go
func LargestRectangleArea(heights []int) int {
	barCount := len(heights)
	stack := make([]int, 0, barCount+1)
	maxArea := 0

	for barIdx := 0; barIdx <= barCount; barIdx++ {
		currentHeight := 0
		if barIdx < barCount {
			currentHeight = heights[barIdx]
		}

		for len(stack) > 0 && currentHeight < heights[stack[len(stack)-1]] {
			poppedIdx := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			barHeight := heights[poppedIdx]

			leftWallIdx := -1
			if len(stack) > 0 {
				leftWallIdx = stack[len(stack)-1]
			}
			rectWidth := barIdx - leftWallIdx - 1
			if area := barHeight * rectWidth; area > maxArea {
				maxArea = area
			}
		}
		stack = append(stack, barIdx)
	}
	return maxArea
}
```

## 解題口訣

> **口訣:** 遇到更矮就結算，彈出高度當矩形高；右界是當前，左界是新棧頂，尾端補零全清空。

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `stack` | `[]int` of bar indices | maintains strictly/weakly increasing heights so each pop reveals both left and right shorter walls | $O(N)$ space, amortized $O(1)$ per push/pop |

## Solving Direction

- Unlike **Trapping Rain Water** (which depends on the tallest walls on both sides), a rectangle's top must be flat, so its height is capped by the **shortest** bar inside its span.
- Checking all pairs `(left, right)` takes $O(N^2)$ time. Using a monotonic increasing stack, each bar is pushed once and popped once when its right shorter wall arrives, computing its maximum possible width in $O(1)$ amortized time.

## Sub-problems

1. Monotonic Increasing Stack Boundary Settlement -> `histogram_scanner.go` (`HistogramScanner.LargestRectangleArea`), $O(N)$ time, $O(N)$ space.

## Composition

```mermaid
flowchart LR
    Client["main.go"] --> Entry["LargestRectangleArea"]
    Entry --> Scanner["HistogramScanner"]
    Scanner --> Stack["Monotonic Increasing Stack (Indices)"]
    Scanner --> Sentinel["Trailing Zero Sentinel Flush"]
```

## Edge Cases

- Single bar `heights = [5]`: trailing sentinel `0` flushes it with width `1`, returning `5`.
- All equal heights `heights = [3, 3, 3]`: bars remain on stack until sentinel `0`; the rightmost bar pops with `leftWallIdx = -1` and `rectWidth = 3`, returning `9`.
- All zero heights `heights = [0, 0]`: returns `0`.

## Related Problems

- [Trapping Rain Water (LC-42)](../../meta/trapping_rain_water/README.md)
