package main

// Trap computes total trapped rainwater using O(1) space two-pointer boundaries.
func Trap(heights []int) int {
	leftPtr, rightPtr := 0, len(heights)-1
	leftMax, rightMax := 0, 0
	trappedWater := 0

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
