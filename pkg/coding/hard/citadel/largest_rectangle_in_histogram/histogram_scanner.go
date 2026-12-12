package main

// HistogramScanner [Monotonic Stack] computes the largest rectangular area in a histogram.
type HistogramScanner struct{}

// NewHistogramScanner creates a scanner using a monotonic increasing stack.
func NewHistogramScanner() *HistogramScanner {
	return &HistogramScanner{}
}

// LargestRectangleArea [Monotonic Increasing Stack] returns the max rectangular area in heights.
func (s *HistogramScanner) LargestRectangleArea(heights []int) int {
	barCount := len(heights)
	stack := make([]int, 0, barCount+1)
	maxArea := 0

	// [Sentinel Flush] Append a virtual height-0 bar at barCount to settle all remaining bars.
	for barIdx := 0; barIdx <= barCount; barIdx++ {
		currentHeight := 0
		if barIdx < barCount {
			currentHeight = heights[barIdx]
		}

		// [Boundary Settlement] Pop taller bars and settle their max width against left/right shorter walls.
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

// LargestRectangleArea exposes the top-level judge signature.
func LargestRectangleArea(heights []int) int {
	return NewHistogramScanner().LargestRectangleArea(heights)
}
