package main

import "slices"

// SortingCollector [Boundary Collection] sorts a copy of the input and slices its head and tail.
type SortingCollector struct{}

// NewSortingCollector creates a SortingCollector.
func NewSortingCollector() *SortingCollector {
	return &SortingCollector{}
}

// Collect [Boundary Collection] requires len(nums) >= boundarySize.
func (c *SortingCollector) Collect(nums []int) (smallest [boundarySize]int, largest [boundarySize]int) {
	sortedNums := slices.Clone(nums)
	slices.Sort(sortedNums)
	copy(smallest[:], sortedNums[:boundarySize])
	copy(largest[:], sortedNums[len(sortedNums)-boundarySize:])
	return smallest, largest
}
