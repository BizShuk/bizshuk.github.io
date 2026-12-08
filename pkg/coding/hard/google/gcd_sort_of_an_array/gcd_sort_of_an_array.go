package main

import "slices"

// GCDSortSolver [GCD Component Sort] wires the prime sieve, factor connector, and sortability checker.
type GCDSortSolver struct{}

// NewGCDSortSolver creates a GCDSortSolver.
func NewGCDSortSolver() *GCDSortSolver {
	return &GCDSortSolver{}
}

// CanSort [GCD Component Sort] reports whether GCD-constrained swaps can sort nums into non-decreasing order.
func (s *GCDSortSolver) CanSort(nums []int) bool {
	if len(nums) == 0 {
		return true
	}
	maxValue := slices.Max(nums)
	// [SPF Prime Sieve]
	sieve := NewSmallestPrimeFactorSieve(maxValue)
	// [Factor Union-Find]
	connector := NewFactorConnector(sieve, maxValue)
	for _, value := range nums {
		connector.Connect(value)
	}
	// [Sorted Position Reachability]
	return NewSortabilityChecker(connector).CanSort(nums)
}
