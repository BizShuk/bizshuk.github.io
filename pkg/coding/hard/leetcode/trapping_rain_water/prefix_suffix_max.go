package main

// PrefixSuffixMax [Prefix/Suffix Maximum Arrays] precomputes the tallest bar
// to the left and right of each index (inclusive) to settle trapped water in O(n) time.
//
// Time: O(n), Space: O(n).
type PrefixSuffixMax struct {
	heights []int
}

// NewPrefixSuffixMax returns a prefix/suffix-max water calculator over heights.
func NewPrefixSuffixMax(heights []int) *PrefixSuffixMax {
	return &PrefixSuffixMax{heights: heights}
}

// Total [Prefix/Suffix Maximum Arrays] returns the total trapped rainwater.
func (calc *PrefixSuffixMax) Total() int {
	n := len(calc.heights)
	if n < 3 {
		return 0
	}

	leftMax := make([]int, n)
	leftMax[0] = calc.heights[0]
	for i := 1; i < n; i++ {
		leftMax[i] = max(leftMax[i-1], calc.heights[i])
	}

	rightMax := make([]int, n)
	rightMax[n-1] = calc.heights[n-1]
	for i := n - 2; i >= 0; i-- {
		rightMax[i] = max(rightMax[i+1], calc.heights[i])
	}

	water := 0
	for i := 0; i < n; i++ {
		water += min(leftMax[i], rightMax[i]) - calc.heights[i]
	}
	return water
}
