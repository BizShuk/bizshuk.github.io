package main

import "sort"

// InequalityPairCounter [Magnitude Sorting & Counting] counts pairs (i < j) where |a - b| + |a + b| <= limit.
type InequalityPairCounter struct{}

// NewInequalityPairCounter constructs an InequalityPairCounter.
func NewInequalityPairCounter() *InequalityPairCounter {
	return &InequalityPairCounter{}
}

// Count [Magnitude Sorting & Counting] returns the number of pairs (i < j) satisfying |a - b| + |a + b| <= limit.
func (c *InequalityPairCounter) Count(numbers []int, limit int) int64 {
	if limit < 0 || len(numbers) < 2 {
		return 0
	}

	// [Absolute Magnitude Extraction & Sorting]
	absVals := make([]int, len(numbers))
	for i := 0; i < len(numbers); i++ {
		val := numbers[i]
		if val < 0 {
			val = -val
		}
		absVals[i] = val
	}
	sort.Ints(absVals)

	// [Threshold Pair Counting]
	var totalPairs int64
	maxAllowedAbs := limit / 2
	for rightIdx := 1; rightIdx < len(absVals); rightIdx++ {
		if absVals[rightIdx] <= maxAllowedAbs {
			totalPairs += int64(rightIdx)
		}
	}
	return totalPairs
}
