package main

import "slices"

// SortabilityChecker [Sorted Position Reachability] verifies that every value can move to its sorted position.
type SortabilityChecker struct {
	connector *FactorConnector
}

// NewSortabilityChecker creates a checker backed by an already populated FactorConnector.
func NewSortabilityChecker(connector *FactorConnector) *SortabilityChecker {
	return &SortabilityChecker{connector: connector}
}

// CanSort [Sorted Position Reachability] reports whether nums can be rearranged into non-decreasing order.
func (c *SortabilityChecker) CanSort(nums []int) bool {
	// [Target Order Construction]
	sortedNums := slices.Clone(nums)
	slices.Sort(sortedNums)
	// [Component Reachability Check]
	for position, value := range nums {
		if value != sortedNums[position] && !c.connector.SameComponent(value, sortedNums[position]) {
			return false
		}
	}
	return true
}
