package main

// TwoPointerScanner [Two-Pointer Water Settlement] settles bars from both ends toward the middle,
// always taking the side whose boundary is lower.
type TwoPointerScanner struct {
	heights     []int
	left, right *Boundary
}

// NewTwoPointerScanner returns a scanner over heights.
func NewTwoPointerScanner(heights []int) *TwoPointerScanner {
	return &TwoPointerScanner{heights: heights, left: NewBoundary(), right: NewBoundary()}
}

// Total [Two-Pointer Water Settlement] returns the water trapped across all bars.
func (scanner *TwoPointerScanner) Total() int {
	water := 0
	for leftIndex, rightIndex := 0, len(scanner.heights)-1; leftIndex <= rightIndex; {
		// [Lower Boundary Selection]
		if scanner.lowerSideIsLeft(leftIndex, rightIndex) {
			// [Boundary Water Level]
			water += scanner.left.Absorb(scanner.heights[leftIndex])
			leftIndex++
		} else {
			// [Boundary Water Level]
			water += scanner.right.Absorb(scanner.heights[rightIndex])
			rightIndex--
		}
	}
	return water
}

// lowerSideIsLeft [Lower Boundary Selection] reports whether the left bar's level is capped by its own side.
func (scanner *TwoPointerScanner) lowerSideIsLeft(leftIndex, rightIndex int) bool {
	return max(scanner.left.Level(), scanner.heights[leftIndex]) <= max(scanner.right.Level(), scanner.heights[rightIndex])
}
